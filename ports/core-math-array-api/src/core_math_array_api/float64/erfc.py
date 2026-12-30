# Correctly-rounded complementary error function for the binary64 format
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/erfc/erfc.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["erfc"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[3388]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.10547644378177959, dtype=xp.float64, device=device),
                xp.full(shape, -8.405304569045673e-19, dtype=xp.float64, device=device),
                xp.full(shape, 1.1185052269720943, dtype=xp.float64, device=device),
                xp.full(shape, -7.693826626647731e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.10485986502863383, dtype=xp.float64, device=device),
                xp.full(shape, -0.36628133409307506, dtype=xp.float64, device=device),
                xp.full(shape, 0.052122725878444603, dtype=xp.float64, device=device),
                xp.full(shape, 0.10792979800687338, dtype=xp.float64, device=device),
                xp.full(shape, -0.017272199635960862, dtype=xp.float64, device=device),
                xp.full(shape, -0.025234921041589035, dtype=xp.float64, device=device),
                xp.full(shape, 0.004292499153893416, dtype=xp.float64, device=device),
                xp.full(shape, 0.004815421064699819, dtype=xp.float64, device=device),
                xp.full(shape, -0.000802776451011304, dtype=xp.float64, device=device),
                xp.full(shape, 0.17488488460304993, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3575266772295672e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1011644107259524, dtype=xp.float64, device=device),
                xp.full(shape, 1.2485781287116105e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.17205693917593007, dtype=xp.float64, device=device),
                xp.full(shape, -0.3491322057444913, dtype=xp.float64, device=device),
                xp.full(shape, 0.08462826663246542, dtype=xp.float64, device=device),
                xp.full(shape, 0.09945039505804673, dtype=xp.float64, device=device),
                xp.full(shape, -0.027747245929727434, dtype=xp.float64, device=device),
                xp.full(shape, -0.022439947416086223, dtype=xp.float64, device=device),
                xp.full(shape, 0.006822489793442894, dtype=xp.float64, device=device),
                xp.full(shape, 0.004124694549881771, dtype=xp.float64, device=device),
                xp.full(shape, -0.0013763101363408357, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429517099321919, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3149622626540246e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.075655964625606, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3087604167919902e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.23529974226185132, dtype=xp.float64, device=device),
                xp.full(shape, -0.3242374424620153, dtype=xp.float64, device=device),
                xp.full(shape, 0.11389671768987208, dtype=xp.float64, device=device),
                xp.full(shape, 0.087305269940288, dtype=xp.float64, device=device),
                xp.full(shape, -0.03673846724550739, dtype=xp.float64, device=device),
                xp.full(shape, -0.018490813713004407, dtype=xp.float64, device=device),
                xp.full(shape, 0.008883667377901755, dtype=xp.float64, device=device),
                xp.full(shape, 0.0031624083904720542, dtype=xp.float64, device=device),
                xp.full(shape, -0.0016872630802461299, dtype=xp.float64, device=device),
                xp.full(shape, 0.3091837275014605, dtype=xp.float64, device=device),
                xp.full(shape, 4.240890444845082e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0425615097778482, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0063320426275927e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2932204246250198, dtype=xp.float64, device=device),
                xp.full(shape, -0.29254167364209144, dtype=xp.float64, device=device),
                xp.full(shape, 0.13887881439764327, dtype=xp.float64, device=device),
                xp.full(shape, 0.07213863547259122, dtype=xp.float64, device=device),
                xp.full(shape, -0.04379734771088172, dtype=xp.float64, device=device),
                xp.full(shape, -0.013656435211525427, dtype=xp.float64, device=device),
                xp.full(shape, 0.010345502706893635, dtype=xp.float64, device=device),
                xp.full(shape, 0.0020081930243811483, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020050044507537845, dtype=xp.float64, device=device),
                xp.full(shape, 0.37312919353217766, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1003815692719111e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0026216055489192, dtype=xp.float64, device=device),
                xp.full(shape, 3.7337570334640306e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.344651176907441, dtype=xp.float64, device=device),
                xp.full(shape, -0.2552246404750178, dtype=xp.float64, device=device),
                xp.full(shape, 0.1587504607176062, dtype=xp.float64, device=device),
                xp.full(shape, 0.05473920379369878, dtype=xp.float64, device=device),
                xp.full(shape, -0.04860565700484442, dtype=xp.float64, device=device),
                xp.full(shape, -0.008259373726679446, dtype=xp.float64, device=device),
                xp.full(shape, 0.011125695198278156, dtype=xp.float64, device=device),
                xp.full(shape, 0.0007560675031769501, dtype=xp.float64, device=device),
                xp.full(shape, -0.002186135410785684, dtype=xp.float64, device=device),
                xp.full(shape, 0.4343869111338239, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7735746406230335e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9567082194595089, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2226179407046214e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.38866271415542547, dtype=xp.float64, device=device),
                xp.full(shape, -0.21363992140274196, dtype=xp.float64, device=device),
                xp.full(shape, 0.17294984708666014, dtype=xp.float64, device=device),
                xp.full(shape, 0.035987626269559266, dtype=xp.float64, device=device),
                xp.full(shape, -0.050993283409143345, dtype=xp.float64, device=device),
                xp.full(shape, -0.002649619856500184, dtype=xp.float64, device=device),
                xp.full(shape, 0.011196013478492329, dtype=xp.float64, device=device),
                xp.full(shape, -0.0004949217416399684, dtype=xp.float64, device=device),
                xp.full(shape, -0.0018647611201069838, dtype=xp.float64, device=device),
                xp.full(shape, 0.49261347321793797, dtype=xp.float64, device=device),
                xp.full(shape, 2.2203857613107762e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9057931367751159, dtype=xp.float64, device=device),
                xp.full(shape, -2.232981710583175e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.42459053286333553, dtype=xp.float64, device=device),
                xp.full(shape, -0.16924650407191302, dtype=xp.float64, device=device),
                xp.full(shape, 0.18119732701287233, dtype=xp.float64, device=device),
                xp.full(shape, 0.01679945240717681, dtype=xp.float64, device=device),
                xp.full(shape, -0.05094420140229822, dtype=xp.float64, device=device),
                xp.full(shape, 0.0028230133524550665, dtype=xp.float64, device=device),
                xp.full(shape, 0.010585534282901996, dtype=xp.float64, device=device),
                xp.full(shape, -0.0016504514710007903, dtype=xp.float64, device=device),
                xp.full(shape, -0.0016272601042202743, dtype=xp.float64, device=device),
                xp.full(shape, 0.5475284453995446, dtype=xp.float64, device=device),
                xp.full(shape, 4.330430283753022e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8509139048933372, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3086126937264653e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.4520480119745854, dtype=xp.float64, device=device),
                xp.full(shape, -0.12353763072344683, dtype=xp.float64, device=device),
                xp.full(shape, 0.18349735381924148, dtype=xp.float64, device=device),
                xp.full(shape, -0.0019318984689562343, dtype=xp.float64, device=device),
                xp.full(shape, -0.04859052099750256, dtype=xp.float64, device=device),
                xp.full(shape, 0.007835321306865033, dtype=xp.float64, device=device),
                xp.full(shape, 0.009371984023671507, dtype=xp.float64, device=device),
                xp.full(shape, -0.0026284230448727864, dtype=xp.float64, device=device),
                xp.full(shape, -0.0015243547332191552, dtype=xp.float64, device=device),
                xp.full(shape, 0.5989173865943508, dtype=xp.float64, device=device),
                xp.full(shape, -1.100826496577237e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7931389715344576, dtype=xp.float64, device=device),
                xp.full(shape, 1.4340261309646308e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.4709262643485842, dtype=xp.float64, device=device),
                xp.full(shape, -0.07797134420683806, dtype=xp.float64, device=device),
                xp.full(shape, 0.18012316426104055, dtype=xp.float64, device=device),
                xp.full(shape, -0.019387848249252077, dtype=xp.float64, device=device),
                xp.full(shape, -0.044195665777131556, dtype=xp.float64, device=device),
                xp.full(shape, 0.012113631677466603, dtype=xp.float64, device=device),
                xp.full(shape, 0.007672676909643772, dtype=xp.float64, device=device),
                xp.full(shape, -0.0033660318974570603, dtype=xp.float64, device=device),
                xp.full(shape, -0.0010773555039792742, dtype=xp.float64, device=device),
                xp.full(shape, 0.6466327080067081, dtype=xp.float64, device=device),
                xp.full(shape, 1.3261669817010099e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7335336365391644, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2854973739182289e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.4813814489788266, dtype=xp.float64, device=device),
                xp.full(shape, -0.03390682825148494, dtype=xp.float64, device=device),
                xp.full(shape, 0.1715861610130418, dtype=xp.float64, device=device),
                xp.full(shape, -0.03486931878971129, dtype=xp.float64, device=device),
                xp.full(shape, -0.03812864632472198, dtype=xp.float64, device=device),
                xp.full(shape, 0.015451338135764749, dtype=xp.float64, device=device),
                xp.full(shape, 0.005635661280566494, dtype=xp.float64, device=device),
                xp.full(shape, -0.0038244319400700146, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005853540983133427, dtype=xp.float64, device=device),
                xp.full(shape, 0.6905924687003268, dtype=xp.float64, device=device),
                xp.full(shape, 4.434353995733408e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.673128302498506, dtype=xp.float64, device=device),
                xp.full(shape, 2.8723122299022893e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.4838109674208012, dtype=xp.float64, device=device),
                xp.full(shape, 0.0074499877229651235, dtype=xp.float64, device=device),
                xp.full(shape, 0.1585929831358028, dtype=xp.float64, device=device),
                xp.full(shape, -0.047830478967704884, dtype=xp.float64, device=device),
                xp.full(shape, -0.030832076947679428, dtype=xp.float64, device=device),
                xp.full(shape, 0.017719794769627532, dtype=xp.float64, device=device),
                xp.full(shape, 0.003423240074711429, dtype=xp.float64, device=device),
                xp.full(shape, -0.003990480006466756, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00018584670136233313, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7307772924108472, dtype=xp.float64, device=device),
                xp.full(shape, 2.96576338447097e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6128902939630436, dtype=xp.float64, device=device),
                xp.full(shape, 6.866536922871515e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.47882054215862785, dtype=xp.float64, device=device),
                xp.full(shape, 0.04508893438660402, dtype=xp.float64, device=device),
                xp.full(shape, 0.14199398239154737, dtype=xp.float64, device=device),
                xp.full(shape, -0.057899799812685546, dtype=xp.float64, device=device),
                xp.full(shape, -0.022786989371327494, dtype=xp.float64, device=device),
                xp.full(shape, 0.018872046633520437, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011972684666974227, dtype=xp.float64, device=device),
                xp.full(shape, -0.003875833564094093, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002814969272469215, dtype=xp.float64, device=device),
                xp.full(shape, 0.7672256612323416, dtype=xp.float64, device=device),
                xp.full(shape, 3.9827110088632406e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.553700238250772, dtype=xp.float64, device=device),
                xp.full(shape, 2.1964376639250802e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.46718457602408886, dtype=xp.float64, device=device),
                xp.full(shape, 0.07822457792995922, dtype=xp.float64, device=device),
                xp.full(shape, 0.12272719819377279, dtype=xp.float64, device=device),
                xp.full(shape, -0.06488780276885638, dtype=xp.float64, device=device),
                xp.full(shape, -0.01447755818229753, dtype=xp.float64, device=device),
                xp.full(shape, 0.018939601269700325, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008928894339092019, dtype=xp.float64, device=device),
                xp.full(shape, -0.003514059505772022, dtype=xp.float64, device=device),
                xp.full(shape, 0.0008097146600323887, dtype=xp.float64, device=device),
                xp.full(shape, 0.800027894164233, dtype=xp.float64, device=device),
                xp.full(shape, -4.949749103535119e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4963336857804945, dtype=xp.float64, device=device),
                xp.full(shape, -4.010174849515614e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.44980240273857314, dtype=xp.float64, device=device),
                xp.full(shape, 0.1063110563943897, dtype=xp.float64, device=device),
                xp.full(shape, 0.10176193681731896, dtype=xp.float64, device=device),
                xp.full(shape, -0.06878201901425998, dtype=xp.float64, device=device),
                xp.full(shape, -0.00635861448933617, dtype=xp.float64, device=device),
                xp.full(shape, 0.01802309739033161, dtype=xp.float64, device=device),
                xp.full(shape, -0.0027212475521149293, dtype=xp.float64, device=device),
                xp.full(shape, -0.0029556839549213453, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011923366103326891, dtype=xp.float64, device=device),
                xp.full(shape, 0.8293191505933152, dtype=xp.float64, device=device),
                xp.full(shape, -5.230817347646406e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.44144831841852694, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4544001038480764e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.42765305846794793, dtype=xp.float64, device=device),
                xp.full(shape, 0.12904316078770736, dtype=xp.float64, device=device),
                xp.full(shape, 0.08004573848264865, dtype=xp.float64, device=device),
                xp.full(shape, -0.06973067189814203, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011716661811227705, dtype=xp.float64, device=device),
                xp.full(shape, 0.016278240050707268, dtype=xp.float64, device=device),
                xp.full(shape, -0.004193790364437106, dtype=xp.float64, device=device),
                xp.full(shape, -0.002261987497855684, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013115869272624994, dtype=xp.float64, device=device),
                xp.full(shape, 0.855271810442917, dtype=xp.float64, device=device),
                xp.full(shape, 2.408220487416574e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3895767736555282, dtype=xp.float64, device=device),
                xp.full(shape, 2.6589654387919577e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.40175104783226345, dtype=xp.float64, device=device),
                xp.full(shape, 0.1463449208328384, dtype=xp.float64, device=device),
                xp.full(shape, 0.058457916139622396, dtype=xp.float64, device=device),
                xp.full(shape, -0.06801736665747256, dtype=xp.float64, device=device),
                xp.full(shape, 0.00779219223545537, dtype=xp.float64, device=device),
                xp.full(shape, 0.013898697352542287, dtype=xp.float64, device=device),
                xp.full(shape, -0.005253103720461633, dtype=xp.float64, device=device),
                xp.full(shape, -0.0014986911406985116, dtype=xp.float64, device=device),
                xp.full(shape, 0.0012774312060832883, dtype=xp.float64, device=device),
                xp.full(shape, 0.87808757515181, dtype=xp.float64, device=device),
                xp.full(shape, -9.742641426534761e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.3411248209397411, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9825619606459928e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.37310527290284184, dtype=xp.float64, device=device),
                xp.full(shape, 0.15834765451174182, dtype=xp.float64, device=device),
                xp.full(shape, 0.03777205073999801, dtype=xp.float64, device=device),
                xp.full(shape, -0.0640295685523336, dtype=xp.float64, device=device),
                xp.full(shape, 0.013271566264402908, dtype=xp.float64, device=device),
                xp.full(shape, 0.011097771095018054, dtype=xp.float64, device=device),
                xp.full(shape, -0.005878016182988869, dtype=xp.float64, device=device),
                xp.full(shape, -0.0007294291469307249, dtype=xp.float64, device=device),
                xp.full(shape, 0.001035797536958629, dtype=xp.float64, device=device),
                xp.full(shape, 0.8979896092070178, dtype=xp.float64, device=device),
                xp.full(shape, 3.060860044145155e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.29637438049741344, dtype=xp.float64, device=device),
                xp.full(shape, 2.253685629340513e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.3426828774501343, dtype=xp.float64, device=device),
                xp.full(shape, 0.16535992453534076, dtype=xp.float64, device=device),
                xp.full(shape, 0.018628919444740964, dtype=xp.float64, device=device),
                xp.full(shape, -0.058223852604058685, dtype=xp.float64, device=device),
                xp.full(shape, 0.017472731279515433, dtype=xp.float64, device=device),
                xp.full(shape, 0.008090581065235367, dtype=xp.float64, device=device),
                xp.full(shape, -0.006082775779563283, dtype=xp.float64, device=device),
                xp.full(shape, -1.0835204079020857e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0010587812899098355, dtype=xp.float64, device=device),
                xp.full(shape, 0.9152150038717323, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8563628698215164e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2554906857827891, dtype=xp.float64, device=device),
                xp.full(shape, -1.457627040514996e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.3113792732977742, dtype=xp.float64, device=device),
                xp.full(shape, 0.16783209762684523, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015204066079021223, dtype=xp.float64, device=device),
                xp.full(shape, -0.05109082750971119, dtype=xp.float64, device=device),
                xp.full(shape, 0.02035020690633064, dtype=xp.float64, device=device),
                xp.full(shape, 0.005078250724814235, dtype=xp.float64, device=device),
                xp.full(shape, -0.005908029996299262, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006118670459092145, dtype=xp.float64, device=device),
                xp.full(shape, 0.000897809535437563, dtype=xp.float64, device=device),
                xp.full(shape, 0.9300077967861194, dtype=xp.float64, device=device),
                xp.full(shape, 4.6296542870443025e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.21853276425487758, dtype=xp.float64, device=device),
                xp.full(shape, 2.7544650788997773e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.27999510420156193, dtype=xp.float64, device=device),
                xp.full(shape, 0.16631823008720834, dtype=xp.float64, device=device),
                xp.full(shape, -0.01321591474891429, dtype=xp.float64, device=device),
                xp.full(shape, -0.04312231271764647, dtype=xp.float64, device=device),
                xp.full(shape, 0.02194106452379336, dtype=xp.float64, device=device),
                xp.full(shape, 0.002235221218138711, dtype=xp.float64, device=device),
                xp.full(shape, -0.005417124454081887, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011069725720653616, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004861926098689329, dtype=xp.float64, device=device),
                xp.full(shape, 0.9426127272442784, dtype=xp.float64, device=device),
                xp.full(shape, 4.8224056333029016e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18546634817174812, dtype=xp.float64, device=device),
                xp.full(shape, 8.905622941256261e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.24922040535578655, dtype=xp.float64, device=device),
                xp.full(shape, 0.16143783040730947, dtype=xp.float64, device=device),
                xp.full(shape, -0.025392573852992806, dtype=xp.float64, device=device),
                xp.full(shape, -0.03478284067658706, dtype=xp.float64, device=device),
                xp.full(shape, 0.022351167107478642, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00029962202628082483, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.004688910460322535, dtype=xp.float64, device=device),
                xp.full(shape, 0.001457490391999359, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004529035103457462, dtype=xp.float64, device=device),
                xp.full(shape, 0.953269851028023, dtype=xp.float64, device=device),
                xp.full(shape, 3.430426300327081e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1561783235545816, dtype=xp.float64, device=device),
                xp.full(shape, 9.33577008225638e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.21962576749863041, dtype=xp.float64, device=device),
                xp.full(shape, 0.15383971584510553, dtype=xp.float64, device=device),
                xp.full(shape, -0.03495996103730369, dtype=xp.float64, device=device),
                xp.full(shape, -0.02648693667037841, dtype=xp.float64, device=device),
                xp.full(shape, 0.021738407647358682, dtype=xp.float64, device=device),
                xp.full(shape, -0.002427767365469422, dtype=xp.float64, device=device),
                xp.full(shape, -0.0038045099058584284, dtype=xp.float64, device=device),
                xp.full(shape, 0.0016601625181429539, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001292032030203523, dtype=xp.float64, device=device),
                xp.full(shape, 0.9622100841994912, dtype=xp.float64, device=device),
                xp.full(shape, 1.3548986450372004e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.13049187367280632, dtype=xp.float64, device=device),
                xp.full(shape, 1.2607587173690501e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.1916599394569343, dtype=xp.float64, device=device),
                xp.full(shape, 0.14416973282731277, dtype=xp.float64, device=device),
                xp.full(shape, -0.041988001059426926, dtype=xp.float64, device=device),
                xp.full(shape, -0.018582969226069095, dtype=xp.float64, device=device),
                xp.full(shape, 0.020294712334774027, dtype=xp.float64, device=device),
                xp.full(shape, -0.00409201387751451, dtype=xp.float64, device=device),
                xp.full(shape, -0.0028463686171492156, dtype=xp.float64, device=device),
                xp.full(shape, 0.0017239422927793457, dtype=xp.float64, device=device),
                xp.full(shape, 1.4250992538435711e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9696516951398422, dtype=xp.float64, device=device),
                xp.full(shape, 4.4692030216931144e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.10818156296067483, dtype=xp.float64, device=device),
                xp.full(shape, 5.995816476600136e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.16565301828353335, dtype=xp.float64, device=device),
                xp.full(shape, 0.13304360184421538, dtype=xp.float64, device=device),
                xp.full(shape, -0.04664383490072037, dtype=xp.float64, device=device),
                xp.full(shape, -0.011343731676756912, dtype=xp.float64, device=device),
                xp.full(shape, 0.018228385481794316, dtype=xp.float64, device=device),
                xp.full(shape, -0.005274029678852971, dtype=xp.float64, device=device),
                xp.full(shape, -0.0018869009775373462, dtype=xp.float64, device=device),
                xp.full(shape, 0.001667059017674654, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002586111368798296, dtype=xp.float64, device=device),
                xp.full(shape, 0.9757977205900914, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1573321281900887e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.08898772635666956, dtype=xp.float64, device=device),
                xp.full(shape, 5.780535233273067e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.14182418888094211, dtype=xp.float64, device=device),
                xp.full(shape, 0.12102562523377784, dtype=xp.float64, device=device),
                xp.full(shape, -0.04916756548120446, dtype=xp.float64, device=device),
                xp.full(shape, -0.0049633645760527685, dtype=xp.float64, device=device),
                xp.full(shape, 0.015748138273018922, dtype=xp.float64, device=device),
                xp.full(shape, -0.005989273343966133, dtype=xp.float64, device=device),
                xp.full(shape, -0.000988300629139287, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015141608817521692, dtype=xp.float64, device=device),
                xp.full(shape, -0.000287361509989531, dtype=xp.float64, device=device),
                xp.full(shape, 0.980834245966551, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.7678984155136993e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.07262966550325482, dtype=xp.float64, device=device),
                xp.full(shape, -3.940326385427825e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.12029288348976579, dtype=xp.float64, device=device),
                xp.full(shape, 0.10861350368553148, dtype=xp.float64, device=device),
                xp.full(shape, -0.049847929909705956, dtype=xp.float64, device=device),
                xp.full(shape, 0.00044020245937437393, dtype=xp.float64, device=device),
                xp.full(shape, 0.013049752988174594, dtype=xp.float64, device=device),
                xp.full(shape, -0.006280139333535114, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00019613475362730608, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0012930229943670848, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00034357916209102577, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9849294635082112, dtype=xp.float64, device=device),
                xp.full(shape, -4.710631256532788e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.058817295576895814, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5495183341043374e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.10109222677278967, dtype=xp.float64, device=device),
                xp.full(shape, 0.09622907798485623, dtype=xp.float64, device=device),
                xp.full(shape, -0.04899945496899889, dtype=xp.float64, device=device),
                xp.full(shape, 0.004818401895694775, dtype=xp.float64, device=device),
                xp.full(shape, 0.01030597863931236, dtype=xp.float64, device=device),
                xp.full(shape, -0.006208210106350398, dtype=xp.float64, device=device),
                xp.full(shape, 0.00045909407090058294, dtype=xp.float64, device=device),
                xp.full(shape, 0.001031699310771528, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00040835741667979747, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9882334039122952, dtype=xp.float64, device=device),
                xp.full(shape, 5.001880596079522e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.04726102471937753, dtype=xp.float64, device=device),
                xp.full(shape, 2.5211450757167975e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.08418370028139123, dtype=xp.float64, device=device),
                xp.full(shape, 0.0842144691776929, dtype=xp.float64, device=device),
                xp.full(shape, -0.046942278184232716, dtype=xp.float64, device=device),
                xp.full(shape, 0.008182032452990678, dtype=xp.float64, device=device),
                xp.full(shape, 0.007659859030276094, dtype=xp.float64, device=device),
                xp.full(shape, -0.005846424150487993, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009621409961894194, dtype=xp.float64, device=device),
                xp.full(shape, 0.0007560278389360835, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00046089889023732895, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9908782275068627, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0938513639932354e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.03767977408681665, dtype=xp.float64, device=device),
                xp.full(shape, 1.694855154827125e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.0694720834725682, dtype=xp.float64, device=device),
                xp.full(shape, 0.07283284457275951, dtype=xp.float64, device=device),
                xp.full(shape, -0.04398541743300685, dtype=xp.float64, device=device),
                xp.full(shape, 0.010589391985076283, dtype=xp.float64, device=device),
                xp.full(shape, 0.00522138086772673, dtype=xp.float64, device=device),
                xp.full(shape, -0.005271832797561252, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013110716268969651, dtype=xp.float64, device=device),
                xp.full(shape, 0.00048804631937127336, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00039505451114046377, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9929789587439347, dtype=xp.float64, device=device),
                xp.full(shape, -2.918167630846621e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.029807154664801726, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5568042234373692e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.05681988857977829, dtype=xp.float64, device=device),
                xp.full(shape, 0.06227289018186765, dtype=xp.float64, device=device),
                xp.full(shape, -0.040413885594675104, dtype=xp.float64, device=device),
                xp.full(shape, 0.012133720711465937, dtype=xp.float64, device=device),
                xp.full(shape, 0.0030670678117593066, dtype=xp.float64, device=device),
                xp.full(shape, -0.0045594379067399465, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015156046285621002, dtype=xp.float64, device=device),
                xp.full(shape, 0.00024474877128422386, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003535437571674163, dtype=xp.float64, device=device),
                xp.full(shape, 0.9946345516338942, dtype=xp.float64, device=device),
                xp.full(shape, 3.825385811386865e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0233959037616083, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1956973466655806e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.04606068553066634, dtype=xp.float64, device=device),
                xp.full(shape, 0.052656015171796786, dtype=xp.float64, device=device),
                xp.full(shape, -0.03647970309116008, dtype=xp.float64, device=device),
                xp.full(shape, 0.012930961632870105, dtype=xp.float64, device=device),
                xp.full(shape, 0.001241977196932724, dtype=xp.float64, device=device),
                xp.full(shape, -0.003777412845163376, dtype=xp.float64, device=device),
                xp.full(shape, 0.001593117420847628, dtype=xp.float64, device=device),
                xp.full(shape, 3.7799100882212694e-5, dtype=xp.float64, device=device),
                xp.full(shape, -0.000321121447944452, dtype=xp.float64, device=device),
                xp.full(shape, 0.995929182294753, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9340951146803594e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.01822074817020377, dtype=xp.float64, device=device),
                xp.full(shape, 1.4360218356600377e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.037010894720726405, dtype=xp.float64, device=device),
                xp.full(shape, 0.04404533721091573, dtype=xp.float64, device=device),
                xp.full(shape, -0.03239658069794573, dtype=xp.float64, device=device),
                xp.full(shape, 0.013108620653907724, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002365403351639185, dtype=xp.float64, device=device),
                xp.full(shape, -0.0029838225287697195, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015658595165082016, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00012636621925991295, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00020770736788625245, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9969336766479546, dtype=xp.float64, device=device),
                xp.full(shape, -5.017015444315155e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.014079902896030647, dtype=xp.float64, device=device),
                xp.full(shape, -7.51352614649508e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.029479796688564167, dtype=xp.float64, device=device),
                xp.full(shape, 0.03645558191244391, dtype=xp.float64, device=device),
                xp.full(shape, -0.02833783841839908, dtype=xp.float64, device=device),
                xp.full(shape, 0.012796265101792516, dtype=xp.float64, device=device),
                xp.full(shape, -0.001373969780617074, dtype=xp.float64, device=device),
                xp.full(shape, -0.0022248017040025943, dtype=xp.float64, device=device),
                xp.full(shape, 0.0014589737667725282, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002459551591898565, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00015904373031395158, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.997706995124218, dtype=xp.float64, device=device),
                xp.full(shape, 4.0190582789337367e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01079543602048126, dtype=xp.float64, device=device),
                xp.full(shape, 6.77821293574322e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.023277658919162714, dtype=xp.float64, device=device),
                xp.full(shape, 0.029863156022802633, dtype=xp.float64, device=device),
                xp.full(shape, -0.0244369954473712, dtype=xp.float64, device=device),
                xp.full(shape, 0.012117961766609377, dtype=xp.float64, device=device),
                xp.full(shape, -0.002193252880033858, dtype=xp.float64, device=device),
                xp.full(shape, -0.0015340287770274224, dtype=xp.float64, device=device),
                xp.full(shape, 0.001296898145257135, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003229194526614703, dtype=xp.float64, device=device),
                xp.full(shape, -8.280876868854052e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9982977108714055, dtype=xp.float64, device=device),
                xp.full(shape, -7.046511901490453e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0082127346369952, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5736982226749876e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.018222004975833102, dtype=xp.float64, device=device),
                xp.full(shape, 0.024215804147754715, dtype=xp.float64, device=device),
                xp.full(shape, -0.02079040606779711, dtype=xp.float64, device=device),
                xp.full(shape, 0.011186744140927293, dtype=xp.float64, device=device),
                xp.full(shape, -0.002729421254585703, dtype=xp.float64, device=device),
                xp.full(shape, -0.0009332525910657416, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011025593679461507, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00036195282565282255, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.3019259305982166e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9987454324070189, dtype=xp.float64, device=device),
                xp.full(shape, -4.147814258111946e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.006199297344630792, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.2643460122139915e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.014142147067438994, dtype=xp.float64, device=device),
                xp.full(shape, 0.019441416216853195, dtype=xp.float64, device=device),
                xp.full(shape, -0.017461316349862623, dtype=xp.float64, device=device),
                xp.full(shape, 0.010101026304261324, dtype=xp.float64, device=device),
                xp.full(shape, -0.0030246377405606993, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00043359074943514575, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0008954350245159138, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003694670166433461, dtype=xp.float64, device=device),
                xp.full(shape, 3.166136508973715e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.999082135181434, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7166296433587042e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.004643059175781671, dtype=xp.float64, device=device),
                xp.full(shape, -9.866174496489198e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.010882169943238292, dtype=xp.float64, device=device),
                xp.full(shape, 0.015455704144382599, dtype=xp.float64, device=device),
                xp.full(shape, -0.01448476331311532, dtype=xp.float64, device=device),
                xp.full(shape, 0.008942754362779437, dtype=xp.float64, device=device),
                xp.full(shape, -0.0031239233049476685, dtype=xp.float64, device=device),
                xp.full(shape, -3.73144129513475e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006912859544891772, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00035267713744464147, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.859937012225796e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9993333785911928, dtype=xp.float64, device=device),
                xp.full(shape, 4.372518373929843e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.003450428596225912, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1747269200152112e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.008302593809668602, dtype=xp.float64, device=device),
                xp.full(shape, 0.012168601370934739, dtype=xp.float64, device=device),
                xp.full(shape, -0.011872817254511607, dtype=xp.float64, device=device),
                xp.full(shape, 0.007777006196218061, dtype=xp.float64, device=device),
                xp.full(shape, -0.003071722464028773, dtype=xp.float64, device=device),
                xp.full(shape, 0.00026014098124109214, dtype=xp.float64, device=device),
                xp.full(shape, 0.000501748131901233, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00031880751790303795, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.9226636213430095e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9995193952912413, dtype=xp.float64, device=device),
                xp.full(shape, 5.313457041124094e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.002544186504014999, dtype=xp.float64, device=device),
                xp.full(shape, 3.532167737331836e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.006280960431787028, dtype=xp.float64, device=device),
                xp.full(shape, 0.009489351875977816, dtype=xp.float64, device=device),
                xp.full(shape, -0.00961976524465012, dtype=xp.float64, device=device),
                xp.full(shape, 0.006652712616308303, dtype=xp.float64, device=device),
                xp.full(shape, -0.002909357352632074, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004681567715156792, dtype=xp.float64, device=device),
                xp.full(shape, 0.0003344868066011511, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002745082864160398, dtype=xp.float64, device=device),
                xp.full(shape, 7.851943525995708e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9996560480693127, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0508356077929152e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0018613666092924912, dtype=xp.float64, device=device),
                xp.full(shape, 8.860326760810848e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.004711584229771619, dtype=xp.float64, device=device),
                xp.full(shape, 0.007330342851308776, dtype=xp.float64, device=device),
                xp.full(shape, -0.0077069370945949634, dtype=xp.float64, device=device),
                xp.full(shape, 0.005604170952885841, dtype=xp.float64, device=device),
                xp.full(shape, -0.002673336021797425, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005990683812915124, dtype=xp.float64, device=device),
                xp.full(shape, 0.00019376572506194835, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00022547554321977165, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.738307820068775e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.999755656079938, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1409383859497868e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0013512072527285962, dtype=xp.float64, device=device),
                xp.full(shape, -2.89281860561762e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.003504693811764796, dtype=xp.float64, device=device),
                xp.full(shape, 0.00560979729860043, dtype=xp.float64, device=device),
                xp.full(shape, -0.006106974601035084, dtype=xp.float64, device=device),
                xp.full(shape, 0.004653046958984305, dtype=xp.float64, device=device),
                xp.full(shape, -0.002394420287353476, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006665681608999105, dtype=xp.float64, device=device),
                xp.full(shape, 8.085978422644995e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00017623877018086809, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.798533091925995e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.999827697014685, dtype=xp.float64, device=device),
                xp.full(shape, -3.210212232267832e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.000973238074460229, dtype=xp.float64, device=device),
                xp.full(shape, 2.560916324173374e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.002585163635284983, dtype=xp.float64, device=device),
                xp.full(shape, 0.004253481245997084, dtype=xp.float64, device=device),
                xp.full(shape, -0.0047874335680788156, dtype=xp.float64, device=device),
                xp.full(shape, 0.0038106037922707083, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020973231547328245, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006844318814606697, dtype=xp.float64, device=device),
                xp.full(shape, -5.0807753487695714e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013011907387648706, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.06341395290104e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998793950076307, dtype=xp.float64, device=device),
                xp.full(shape, 3.0072178652839734e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006955418854785986, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0795673242855666e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.00189100450114494, dtype=xp.float64, device=device),
                xp.full(shape, 0.0031955983631656738, dtype=xp.float64, device=device),
                xp.full(shape, -0.003713681691212764, dtype=xp.float64, device=device),
                xp.full(shape, 0.003079949330227276, dtype=xp.float64, device=device),
                xp.full(shape, -0.0018008889643798714, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006655835908151922, dtype=xp.float64, device=device),
                xp.full(shape, -6.648242090632256e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.9292732217104e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.972227858175156e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999162059806266, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.6594327549056655e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0004932130511370392, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5573297248431527e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0013717487984748903, dtype=xp.float64, device=device),
                xp.full(shape, 0.0023790465467931825, dtype=xp.float64, device=device),
                xp.full(shape, -0.0028511120046425275, dtype=xp.float64, device=device),
                xp.full(shape, 0.0024581481411088285, dtype=xp.float64, device=device),
                xp.full(shape, -0.0015186116382049375, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006214805662201333, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00010670610315337913, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.4936142381172984e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.939094985242067e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999422129760188, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6372867032754558e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0003470187222490307, dtype=xp.float64, device=device),
                xp.full(shape, 4.295332397453764e-21, dtype=xp.float64, device=device),
                xp.full(shape, -0.0009868344913956811, dtype=xp.float64, device=device),
                xp.full(shape, 0.0017552008158546381, dtype=xp.float64, device=device),
                xp.full(shape, -0.0021667313295777994, dtype=xp.float64, device=device),
                xp.full(shape, 0.0019380966426213778, dtype=xp.float64, device=device),
                xp.full(shape, -0.0012593590886663254, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005617777179100752, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00012952538372255651, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.742275106081623e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.830525079336569e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999604440533668, dtype=xp.float64, device=device),
                xp.full(shape, 9.99729564404695e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.00024225811122990462, dtype=xp.float64, device=device),
                xp.full(shape, -9.718856555789717e-21, dtype=xp.float64, device=device),
                xp.full(shape, -0.0007040626357619103, dtype=xp.float64, device=device),
                xp.full(shape, 0.0012833686530454023, dtype=xp.float64, device=device),
                xp.full(shape, -0.0016302075287023272, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015101056561878732, dtype=xp.float64, device=device),
                xp.full(shape, -0.001028192847552423, dtype=xp.float64, device=device),
                xp.full(shape, 0.000494218344998882, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013875263729914633, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.523715745997859e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.8128295964655838e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999731247687527, dtype=xp.float64, device=device),
                xp.full(shape, -2.210143202949384e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001678072892336618, dtype=xp.float64, device=device),
                xp.full(shape, -6.915929814651902e-21, dtype=xp.float64, device=device),
                xp.full(shape, -0.0004981778899124335, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009300413107071396, dtype=xp.float64, device=device),
                xp.full(shape, -0.0012144707739431594, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011631716508322173, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008271964071157614, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004246942092645108, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013794560459842132, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.394780292055308e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.9243267097420077e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999818763079931, dtype=xp.float64, device=device),
                xp.full(shape, 2.908531764396328e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.00011533215079327149, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3581015435846788e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0003496005820921042, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006680404593800386, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008959652938837555, dtype=xp.float64, device=device),
                xp.full(shape, 0.0008859457810093329, dtype=xp.float64, device=device),
                xp.full(shape, -0.0006562503047329105, dtype=xp.float64, device=device),
                xp.full(shape, 0.0003574201923793585, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013023219852055637, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.8201713147647287e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.2027591607749e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999878691717033, dtype=xp.float64, device=device),
                xp.full(shape, 1.0270469089920072e-18, dtype=xp.float64, device=device),
                xp.full(shape, 7.864969354836206e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.464753154727219e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00024332248941524515, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00047563606990282386, dtype=xp.float64, device=device),
                xp.full(shape, -0.0006546420491591504, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006674287148553567, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005137146491674222, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002951754765356739, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001182179824354535, dtype=xp.float64, device=device),
                xp.full(shape, 2.3859780392711563e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.217162375884345e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999919410390806, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.4621965193900443e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.3217044645069545e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6048742571070377e-21, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00016796629716100075, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00033569006872791695, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00047377212399090176, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0004974302859140952, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00039699888026326654, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00023957215056883297, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00010396618726800053, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.6322812758488905e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.8568216535628598e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.999994686164009, dtype=xp.float64, device=device),
                xp.full(shape, 5.18167597373645e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.572823359048896e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.4990733521472071e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00011500025186938634, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00023486196260622924, dtype=xp.float64, device=device),
                xp.full(shape, -0.000339647553779629, dtype=xp.float64, device=device),
                xp.full(shape, 0.00036683763670535403, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003030135333120378, dtype=xp.float64, device=device),
                xp.full(shape, 0.00019132194657964138, dtype=xp.float64, device=device),
                xp.full(shape, -8.902297431158953e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.6464912173299693e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.1844442946157754e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999965224480856, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4749571628301214e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.3800134528025952e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.3957241298080445e-21, dtype=xp.float64, device=device),
                xp.full(shape, -7.809419142008516e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.00016289766555542805, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00024122258541184604, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0002677353436840041, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002285095093768449, dtype=xp.float64, device=device),
                xp.full(shape, 0.00015048116033915775, dtype=xp.float64, device=device),
                xp.full(shape, -7.447525524811031e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.5038779467533053e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.190121582439501e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999977412324873, dtype=xp.float64, device=device),
                xp.full(shape, 4.873468205257551e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5730928349534887e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.5409839870116668e-21, dtype=xp.float64, device=device),
                xp.full(shape, -5.260029166875728e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.00011201117406176002, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001697352510782734, dtype=xp.float64, device=device),
                xp.full(shape, 0.00019341754609742337, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00017031723958018115, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00011666199759415111, dtype=xp.float64, device=device),
                xp.full(shape, -6.102564569048514e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.265819888434816e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.280078958665337e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999985438768699, dtype=xp.float64, device=device),
                xp.full(shape, -4.700462953739121e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0316594683789755e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.129982229726273e-22, dtype=xp.float64, device=device),
                xp.full(shape, -3.514090064165885e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.636026364583712e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00011833744047461139, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00013832668355257815, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00012550177111921896, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.92051926573931e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.9070602062687156e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.9797463726960034e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.746020601359615e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999990683566102, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.3957813141701844e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.713136195684894e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.0317132170516135e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.3286191178781976e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.161160503570497e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.175181375754617e-5, dtype=xp.float64, device=device),
                xp.full(shape, 9.794716007816813e-5, dtype=xp.float64, device=device),
                xp.full(shape, -9.145092015586512e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.731364102313918e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.8776940462033055e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.6802467105602556e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.754824906299306e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999994084071948, dtype=xp.float64, device=device),
                xp.full(shape, -5.287955197177274e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.334326492453697e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.805966349279842e-23, dtype=xp.float64, device=device),
                xp.full(shape, -1.530559042647712e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.4587135298180204e-5, dtype=xp.float64, device=device),
                xp.full(shape, -5.596604728535272e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.8675901201763e-5, dtype=xp.float64, device=device),
                xp.full(shape, -6.591297944065697e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.015008159485452e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.014889874441931e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.3908690700963471e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.466010989421296e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999996271670344, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0116770549509383e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.776673790460922e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.9792002809949018e-22, dtype=xp.float64, device=device),
                xp.full(shape, -9.978671434468939e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.298167571492804e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.796897473877168e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.7685898473367166e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.699867261543503e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.6903778271279205e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.3084595553495247e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.1261933641725842e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.9890190098314595e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999997668041688, dtype=xp.float64, device=device),
                xp.full(shape, 2.823488806204772e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7649612458161374e-6, dtype=xp.float64, device=device),
                xp.full(shape, 8.124320148492641e-23, dtype=xp.float64, device=device),
                xp.full(shape, -6.453139555015252e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.5141207250077471e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.5528972985712125e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.279376081750053e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.31596698596316e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.6831971821019523e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.742046421534925e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.939004324644611e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.435509103957514e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999855243107, dtype=xp.float64, device=device),
                xp.full(shape, 4.462603909116449e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1131471046977258e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5565893834673894e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.139515795594668e-6, dtype=xp.float64, device=device),
                xp.full(shape, 9.891500541679047e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.7012170221152975e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.233815304236517e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.3153423482663297e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.9281902470502304e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.2964696973986705e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.966783979513849e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.8755194542018915e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999108201417, dtype=xp.float64, device=device),
                xp.full(shape, -5.075128574426339e-17, dtype=xp.float64, device=device),
                xp.full(shape, 6.965896584574844e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.1806685008873316e-23, dtype=xp.float64, device=device),
                xp.full(shape, -2.633979646042363e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.407627138245818e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.1236426842899448e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.5072807459236912e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.600163724107361e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.3698717477808558e-5, dtype=xp.float64, device=device),
                xp.full(shape, -9.520649904349267e-6, dtype=xp.float64, device=device),
                xp.full(shape, 5.338330083287281e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.34267319819218e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999454743899, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1962564982714905e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.3252235464715787e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3340600988815114e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.662507800675013e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.116002121013875e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.356272309432422e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.0075468040172826e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.0947520809004364e-5, dtype=xp.float64, device=device),
                xp.full(shape, 9.623801088791659e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.90197621622154e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.025878033135388e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.8665555278309598e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999669144919, dtype=xp.float64, device=device),
                xp.full(shape, 2.6246394968433352e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.6646929256805534e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.5107753372256815e-23, dtype=xp.float64, device=device),
                xp.full(shape, -1.0408956740939663e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.6218427204302453e-6, dtype=xp.float64, device=device),
                xp.full(shape, -4.773821338642149e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.6725430261112096e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.4151880419146845e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.687177358658533e-6, dtype=xp.float64, device=device),
                xp.full(shape, -4.941477783647922e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.9906587918173344e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.4575855317411851e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999800760249, dtype=xp.float64, device=device),
                xp.full(shape, -4.556523641830476e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6288941126971486e-7, dtype=xp.float64, device=device),
                xp.full(shape, -5.980192875234388e-24, dtype=xp.float64, device=device),
                xp.full(shape, -6.464673509766808e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.6561483957024756e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.0709303557301735e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.378257421511885e-6, dtype=xp.float64, device=device),
                xp.full(shape, -4.973154951453917e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.5967590738662325e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.4951720526049305e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.18993390678216e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.1161371959033597e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999880927197, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8702299092658855e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.879742207762262e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.741112553169418e-24, dtype=xp.float64, device=device),
                xp.full(shape, -3.9827710775041617e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.0374372530532995e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.9583254272687898e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.8465685759550403e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.302856409806982e-6, dtype=xp.float64, device=device),
                xp.full(shape, 3.1264274696414405e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.4430981431723256e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.5816515779964926e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.405046870562026e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999929377165, dtype=xp.float64, device=device),
                xp.full(shape, 1.0646714865243358e-17, dtype=xp.float64, device=device),
                xp.full(shape, 5.9457335925349e-8, dtype=xp.float64, device=device),
                xp.full(shape, -7.656688029168518e-25, dtype=xp.float64, device=device),
                xp.full(shape, -2.4340346894439743e-7, dtype=xp.float64, device=device),
                xp.full(shape, 6.444695220189138e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.2380140632345112e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.833907172253261e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.172382078079758e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.104265884551999e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.688074883995102e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.1272651951327977e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.224103128442866e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999958430827, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1105692389235515e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.550359688601742e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.291107871950293e-24, dtype=xp.float64, device=device),
                xp.full(shape, -1.475618245575099e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.9703468991605286e-7, dtype=xp.float64, device=device),
                xp.full(shape, -7.759004401294025e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.170824074979235e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.4151724028479614e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.4017490321921978e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.153254083454893e-6, dtype=xp.float64, device=device),
                xp.full(shape, 7.931687404162969e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.5400418470894667e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999975717743, dtype=xp.float64, device=device),
                xp.full(shape, 4.856913215653653e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.103518500446255e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2041171177290759e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.874218673757637e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.425756718645814e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.821023289268359e-7, dtype=xp.float64, device=device),
                xp.full(shape, 7.407749786840834e-7, dtype=xp.float64, device=device),
                xp.full(shape, -9.131541926643002e-7, dtype=xp.float64, device=device),
                xp.full(shape, 9.243015137324498e-7, dtype=xp.float64, device=device),
                xp.full(shape, -7.791734979961584e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.511799762635981e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.263984133959187e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999985923458, dtype=xp.float64, device=device),
                xp.full(shape, 6.057766396269648e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2365947332641483e-8, dtype=xp.float64, device=device),
                xp.full(shape, 5.62380342969501e-26, dtype=xp.float64, device=device),
                xp.full(shape, -5.294171201787135e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.4698248727343754e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.969871494804146e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.644957474356383e-7, dtype=xp.float64, device=device),
                xp.full(shape, -5.836775663409564e-7, dtype=xp.float64, device=device),
                xp.full(shape, 6.033682018582975e-7, dtype=xp.float64, device=device),
                xp.full(shape, -5.207188545603283e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.784018885421441e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.3133963224640524e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999999190177, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5596823360304443e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.2129932093973484e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.0081259781955351e-25, dtype=xp.float64, device=device),
                xp.full(shape, -3.133143925331973e-8, dtype=xp.float64, device=device),
                xp.full(shape, 8.832629510125586e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.813898590886245e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.8866699173214414e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.6959511927445265e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.8996348174399145e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.4427713888648256e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.567270488282499e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.6173687888445028e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999995376515, dtype=xp.float64, device=device),
                xp.full(shape, 9.946672245108492e-18, dtype=xp.float64, device=device),
                xp.full(shape, 4.174560202692546e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.2543421420370858e-25, dtype=xp.float64, device=device),
                xp.full(shape, -1.839415589311403e-8, dtype=xp.float64, device=device),
                xp.full(shape, 5.264131286844631e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.0984400711561227e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.7780766874936516e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.3186327817793679e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.4956398570085795e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.2522543779961078e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.7217139951819234e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.116192759212953e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999997380418, dtype=xp.float64, device=device),
                xp.full(shape, 1.7849427279939702e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.3972482380938224e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.821389838969259e-25, dtype=xp.float64, device=device),
                xp.full(shape, -1.0712703063981768e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.1115845132072645e-8, dtype=xp.float64, device=device),
                xp.full(shape, -6.595356544565215e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.0855724474281958e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.4411744500876636e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.5816001880545053e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.4581212622283768e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.1416203873294695e-7, dtype=xp.float64, device=device),
                xp.full(shape, -7.607507127640279e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999999852709, dtype=xp.float64, device=device),
                xp.full(shape, 2.6069552226151958e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3659108726823263e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.867090411288196e-26, dtype=xp.float64, device=device),
                xp.full(shape, -6.189283641841791e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.8241490710497117e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.926528284369444e-8, dtype=xp.float64, device=device),
                xp.full(shape, 6.56958779745936e-8, dtype=xp.float64, device=device),
                xp.full(shape, -8.875740691376364e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.926718865588129e-8, dtype=xp.float64, device=device),
                xp.full(shape, -9.343169989440512e-8, dtype=xp.float64, device=device),
                xp.full(shape, 7.48589752861502e-8, dtype=xp.float64, device=device),
                xp.full(shape, -5.120521952032898e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999178136, dtype=xp.float64, device=device),
                xp.full(shape, 3.74804937014359e-17, dtype=xp.float64, device=device),
                xp.full(shape, 7.722159902913873e-10, dtype=xp.float64, device=device),
                xp.full(shape, -7.404923563015837e-27, dtype=xp.float64, device=device),
                xp.full(shape, -3.54736720540106e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.060640673643961e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.3179134737628933e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.940973808243467e-8, dtype=xp.float64, device=device),
                xp.full(shape, -5.416505883069016e-8, dtype=xp.float64, device=device),
                xp.full(shape, 6.17083149768262e-8, dtype=xp.float64, device=device),
                xp.full(shape, -5.926136481395232e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.8552191182577656e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.405536865175969e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999544906, dtype=xp.float64, device=device),
                xp.full(shape, -1.947943280939843e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.3317391172146926e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2782948134383303e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.016966026453091e-9, dtype=xp.float64, device=device),
                xp.full(shape, 6.1166074032049394e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.3567904601769714e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.3435240115360257e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.275533769696853e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.799644206076212e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.7211242950823e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.1152308960305e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.2385379059403645e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999999974992, dtype=xp.float64, device=device),
                xp.full(shape, 1.1183070185240909e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.4109759042890555e-10, dtype=xp.float64, device=device),
                xp.full(shape, 7.165971754354207e-27, dtype=xp.float64, device=device),
                xp.full(shape, -1.137679254836398e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.4985834590280605e-9, dtype=xp.float64, device=device),
                xp.full(shape, -7.875243930366698e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.3814947891215836e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.9629696734447733e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.317574001364728e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.313377565073227e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.977676184969275e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.4544619327658281e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999863626, dtype=xp.float64, device=device),
                xp.full(shape, 4.567551376708713e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3314673504276346e-10, dtype=xp.float64, device=device),
                xp.full(shape, 6.535240170756893e-27, dtype=xp.float64, device=device),
                xp.full(shape, -6.366078269232128e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.984805203302296e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.532722330170868e-9, dtype=xp.float64, device=device),
                xp.full(shape, 8.073389902285575e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.1658239199122582e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.4003735813579876e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.4240651694587181e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.2424099596222878e-8, dtype=xp.float64, device=device),
                xp.full(shape, -9.344387934569763e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.99999999999262, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0466538552704496e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.295839090666561e-11, dtype=xp.float64, device=device),
                xp.full(shape, -5.336928555561432e-27, dtype=xp.float64, device=device),
                xp.full(shape, -3.533922059541615e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.1168428680906498e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.5870564191729225e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.677368956162913e-9, dtype=xp.float64, device=device),
                xp.full(shape, -6.862120246463073e-9, dtype=xp.float64, device=device),
                xp.full(shape, 8.383014596551928e-9, dtype=xp.float64, device=device),
                xp.full(shape, -8.68085618975237e-9, dtype=xp.float64, device=device),
                xp.full(shape, 7.724593655125848e-9, dtype=xp.float64, device=device),
                xp.full(shape, -5.936934192430349e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999960367, dtype=xp.float64, device=device),
                xp.full(shape, 1.1657490856234954e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.966678910279714e-11, dtype=xp.float64, device=device),
                xp.full(shape, 7.267119094359454e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9461518403559842e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.233315680816724e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.4642385249388923e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.6865686376258555e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.003195517993286e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.971956400399954e-9, dtype=xp.float64, device=device),
                xp.full(shape, -5.240590122471571e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.753778903046029e-9, dtype=xp.float64, device=device),
                xp.full(shape, -3.73106745538556e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999978879, dtype=xp.float64, device=device),
                xp.full(shape, -3.653553710292894e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.1398627641375963e-11, dtype=xp.float64, device=device),
                xp.full(shape, -1.184483117136375e-27, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0632443109308679e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.450668021150744e-10, dtype=xp.float64, device=device),
                xp.full(shape, -8.218338594738295e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.5298747568870533e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.3146993693989898e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.921786278251705e-9, dtype=xp.float64, device=device),
                xp.full(shape, -3.1334008283890845e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.896027048096999e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.3197188030082912e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999999998883, dtype=xp.float64, device=device),
                xp.full(shape, -9.148196792145288e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.145385999966885e-11, dtype=xp.float64, device=device),
                xp.full(shape, -4.688921042900047e-28, dtype=xp.float64, device=device),
                xp.full(shape, -5.762723312333389e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.8947339110109356e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5743492178104087e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.637457638964819e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.3265909785587057e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.701318104413752e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.8556705573120467e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.7466689998810825e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.4269808127280432e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999994138, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8065376341639343e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.083099127704228e-12, dtype=xp.float64, device=device),
                xp.full(shape, -3.143940230413482e-28, dtype=xp.float64, device=device),
                xp.full(shape, -3.09857861817434e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.0319486586614502e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5249582860901483e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.835017917412402e-10, dtype=xp.float64, device=device),
                xp.full(shape, -7.536135292630648e-10, dtype=xp.float64, device=device),
                xp.full(shape, 9.816556962824758e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.0885891271768286e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.0430470317751503e-9, dtype=xp.float64, device=device),
                xp.full(shape, -8.68633764580037e-10, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999996947, dtype=xp.float64, device=device),
                xp.full(shape, 1.1858338113178907e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.20556797853678e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.3410256670952878e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6528709889330267e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.574891758498438e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3821810818573476e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.6835017329424585e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.2436869795924824e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.612921078305618e-10, dtype=xp.float64, device=device),
                xp.full(shape, -6.326048045132622e-10, dtype=xp.float64, device=device),
                xp.full(shape, 6.167660518532538e-10, dtype=xp.float64, device=device),
                xp.full(shape, -5.233073943737663e-10, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999998422, dtype=xp.float64, device=device),
                xp.full(shape, -1.9944838376115e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6760700398339795e-12, dtype=xp.float64, device=device),
                xp.full(shape, -3.929218372593188e-29, dtype=xp.float64, device=device),
                xp.full(shape, -8.746990520383577e-12, dtype=xp.float64, device=device),
                xp.full(shape, 2.987354783884356e-11, dtype=xp.float64, device=device),
                xp.full(shape, -7.503562538522275e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.4767480390556136e-10, dtype=xp.float64, device=device),
                xp.full(shape, -2.368831273985024e-10, dtype=xp.float64, device=device),
                xp.full(shape, 3.1804837402011234e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6419327718819073e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.6115676447490904e-10, dtype=xp.float64, device=device),
                xp.full(shape, -3.12050043842646e-10, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999191, dtype=xp.float64, device=device),
                xp.full(shape, 1.5280825301114363e-17, dtype=xp.float64, device=device),
                xp.full(shape, 8.695336818231108e-13, dtype=xp.float64, device=device),
                xp.full(shape, 4.985571391287015e-29, dtype=xp.float64, device=device),
                xp.full(shape, -4.592224757128302e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.5878613438420325e-11, dtype=xp.float64, device=device),
                xp.full(shape, -4.039872202514024e-11, dtype=xp.float64, device=device),
                xp.full(shape, 8.05787164063805e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3107912272482422e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.786032507258423e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0772384577999934e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.0944157108231606e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8419798236164073e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999999999999588, dtype=xp.float64, device=device),
                xp.full(shape, 6.605527457311441e-18, dtype=xp.float64, device=device),
                xp.full(shape, 4.4759758010555483e-13, dtype=xp.float64, device=device),
                xp.full(shape, -5.911871135238578e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3918495686890573e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.371764895069656e-12, dtype=xp.float64, device=device),
                xp.full(shape, -2.157102613946313e-11, dtype=xp.float64, device=device),
                xp.full(shape, 4.3596538999721275e-11, dtype=xp.float64, device=device),
                xp.full(shape, -7.19040614129905e-11, dtype=xp.float64, device=device),
                xp.full(shape, 9.940174275961944e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1738657422447427e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.202964482335722e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0764250133376075e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999999999999792, dtype=xp.float64, device=device),
                xp.full(shape, -3.743586317064651e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.286104743914014e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.4073315682559187e-31, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2359253771785131e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.3782775554406484e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.142305639133115e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.3388876235675108e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.910255565381019e-11, dtype=xp.float64, device=device),
                xp.full(shape, 5.4830572038744475e-11, dtype=xp.float64, device=device),
                xp.full(shape, -6.57278674545509e-11, dtype=xp.float64, device=device),
                xp.full(shape, 6.843756543265486e-11, dtype=xp.float64, device=device),
                xp.full(shape, -6.228095542692432e-11, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999896, dtype=xp.float64, device=device),
                xp.full(shape, 1.2589137041175947e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.158541497248798e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2583310322604964e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.335773813079361e-13, dtype=xp.float64, device=device),
                xp.full(shape, 2.2712994861045232e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.9993920718844395e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2442280344102387e-11, dtype=xp.float64, device=device),
                xp.full(shape, -2.108140231193993e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.997716691007519e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6466986755756406e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.856695951498228e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5681742578819605e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999999999999948, dtype=xp.float64, device=device),
                xp.full(shape, 3.4199697582877584e-17, dtype=xp.float64, device=device),
                xp.full(shape, 5.825512492064299e-14, dtype=xp.float64, device=device),
                xp.full(shape, -2.029295142173101e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2222365971730627e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1687813702307294e-12, dtype=xp.float64, device=device),
                xp.full(shape, -3.125003090474249e-12, dtype=xp.float64, device=device),
                xp.full(shape, 6.563434945469471e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1267999014942138e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.624469597061292e-11, dtype=xp.float64, device=device),
                xp.full(shape, -2.004881113036987e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.1529850363752784e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0242620322731056e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999999999999974, dtype=xp.float64, device=device),
                xp.full(shape, -4.769275702781805e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.90645602176912e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3305707992840653e-30, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.6257988371771005e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.965992962895168e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6144203622382294e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.4332857824002007e-12, dtype=xp.float64, device=device),
                xp.full(shape, -5.971135347728781e-12, dtype=xp.float64, device=device),
                xp.full(shape, 8.725679591159125e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0922795689886128e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1906814109639391e-11, dtype=xp.float64, device=device),
                xp.full(shape, -1.137319799355374e-11, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999988, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1611082348152417e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4388000636130277e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.2903737232991107e-30, dtype=xp.float64, device=device),
                xp.full(shape, -8.138212859811185e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.020824430422733e-13, dtype=xp.float64, device=device),
                xp.full(shape, -8.271995330300625e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.7809142166650914e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1371788017658128e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.645863563242169e-12, dtype=xp.float64, device=device),
                xp.full(shape, -5.897292629424102e-12, dtype=xp.float64, device=device),
                xp.full(shape, 6.523818859794091e-12, dtype=xp.float64, device=device),
                xp.full(shape, -6.32854811043166e-12, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999994, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3737818785805975e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.067148467478637e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7131231753496945e-31, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.04152552983934e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.517274446687032e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.2037391033392517e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.160870899024988e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6341913040695936e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.4520278980129324e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1554523602913135e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.5414535287507847e-12, dtype=xp.float64, device=device),
                xp.full(shape, -3.487669558131129e-12, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999997, dtype=xp.float64, device=device),
                xp.full(shape, 3.9455392450294486e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.4442530864053937e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0131972675268622e-31, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.991208815578118e-14, dtype=xp.float64, device=device),
                xp.full(shape, 7.559642207127454e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1188354483127837e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.673017726946787e-13, dtype=xp.float64, device=device),
                xp.full(shape, -8.440271786754262e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828852773579093e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.673308167893441e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.904824388948847e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9040873751765747e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999999999999999, dtype=xp.float64, device=device),
                xp.full(shape, -2.948215620587648e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6655319635739826e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.212480243925439e-32, dtype=xp.float64, device=device),
                xp.full(shape, -9.732952412135426e-15, dtype=xp.float64, device=device),
                xp.full(shape, 3.73627831175717e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0592506445119051e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.36391004258819e-13, dtype=xp.float64, device=device),
                xp.full(shape, -4.322232924623007e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.653725275398313e-13, dtype=xp.float64, device=device),
                xp.full(shape, -8.794494148692024e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.0151761847270726e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.029485022646044e-12, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999999, dtype=xp.float64, device=device),
                xp.full(shape, 4.4301696481353265e-17, dtype=xp.float64, device=device),
                xp.full(shape, 7.991309694390432e-16, dtype=xp.float64, device=device),
                xp.full(shape, 6.672970741700104e-33, dtype=xp.float64, device=device),
                xp.full(shape, -4.719867288249296e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.8318100457570162e-14, dtype=xp.float64, device=device),
                xp.full(shape, -5.252235131800736e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.1858862541632534e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1946539508733395e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.4211114488702377e-13, dtype=xp.float64, device=device),
                xp.full(shape, -4.581212016237566e-13, dtype=xp.float64, device=device),
                xp.full(shape, 5.361167082136372e-13, dtype=xp.float64, device=device),
                xp.full(shape, -5.513181076420298e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.1283791670955126, dtype=xp.float64, device=device),
                xp.full(shape, 1.533545961316588e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.37612638903183754, dtype=xp.float64, device=device),
                xp.full(shape, 1.3391897206017919e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.11283791670955126, dtype=xp.float64, device=device),
                xp.full(shape, -4.01756909398479e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.026866170645131252, dtype=xp.float64, device=device),
                xp.full(shape, 4.60810242646118e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.005223977625442188, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008548327023451197, dtype=xp.float64, device=device),
                xp.full(shape, 0.00012055332982524353, dtype=xp.float64, device=device),
                xp.full(shape, -1.4925651265067278e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.646275630305491e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.6607507810046507e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.223262589242022e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.20911767705937584, dtype=xp.float64, device=device),
                xp.full(shape, 8.912959283486115e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0893988034775672, dtype=xp.float64, device=device),
                xp.full(shape, 8.838477444802629e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.20426227565204388, dtype=xp.float64, device=device),
                xp.full(shape, 1.1183430406634974e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.33760015003601695, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9474623506938685e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.09973743928322455, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.7017179241508805e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.09379973706456325, dtype=xp.float64, device=device),
                xp.full(shape, -5.655081242106475e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.03245913404206175, dtype=xp.float64, device=device),
                xp.full(shape, 1.665220413103222e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.02059438854883318, dtype=xp.float64, device=device),
                xp.full(shape, -6.845790589147733e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.007920890686525501, dtype=xp.float64, device=device),
                xp.full(shape, 0.003674427328112334, dtype=xp.float64, device=device),
                xp.full(shape, -0.00154594936907527, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005485671070182513, dtype=xp.float64, device=device),
                xp.full(shape, 0.00025137747492466546, dtype=xp.float64, device=device),
                xp.full(shape, 7.011075462682848e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.502662994474065e-5, dtype=xp.float64, device=device),
                xp.full(shape, -7.804713558122051e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.267403617645804e-6, dtype=xp.float64, device=device),
                xp.full(shape, 7.65993404033365e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.5283090841450894e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.341468633501595, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8675855696803967e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0233954666001974, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0787581806689907e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.31981108331256164, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1799958085314142e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.27450451317661545, dtype=xp.float64, device=device),
                xp.full(shape, 2.4309511514140478e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1494950246213667, dtype=xp.float64, device=device),
                xp.full(shape, 1.7335678503631858e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.06366447587531379, dtype=xp.float64, device=device),
                xp.full(shape, -3.346212568820418e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.04649705613604298, dtype=xp.float64, device=device),
                xp.full(shape, 6.962524895118389e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.011006685672451827, dtype=xp.float64, device=device),
                xp.full(shape, 5.685068951697931e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.010823552204455222, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013885533110006877, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020109716405070084, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00011295806222620413, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.000310575905067944, dtype=xp.float64, device=device),
                xp.full(shape, 9.984493402276593e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.099960337862615e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.5846821240219481e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.7168398808373456e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.4676093645344185e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.3104518765634326e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.463898135749933, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0813428544234158e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9318121761288343, dtype=xp.float64, device=device),
                xp.full(shape, 3.523085840385076e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.407667827056365, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5357127439153646e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.1917009424848383, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3608667885509407e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.1778238568540134, dtype=xp.float64, device=device),
                xp.full(shape, -7.786901999861512e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.02639110779599915, dtype=xp.float64, device=device),
                xp.full(shape, 1.2819715919662955e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.051268398381320114, dtype=xp.float64, device=device),
                xp.full(shape, 2.7418908912853424e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.00012495270337950195, dtype=xp.float64, device=device),
                xp.full(shape, 5.464986688928502e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.010972418665493606, dtype=xp.float64, device=device),
                xp.full(shape, -0.0010910592848023372, dtype=xp.float64, device=device),
                xp.full(shape, -0.001855184519779132, dtype=xp.float64, device=device),
                xp.full(shape, 0.00032610846976827645, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002573098212107984, dtype=xp.float64, device=device),
                xp.full(shape, -6.330858623903027e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.9974226161118734e-5, dtype=xp.float64, device=device),
                xp.full(shape, 9.586690046236576e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.9789626490634996e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.2084721236774505e-6, dtype=xp.float64, device=device),
                xp.full(shape, -5.969350030615486e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.5736744566155919, dtype=xp.float64, device=device),
                xp.full(shape, 4.3932481677630634e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8223213592243077, dtype=xp.float64, device=device),
                xp.full(shape, 2.747621433537287e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.4625557645636731, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5455370563634107e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.1006487080300585, dtype=xp.float64, device=device),
                xp.full(shape, 1.2629551190331816e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.18249270398801165, dtype=xp.float64, device=device),
                xp.full(shape, 3.495541473723288e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.010866245988285072, dtype=xp.float64, device=device),
                xp.full(shape, -4.71494528237921e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.04662729994066633, dtype=xp.float64, device=device),
                xp.full(shape, 3.1893335157359403e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.010080874630532106, dtype=xp.float64, device=device),
                xp.full(shape, -8.5391956254343e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.00857394127808135, dtype=xp.float64, device=device),
                xp.full(shape, -0.0030319127268080785, dtype=xp.float64, device=device),
                xp.full(shape, -0.001183166045448785, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006171367917623725, dtype=xp.float64, device=device),
                xp.full(shape, 0.00012141100852358147, dtype=xp.float64, device=device),
                xp.full(shape, -9.753883356038345e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.17232921842211e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.2689154154180821e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.519430721488966e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.4019473453794282e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.4808619368430419e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.6690846628860813, dtype=xp.float64, device=device),
                xp.full(shape, 2.1626326156388984e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7033687321576001, dtype=xp.float64, device=device),
                xp.full(shape, -6.446253503471607e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.48356600335835004, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3323776331966633e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.012821825846622918, dtype=xp.float64, device=device),
                xp.full(shape, -4.607313290893072e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.1655961704208933, dtype=xp.float64, device=device),
                xp.full(shape, 8.204018979971081e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.04169239911175879, dtype=xp.float64, device=device),
                xp.full(shape, 1.5250332168196682e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.03460447064912683, dtype=xp.float64, device=device),
                xp.full(shape, -1.958914520751776e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.016724068427925814, dtype=xp.float64, device=device),
                xp.full(shape, -1.844869471747078e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.004540794449477428, dtype=xp.float64, device=device),
                xp.full(shape, -0.003945634679655738, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002647275781211199, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006787402584816064, dtype=xp.float64, device=device),
                xp.full(shape, -3.7662082157978574e-5, dtype=xp.float64, device=device),
                xp.full(shape, -9.173629058827225e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.397623679139005e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.00766680709524e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.4955698459700938e-6, dtype=xp.float64, device=device),
                xp.full(shape, -9.086412795989783e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.694557303698708e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.749464025586362, dtype=xp.float64, device=device),
                xp.full(shape, 1.9451069995767674e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5831131597762814, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0137548873885585e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.47377944231822866, dtype=xp.float64, device=device),
                xp.full(shape, 2.3300652363920425e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.06225947799694671, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2827411365320867e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.13263356783648328, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8970397330638145e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.06178375294594108, dtype=xp.float64, device=device),
                xp.full(shape, 1.0013601638013357e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.018635851666869832, dtype=xp.float64, device=device),
                xp.full(shape, 2.634171306747865e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.01903659721931885, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3732969892180109e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00012658797558368014, dtype=xp.float64, device=device),
                xp.full(shape, -0.003724416732681274, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005827131900679309, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005233673804515168, dtype=xp.float64, device=device),
                xp.full(shape, -0.000159162543338002, dtype=xp.float64, device=device),
                xp.full(shape, -5.3912902425511327e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.7246203692188784e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.7232630029868068e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.5554407778375545e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.123580171611295e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.0121641410247183e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.8151024010343998, dtype=xp.float64, device=device),
                xp.full(shape, 1.1420613234291202e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.46854458689539813, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2950676961661305e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.4392605502144357, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5614315964080858e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.11835631491888964, dtype=xp.float64, device=device),
                xp.full(shape, -6.740841913668833e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0909406607865824, dtype=xp.float64, device=device),
                xp.full(shape, -4.790444707491474e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.06960964227063529, dtype=xp.float64, device=device),
                xp.full(shape, 3.471724774827517e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.0024978296668484454, dtype=xp.float64, device=device),
                xp.full(shape, 1.9068899179593104e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.01724278586805709, dtype=xp.float64, device=device),
                xp.full(shape, 1.0526009491564172e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.0035060287235012142, dtype=xp.float64, device=device),
                xp.full(shape, -0.0026223412680594594, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011149829830502931, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002390564717534499, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00020628938934601318, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.959814884836448e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.7733334631332864e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.9763953530539793e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.8876189260546865e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.453288401557487e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.857477053371512e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.8670582694349528, dtype=xp.float64, device=device),
                xp.full(shape, -3.319524979800146e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.36490289117800395, dtype=xp.float64, device=device),
                xp.full(shape, 4.969973813452852e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.3877093218766292, dtype=xp.float64, device=device),
                xp.full(shape, 5.127743679057427e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.15299313926994437, dtype=xp.float64, device=device),
                xp.full(shape, -5.288809710523541e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.04795883538838512, dtype=xp.float64, device=device),
                xp.full(shape, 1.9677940020323182e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.06628044682104699, dtype=xp.float64, device=device),
                xp.full(shape, -2.905035461368836e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.010685302145551441, dtype=xp.float64, device=device),
                xp.full(shape, 5.612230803180715e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.012537306329873547, dtype=xp.float64, device=device),
                xp.full(shape, 6.938393937706861e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.005619929596490827, dtype=xp.float64, device=device),
                xp.full(shape, -0.0011108817427484111, dtype=xp.float64, device=device),
                xp.full(shape, 0.0012351609652658587, dtype=xp.float64, device=device),
                xp.full(shape, -5.68299922038201e-5, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001770819564012205, dtype=xp.float64, device=device),
                xp.full(shape, 3.696057506629523e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.774139443553409e-5, dtype=xp.float64, device=device),
                xp.full(shape, -7.089423502448649e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.1303717715534261e-6, dtype=xp.float64, device=device),
                xp.full(shape, 9.214490394789493e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.3173552006139262e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9069217197816865, dtype=xp.float64, device=device),
                xp.full(shape, 3.640648704844757e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2754431531414426, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2428707516403356e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.32708874435546303, dtype=xp.float64, device=device),
                xp.full(shape, -9.527038487926566e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.16713087156759407, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3757469672569993e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.009795626458562044, dtype=xp.float64, device=device),
                xp.full(shape, 6.847439226101968e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.05479218403809519, dtype=xp.float64, device=device),
                xp.full(shape, -2.420931933335403e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.019076405792796132, dtype=xp.float64, device=device),
                xp.full(shape, 1.3500195621415343e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.006573406138895404, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8524085278543993e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.006039281188798031, dtype=xp.float64, device=device),
                xp.full(shape, 0.00031553689781426265, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009987099758890514, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002672638735273531, dtype=xp.float64, device=device),
                xp.full(shape, -9.842371846937663e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.5672315298987126e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.5345713156822624e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.452392114554713e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.898337600138279e-7, dtype=xp.float64, device=device),
                xp.full(shape, 7.241301967214591e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.623521175743042e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9365685747113888, dtype=xp.float64, device=device),
                xp.full(shape, -5.454829038530475e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20151851572462268, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7595923751592413e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.26449305188856725, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.0516523874778865e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.16425858182762212, dtype=xp.float64, device=device),
                xp.full(shape, 3.027095329464866e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.019630343694854602, dtype=xp.float64, device=device),
                xp.full(shape, 1.142955625595819e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.038971644108487975, dtype=xp.float64, device=device),
                xp.full(shape, 2.741892175812787e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.02228485261609138, dtype=xp.float64, device=device),
                xp.full(shape, 1.531654805226843e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009221431519390587, dtype=xp.float64, device=device),
                xp.full(shape, -4.482150212083874e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.005077903782321014, dtype=xp.float64, device=device),
                xp.full(shape, 0.00130174965696659, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005610291652369256, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003468955401169263, dtype=xp.float64, device=device),
                xp.full(shape, -9.121019683951495e-6, dtype=xp.float64, device=device),
                xp.full(shape, 5.076291025335742e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.315246418656617e-6, dtype=xp.float64, device=device),
                xp.full(shape, -4.829759385821619e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.7587840879095592e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.606237728209554e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.2796689795199814e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.95794060605646, dtype=xp.float64, device=device),
                xp.full(shape, 3.2564962193065506e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.14289802537593801, dtype=xp.float64, device=device),
                xp.full(shape, 1.1548062758652168e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2054159114779109, dtype=xp.float64, device=device),
                xp.full(shape, -9.87828931808509e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.1492242400410186, dtype=xp.float64, device=device),
                xp.full(shape, 2.8797267266712497e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.03878295203684516, dtype=xp.float64, device=device),
                xp.full(shape, 2.0180404470171594e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.02246707459111962, dtype=xp.float64, device=device),
                xp.full(shape, 4.0432164765624955e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.02110759378473686, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6851821004203393e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0033198868303693963, dtype=xp.float64, device=device),
                xp.full(shape, -4.781939294679268e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.003329971481351039, dtype=xp.float64, device=device),
                xp.full(shape, 0.0017092744402256313, dtype=xp.float64, device=device),
                xp.full(shape, 0.00010057852845275635, dtype=xp.float64, device=device),
                xp.full(shape, -0.000305987023791715, dtype=xp.float64, device=device),
                xp.full(shape, 5.8070220276359745e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.0309563655422633e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.3881929855896287e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.0919196384056116e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.820077859891479e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.8598838377020814e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.9708884060470465e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9728746138209335, dtype=xp.float64, device=device),
                xp.full(shape, -5.190525791665283e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.09821228080128248, dtype=xp.float64, device=device),
                xp.full(shape, 6.16199678405586e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.15345668875200388, dtype=xp.float64, device=device),
                xp.full(shape, -7.026034761102116e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.12711329051624323, dtype=xp.float64, device=device),
                xp.full(shape, -9.769482843670272e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.04815502863181372, dtype=xp.float64, device=device),
                xp.full(shape, 1.0116820091594937e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.008037094259989391, dtype=xp.float64, device=device),
                xp.full(shape, -3.035415855916537e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.017027327562228134, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0785043479944754e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0056878916474258, dtype=xp.float64, device=device),
                xp.full(shape, 2.9557101855860014e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.001426880374273183, dtype=xp.float64, device=device),
                xp.full(shape, 0.0016014235058443163, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00024677722348320395, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00019194395337594818, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.73758928784392e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.0651986860232575e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.2875922315455361e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.931549067241092e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.1233414079232247e-6, dtype=xp.float64, device=device),
                xp.full(shape, -4.1886669572077143e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.1179963994431967e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.982989716601978, dtype=xp.float64, device=device),
                xp.full(shape, 4.892216560995362e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.06542348334839115, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.3961179461789815e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.11040212815041006, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9898918216735418e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.10239456638641427, dtype=xp.float64, device=device),
                xp.full(shape, 4.8290009481038376e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.04959470600506702, dtype=xp.float64, device=device),
                xp.full(shape, -2.644158121306252e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0027580566374959575, dtype=xp.float64, device=device),
                xp.full(shape, -9.757438524957824e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.011673848076093063, dtype=xp.float64, device=device),
                xp.full(shape, -4.763688428394072e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.006285142617043907, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8104335893682434e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00015000566811688472, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011658589388813725, dtype=xp.float64, device=device),
                xp.full(shape, -0.0004201450662042802, dtype=xp.float64, device=device),
                xp.full(shape, -6.186877195886975e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.10589354484692e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.2319063460158412e-5, dtype=xp.float64, device=device),
                xp.full(shape, -7.719309269329318e-6, dtype=xp.float64, device=device),
                xp.full(shape, 3.262058147770815e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.1160882364794107e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.013501541520475e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.0105887169513732e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9896306257947752, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.6662088208165306e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.042240575617668474, dtype=xp.float64, device=device),
                xp.full(shape, 3.286324031273604e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.07656104330702411, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.9564623067035655e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.07843106879009798, dtype=xp.float64, device=device),
                xp.full(shape, 8.977801822207313e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.04555780832201826, dtype=xp.float64, device=device),
                xp.full(shape, 1.1718742241276597e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.009500090396433842, dtype=xp.float64, device=device),
                xp.full(shape, 9.536362313754382e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.006409110938026089, dtype=xp.float64, device=device),
                xp.full(shape, -5.945376677137861e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.005580930163485854, dtype=xp.float64, device=device),
                xp.full(shape, 1.267536047077312e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011554780650382228, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006197799778151874, dtype=xp.float64, device=device),
                xp.full(shape, -0.0004300885646315529, dtype=xp.float64, device=device),
                xp.full(shape, 4.031518970197249e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.298638717718364e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.046052573099886e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.6894080249633399e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.9414794281180718e-6, dtype=xp.float64, device=device),
                xp.full(shape, -4.6850816903346863e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.2427873636330325e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.211081648156019e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9938568063952132, dtype=xp.float64, device=device),
                xp.full(shape, -3.254802273021928e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.02643347677803051, dtype=xp.float64, device=device),
                xp.full(shape, -8.017209501511224e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.05121486125743411, dtype=xp.float64, device=device),
                xp.full(shape, -3.982295695071489e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.057341370198175555, dtype=xp.float64, device=device),
                xp.full(shape, 4.924995980679862e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.03847783196033787, dtype=xp.float64, device=device),
                xp.full(shape, 2.6191199095440083e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.012617908709809179, dtype=xp.float64, device=device),
                xp.full(shape, 5.9798955521382685e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.002111689147671669, dtype=xp.float64, device=device),
                xp.full(shape, 3.620368262557004e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0041732347567013835, dtype=xp.float64, device=device),
                xp.full(shape, 4.956517039421784e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015689057679190172, dtype=xp.float64, device=device),
                xp.full(shape, 0.00013596121928235853, dtype=xp.float64, device=device),
                xp.full(shape, -0.000331601553434919, dtype=xp.float64, device=device),
                xp.full(shape, 9.45659840776163e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.9705727102446582e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.9210051079427608e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.7185459969368395e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.6761075624526843e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.277169286994964e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.0309522585305568e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.3158472578221465e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9964637508747902, dtype=xp.float64, device=device),
                xp.full(shape, -1.068842421162785e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01603271410867742, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3304219921159291e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.03306747284914718, dtype=xp.float64, device=device),
                xp.full(shape, -1.809653765692749e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.04012353713135156, dtype=xp.float64, device=device),
                xp.full(shape, 1.4861450285630003e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.030354906716990575, dtype=xp.float64, device=device),
                xp.full(shape, 1.455875597821553e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.013005736902111754, dtype=xp.float64, device=device),
                xp.full(shape, 6.949357719163098e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008468023290043447, dtype=xp.float64, device=device),
                xp.full(shape, -3.467733444874842e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0025975955090061908, dtype=xp.float64, device=device),
                xp.full(shape, 3.124151490175394e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015208428262608194, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00019196494639611635, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00019118651761343625, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0001031073898790057, dtype=xp.float64, device=device),
                xp.full(shape, -6.475511124269651e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.2486056282822075e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.532849963617212e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.9936400276303323e-7, dtype=xp.float64, device=device),
                xp.full(shape, -6.072211496599795e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.1368403769081085e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.0447906616345105e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9980225088163892, dtype=xp.float64, device=device),
                xp.full(shape, -5.888411957796996e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.009425146402332227, dtype=xp.float64, device=device),
                xp.full(shape, 5.277070813275877e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.02061750775510175, dtype=xp.float64, device=device),
                xp.full(shape, 6.887844528247329e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.026925483342079306, dtype=xp.float64, device=device),
                xp.full(shape, 6.989040781671626e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.022577244820365324, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5361222663391815e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.011677444215195868, dtype=xp.float64, device=device),
                xp.full(shape, -5.135515665257373e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.0024942044548162336, dtype=xp.float64, device=device),
                xp.full(shape, 5.4140053889717245e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.001221466076500775, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2838001743673516e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0012024616437612684, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00034702267306435485, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.194853942516802e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.142415195467204e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.0299746425796616e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.651247808735335e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.130411926553033e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.288308886643379e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.109241208874671e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.4888121814398043e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.178376220027119e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9989259267092776, dtype=xp.float64, device=device),
                xp.full(shape, 1.44485056626703e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0053702865406233535, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9738890802775398e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.012418787625191505, dtype=xp.float64, device=device),
                xp.full(shape, 6.87711849772228e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.01735553540862912, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1057149562823413e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.015927741941163583, dtype=xp.float64, device=device),
                xp.full(shape, 2.3828141196520885e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.009526500672987579, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1397486477489272e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0030959464177843033, dtype=xp.float64, device=device),
                xp.full(shape, 2.8740148649390474e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00022267841991336604, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.420496407889336e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.000792153051037623, dtype=xp.float64, device=device),
                xp.full(shape, -0.000363780069577846, dtype=xp.float64, device=device),
                xp.full(shape, 2.742107310613032e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.7998332920283115e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.265406542102718e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.2906237947717483e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.560958028117427e-6, dtype=xp.float64, device=device),
                xp.full(shape, -9.494270959788154e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.1216098429023817e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.1124918970256132e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.9368229134140708e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9994334567454198, dtype=xp.float64, device=device),
                xp.full(shape, 2.8334248938079584e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0029657539001367375, dtype=xp.float64, device=device),
                xp.full(shape, -8.485652112637832e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.007229025131583297, dtype=xp.float64, device=device),
                xp.full(shape, -2.268430987493522e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.010758581205443946, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6203597822810243e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.01070234580027371, dtype=xp.float64, device=device),
                xp.full(shape, 4.807056454719074e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.007207212793633683, dtype=xp.float64, device=device),
                xp.full(shape, 1.6033982527993237e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.0030019015147543784, dtype=xp.float64, device=device),
                xp.full(shape, -4.524439853243974e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00037460693738639847, dtype=xp.float64, device=device),
                xp.full(shape, 1.086781876401801e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004149885078346731, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002976256795689143, dtype=xp.float64, device=device),
                xp.full(shape, 7.131678406367684e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.709608190123969e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.7750856613471567e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.245585321146214e-6, dtype=xp.float64, device=device),
                xp.full(shape, 8.623983978283523e-7, dtype=xp.float64, device=device),
                xp.full(shape, -8.059235920405876e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.4499835487522694e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.735334637140381e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.101799767013176e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997098311383266, dtype=xp.float64, device=device),
                xp.full(shape, 2.828981513568499e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015874536692229567, dtype=xp.float64, device=device),
                xp.full(shape, 6.703415465223938e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.004067850027383827, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3953765706777317e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.006420092573706385, dtype=xp.float64, device=device),
                xp.full(shape, 2.0616508387012822e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.006869793600933364, dtype=xp.float64, device=device),
                xp.full(shape, -2.167284294114656e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.005115510668844783, dtype=xp.float64, device=device),
                xp.full(shape, -4.08263625733463e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.0025375537360560214, dtype=xp.float64, device=device),
                xp.full(shape, 1.6304658262594706e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006398731117922579, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6970524266382113e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00013384280262723213, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00020063581212233513, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.90315776901395e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.990215803782263e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.027032682645226e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.611601581924312e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.3384102303412297e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.5689689460528506e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.8456046156179448e-7, dtype=xp.float64, device=device),
                xp.full(shape, -5.355819755164073e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.20556574926082e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998557114825746, dtype=xp.float64, device=device),
                xp.full(shape, -5.179809999505048e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0008235601143850599, dtype=xp.float64, device=device),
                xp.full(shape, 1.7129077228030837e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0022133178074098484, dtype=xp.float64, device=device),
                xp.full(shape, -8.669197656133661e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0036910077001476253, dtype=xp.float64, device=device),
                xp.full(shape, 5.053142520206048e-21, dtype=xp.float64, device=device),
                xp.full(shape, -0.004222018994603422, dtype=xp.float64, device=device),
                xp.full(shape, 3.6543804602901523e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.003431368109154391, dtype=xp.float64, device=device),
                xp.full(shape, 1.7635196679395413e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0019480621992232295, dtype=xp.float64, device=device),
                xp.full(shape, 3.0917075773736307e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006788410674620295, dtype=xp.float64, device=device),
                xp.full(shape, 3.3700542521704284e-20, dtype=xp.float64, device=device),
                xp.full(shape, -3.865444236750147e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00010891158225924764, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.541187632939379e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.4140726109588021e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.577023337289291e-6, dtype=xp.float64, device=device),
                xp.full(shape, 3.473166585870731e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.617788030443542e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.2121715994550025e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.4462779462305458e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.120556031668923e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.8700021465087523e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999303492456073, dtype=xp.float64, device=device),
                xp.full(shape, 4.7859074825595774e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004141120318701683, dtype=xp.float64, device=device),
                xp.full(shape, 9.806619601262272e-21, dtype=xp.float64, device=device),
                xp.full(shape, -0.0011646900896348483, dtype=xp.float64, device=device),
                xp.full(shape, -8.179122622960157e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.002045756574108618, dtype=xp.float64, device=device),
                xp.full(shape, -7.5785776578028e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.002488615152461961, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1462561151882857e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.002185965074287121, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1782916389371365e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0013857115498209862, dtype=xp.float64, device=device),
                xp.full(shape, 1.6867453514529462e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005930503348473114, dtype=xp.float64, device=device),
                xp.full(shape, -3.01443124371654e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00012005032744216182, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.0283888235626205e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.400196756685437e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.5909097158055486e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.904244500351494e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.901580021006396e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.682454772037458e-7, dtype=xp.float64, device=device),
                xp.full(shape, 9.016325136076867e-8, dtype=xp.float64, device=device),
                xp.full(shape, 6.78076975840447e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.292960118971144e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.943391482784688e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999673647128524, dtype=xp.float64, device=device),
                xp.full(shape, 2.530387052943458e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.00020182208573230978, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5288151520683048e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0005928523768386599, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8311384616667796e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.001093728542731606, dtype=xp.float64, device=device),
                xp.full(shape, -8.676092589726504e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0014087963381908262, dtype=xp.float64, device=device),
                xp.full(shape, 6.566155659001635e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.001327217134554739, dtype=xp.float64, device=device),
                xp.full(shape, -6.738721916543549e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0009238877540672949, dtype=xp.float64, device=device),
                xp.full(shape, 8.050997578235096e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004594017139363037, dtype=xp.float64, device=device),
                xp.full(shape, 1.3356173591614666e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013939718637183868, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6672745051132463e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.3802198250074533e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.298536443885526e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.751024266181356e-6, dtype=xp.float64, device=device),
                xp.full(shape, 5.88017963193255e-7, dtype=xp.float64, device=device),
                xp.full(shape, -6.09514544081271e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.659303061232654e-7, dtype=xp.float64, device=device),
                xp.full(shape, 8.21321943840103e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.1815113562734256e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.1207930792120734e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999851585892071, dtype=xp.float64, device=device),
                xp.full(shape, -9.829334083526712e-18, dtype=xp.float64, device=device),
                xp.full(shape, 9.53340029043727e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.093281045312093e-22, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002919603838946414, dtype=xp.float64, device=device),
                xp.full(shape, 1.7615690452942103e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005643077828167686, dtype=xp.float64, device=device),
                xp.full(shape, 5.4181703636115916e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0007667761644732965, dtype=xp.float64, device=device),
                xp.full(shape, 2.6419896563160215e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0007700084666347576, dtype=xp.float64, device=device),
                xp.full(shape, -2.762238933913627e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005815766658301026, dtype=xp.float64, device=device),
                xp.full(shape, -1.374236859208932e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.000325544233402588, dtype=xp.float64, device=device),
                xp.full(shape, 2.1718624438411193e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001246212324495486, dtype=xp.float64, device=device),
                xp.full(shape, 2.1511404477661886e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.979150526149725e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.519802275727711e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.9881717615837882e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.063780246568901e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.037626100048036e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.4958465396614003e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.0754093134957635e-8, dtype=xp.float64, device=device),
                xp.full(shape, -8.649583259291588e-9, dtype=xp.float64, device=device),
                xp.full(shape, -5.24464677135115e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.999993449849224, dtype=xp.float64, device=device),
                xp.full(shape, -3.361347945844607e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.364708704085379e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.9580662999445574e-22, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013912508994272146, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.575646384344205e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002810917871146652, dtype=xp.float64, device=device),
                xp.full(shape, -2.420291288303009e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00040161500573309046, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9356583485770227e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.00042773159617529076, dtype=xp.float64, device=device),
                xp.full(shape, 1.834563309252098e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.000347367486074089, dtype=xp.float64, device=device),
                xp.full(shape, -2.574670238559162e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00021451167572811896, dtype=xp.float64, device=device),
                xp.full(shape, 2.6584831743029053e-21, dtype=xp.float64, device=device),
                xp.full(shape, -9.650310172282537e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.664576010653398e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.6943490480131223e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.45841051921104e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.3428587237324386e-6, dtype=xp.float64, device=device),
                xp.full(shape, -5.201516287906606e-7, dtype=xp.float64, device=device),
                xp.full(shape, -7.211488142461032e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.503965692111817e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.673445545620225e-8, dtype=xp.float64, device=device),
                xp.full(shape, 5.45484235829976e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.4390771610737487e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999971946873958, dtype=xp.float64, device=device),
                xp.full(shape, 4.197440018386497e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.936827746725363e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.258933746231307e-22, dtype=xp.float64, device=device),
                xp.full(shape, -6.415741911027765e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.3110411650507515e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001352248747127786, dtype=xp.float64, device=device),
                xp.full(shape, 1.1148386793875972e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00020258039237294702, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.195252690215343e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002278515574803212, dtype=xp.float64, device=device),
                xp.full(shape, -8.339411951268481e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00019756465675173547, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0594551448955795e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00013273046502567315, dtype=xp.float64, device=device),
                xp.full(shape, 7.828300112125447e-21, dtype=xp.float64, device=device),
                xp.full(shape, -6.758213275972767e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.3939257304252204e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.845156584764905e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.6015000704477618e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.4667610605860533e-6, dtype=xp.float64, device=device),
                xp.full(shape, -5.216313874025607e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.340545002910403e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.098728774803029e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.077710904672465e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.50741273483424e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.3013806920496602e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999988341746511, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.8685282324006045e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.330192337095466e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.33787384038171e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.863503615876566e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.845782728362508e-22, dtype=xp.float64, device=device),
                xp.full(shape, 6.284522708480614e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.582895033168724e-21, dtype=xp.float64, device=device),
                xp.full(shape, -9.847022199908869e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.735175324735595e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001165429871233051, dtype=xp.float64, device=device),
                xp.full(shape, -6.153752013573861e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00010728011354569677, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.242317736170251e-22, dtype=xp.float64, device=device),
                xp.full(shape, 7.761606696492717e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.2077715325144054e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.371271178819247e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.829964181724425e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.8098549867797416e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.1672524060117034e-8, dtype=xp.float64, device=device),
                xp.full(shape, 7.220784328564323e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.835145753502768e-7, dtype=xp.float64, device=device),
                xp.full(shape, 9.313511991544813e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.80559808733018e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.5642574182699395e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.692417504144012e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.4579572719129035e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999529912161, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.4789324442289504e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.4725408019520497e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.750650535079162e-23, dtype=xp.float64, device=device),
                xp.full(shape, -1.2370926606954177e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.777240728602702e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.8223437090865486e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.837316567633812e-22, dtype=xp.float64, device=device),
                xp.full(shape, -4.614935511578609e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.7991734278701144e-22, dtype=xp.float64, device=device),
                xp.full(shape, 5.729579991273553e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.5682028820279313e-21, dtype=xp.float64, device=device),
                xp.full(shape, -5.5732267698830484e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0170979699413646e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.308562964280114e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.927670795728415e-21, dtype=xp.float64, device=device),
                xp.full(shape, -2.6430510108013365e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.2546392516076923e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.240547315084217e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.936720992397698e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.3063932660141208e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.2423366315290487e-7, dtype=xp.float64, device=device),
                xp.full(shape, 8.371276335126353e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.1997594435202303e-8, dtype=xp.float64, device=device),
                xp.full(shape, -5.424779425580018e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.1775546607034507e-9, dtype=xp.float64, device=device),
                xp.full(shape, 5.320246691135476e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999998160959875, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2008251562550133e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4030333138998202e-6, dtype=xp.float64, device=device),
                xp.full(shape, -9.38423595624857e-25, dtype=xp.float64, device=device),
                xp.full(shape, -5.173685345005587e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.00941992811674e-22, dtype=xp.float64, device=device),
                xp.full(shape, 1.225096536850546e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.754216671767946e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.0863155616513416e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.6898514901872317e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.709786492380565e-5, dtype=xp.float64, device=device),
                xp.full(shape, -6.408514542978806e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.77442841377742e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.588518991894453e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.277871247282028e-5, dtype=xp.float64, device=device),
                xp.full(shape, 9.595236064533003e-22, dtype=xp.float64, device=device),
                xp.full(shape, -1.5053921817072805e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.90665850816375e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.1549078820540035e-6, dtype=xp.float64, device=device),
                xp.full(shape, 8.214054833819739e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.680586760848788e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.0063211288499622e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.656824892517797e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.5342773155603603e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.3231159859586857e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.4880404795462096e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.5013232834409785e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999302015868, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5272105766689426e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.494357401381652e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.996426476458742e-23, dtype=xp.float64, device=device),
                xp.full(shape, -2.0947237592767544e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9994044322614925e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.140944308115696e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.18957714491545e-22, dtype=xp.float64, device=device),
                xp.full(shape, -9.101683834253295e-6, dtype=xp.float64, device=device),
                xp.full(shape, 7.148138382038683e-22, dtype=xp.float64, device=device),
                xp.full(shape, 1.2337784554801565e-5, dtype=xp.float64, device=device),
                xp.full(shape, 4.779681940595178e-22, dtype=xp.float64, device=device),
                xp.full(shape, -1.3252152182592777e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.9562856563927773e-22, dtype=xp.float64, device=device),
                xp.full(shape, 1.1497812304895332e-5, dtype=xp.float64, device=device),
                xp.full(shape, -6.363078433144846e-22, dtype=xp.float64, device=device),
                xp.full(shape, -8.119105456833958e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.643000841643163e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.0968916157834457e-6, dtype=xp.float64, device=device),
                xp.full(shape, 6.937633688867253e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.231180785595651e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.5625007010768517e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.022040770551789e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.2174902276787653e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.3806579742444001e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.225302069465647e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.969062353144137e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999743008093, dtype=xp.float64, device=device),
                xp.full(shape, 5.150733041349465e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.0854228461413665e-7, dtype=xp.float64, device=device),
                xp.full(shape, 6.651554887714882e-24, dtype=xp.float64, device=device),
                xp.full(shape, -8.211352456681631e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.998392449119438e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.085965925007549e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.0762210016015212e-23, dtype=xp.float64, device=device),
                xp.full(shape, -3.833033666302558e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1143246249721339e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.4112382469242646e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3874944618578987e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.080107888074082e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.1324860475624498e-22, dtype=xp.float64, device=device),
                xp.full(shape, 5.55173131529185e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1457785110724764e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.162105251759977e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.5623387839834745e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.277911970032952e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.955769955827872e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.3159930627817834e-7, dtype=xp.float64, device=device),
                xp.full(shape, 9.829790339142534e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.1807809173959167e-8, dtype=xp.float64, device=device),
                xp.full(shape, -7.424902424868279e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.412316396087622e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3324368310513424e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.1533367322804092e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999908210709, dtype=xp.float64, device=device),
                xp.full(shape, 3.646274373650921e-17, dtype=xp.float64, device=device),
                xp.full(shape, 7.671841912446446e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.9597438631700676e-24, dtype=xp.float64, device=device),
                xp.full(shape, -3.116685776931369e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.5345931901711696e-23, dtype=xp.float64, device=device),
                xp.full(shape, 8.185295915440909e-7, dtype=xp.float64, device=device),
                xp.full(shape, -6.329960831018677e-24, dtype=xp.float64, device=device),
                xp.full(shape, -1.5587487069262223e-6, dtype=xp.float64, device=device),
                xp.full(shape, -5.716294671938073e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.287407771291884e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.3745046934570182e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.6818650351107674e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4867578272400344e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.5682581606840726e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.6019054526201731e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.033701829777735e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.3365972873056102e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.244383042577383e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.1638055478621786e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.044525099854131e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.066511774837802e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.754781545487185e-9, dtype=xp.float64, device=device),
                xp.full(shape, -3.523155398127494e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.914730565705293e-9, dtype=xp.float64, device=device),
                xp.full(shape, -3.665823738005618e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.7965401924119215e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999996819877, dtype=xp.float64, device=device),
                xp.full(shape, 2.1183250933961244e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.7354794758006753e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.6350720733890876e-24, dtype=xp.float64, device=device),
                xp.full(shape, -1.1454820304915329e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.354075319350005e-24, dtype=xp.float64, device=device),
                xp.full(shape, 3.1066213525955066e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.2080940902998423e-23, dtype=xp.float64, device=device),
                xp.full(shape, -6.122661113499664e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6569171607008696e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.323470959333287e-7, dtype=xp.float64, device=device),
                xp.full(shape, -5.10901470387761e-23, dtype=xp.float64, device=device),
                xp.full(shape, -1.1381301917136133e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.983312276607147e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.139704075577995e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.37539827252978e-23, dtype=xp.float64, device=device),
                xp.full(shape, -9.492426630394869e-7, dtype=xp.float64, device=device),
                xp.full(shape, 6.617139078546686e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.8543114645060835e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.8517280171045183e-7, dtype=xp.float64, device=device),
                xp.full(shape, -7.083659317885185e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.9520956543725228e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.320898910468932e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.1122603328392671e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.159376688481685e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9830068432645293e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0860312116856664e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999989312964, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8689675291216215e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.453564107008231e-9, dtype=xp.float64, device=device),
                xp.full(shape, 6.058207448166842e-25, dtype=xp.float64, device=device),
                xp.full(shape, -4.0768495211473e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2684358112672886e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1405823569731546e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.8234403275930614e-24, dtype=xp.float64, device=device),
                xp.full(shape, -2.3234857231851215e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.126380153582753e-23, dtype=xp.float64, device=device),
                xp.full(shape, 3.665838165402388e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.625661652902727e-24, dtype=xp.float64, device=device),
                xp.full(shape, -4.6500461699165674e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.5369531144878309e-23, dtype=xp.float64, device=device),
                xp.full(shape, 4.856702562837107e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.958036443562756e-23, dtype=xp.float64, device=device),
                xp.full(shape, -4.2396939855763937e-7, dtype=xp.float64, device=device),
                xp.full(shape, 3.1186812378481697e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.9361391925868397e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.0077794824170382e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.309870182863455e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.4382060350969389e-8, dtype=xp.float64, device=device),
                xp.full(shape, -3.1784722978809945e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.615743251539343e-11, dtype=xp.float64, device=device),
                xp.full(shape, 5.303427103467398e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.806285428006064e-10, dtype=xp.float64, device=device),
                xp.full(shape, -9.897163929835521e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999996516503, dtype=xp.float64, device=device),
                xp.full(shape, -1.680023973865754e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.166547331952291e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.2362958353396321e-25, dtype=xp.float64, device=device),
                xp.full(shape, -1.4051553785538291e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0918872758534294e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.051366417156668e-8, dtype=xp.float64, device=device),
                xp.full(shape, -8.211662196050072e-25, dtype=xp.float64, device=device),
                xp.full(shape, -8.520584111881747e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.591337288377456e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.39086268734431e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.2302304758372587e-23, dtype=xp.float64, device=device),
                xp.full(shape, -1.8301021487132808e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1666525713535719e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9891502987033094e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.1285693556881632e-23, dtype=xp.float64, device=device),
                xp.full(shape, -1.814548866468871e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.4025675741333956e-7, dtype=xp.float64, device=device),
                xp.full(shape, -9.22192258370555e-8, dtype=xp.float64, device=device),
                xp.full(shape, 5.1453042240786186e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.408114434313335e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.18385346246615e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.6599847910480984e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.2871796958262e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.8144139118029375e-9, dtype=xp.float64, device=device),
                xp.full(shape, -8.446418336935521e-11, dtype=xp.float64, device=device),
                xp.full(shape, -9.393014442613698e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999998898706, dtype=xp.float64, device=device),
                xp.full(shape, 2.9269750388241815e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0280274043253105e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.0258127718643947e-25, dtype=xp.float64, device=device),
                xp.full(shape, -4.69037503223423e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.6868263357192776e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.3923881588270678e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.0215719583347293e-26, dtype=xp.float64, device=device),
                xp.full(shape, -3.0200396529164405e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0341404427383643e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.093855918924384e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.26491032253105e-24, dtype=xp.float64, device=device),
                xp.full(shape, -6.941561969253115e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.906238391945843e-24, dtype=xp.float64, device=device),
                xp.full(shape, 7.835999014937245e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.612417273921599e-24, dtype=xp.float64, device=device),
                xp.full(shape, -7.450458811574866e-8, dtype=xp.float64, device=device),
                xp.full(shape, 6.030270931051332e-8, dtype=xp.float64, device=device),
                xp.full(shape, -4.1780962123189093e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.4791491157788154e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.2521419454751683e-8, dtype=xp.float64, device=device),
                xp.full(shape, 5.292833687735786e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.7974018642994245e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.388569115026798e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9609621485792536e-10, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.6806097976373242e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.406465661863257e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999999966232, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0091072344248352e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.2348317508052715e-10, dtype=xp.float64, device=device),
                xp.full(shape, -5.709458130156454e-27, dtype=xp.float64, device=device),
                xp.full(shape, -1.516327383189971e-9, dtype=xp.float64, device=device),
                xp.full(shape, -5.724196939268177e-26, dtype=xp.float64, device=device),
                xp.full(shape, 4.630695347441817e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1895353117280617e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.0347749759503435e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.5551086975915e-27, dtype=xp.float64, device=device),
                xp.full(shape, 1.8012822194836395e-8, dtype=xp.float64, device=device),
                xp.full(shape, 6.932449162267059e-25, dtype=xp.float64, device=device),
                xp.full(shape, -2.5385634743564235e-8, dtype=xp.float64, device=device),
                xp.full(shape, 8.730888535249113e-25, dtype=xp.float64, device=device),
                xp.full(shape, 2.970985077088398e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5406646076718254e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.9376452498564803e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.482355592494138e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.8049603198922722e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.1321148151594448e-8, dtype=xp.float64, device=device),
                xp.full(shape, -6.1098730118000125e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.8095758691191773e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.0723493053854654e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.24471222909305e-10, dtype=xp.float64, device=device),
                xp.full(shape, -4.95654563872958e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1419293251775755e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.3237362586541578e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999899583, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.6451054161579446e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.865679436750351e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.503844304548703e-27, dtype=xp.float64, device=device),
                xp.full(shape, -4.747858228936106e-10, dtype=xp.float64, device=device),
                xp.full(shape, -2.909474470625014e-26, dtype=xp.float64, device=device),
                xp.full(shape, 1.4903855836611663e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.517008605186782e-26, dtype=xp.float64, device=device),
                xp.full(shape, -3.4279783697201445e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.8396133131921812e-25, dtype=xp.float64, device=device),
                xp.full(shape, 6.151742686612928e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.9173214708773629e-25, dtype=xp.float64, device=device),
                xp.full(shape, -8.954292994516636e-9, dtype=xp.float64, device=device),
                xp.full(shape, 7.191642219308645e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.084745222779003e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.6817902524769484e-25, dtype=xp.float64, device=device),
                xp.full(shape, -1.1132063890824609e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.795897061687956e-9, dtype=xp.float64, device=device),
                xp.full(shape, -7.44951765515685e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.9153626998197916e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.8136920986472643e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.3901137154059322e-9, dtype=xp.float64, device=device),
                xp.full(shape, -6.135920698166508e-10, dtype=xp.float64, device=device),
                xp.full(shape, 2.0304166773597606e-10, dtype=xp.float64, device=device),
                xp.full(shape, 3.650581144832584e-9, dtype=xp.float64, device=device),
                xp.full(shape, 8.114058153745852e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.9965251617265346e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.999999999997104, dtype=xp.float64, device=device),
                xp.full(shape, -9.826339493232492e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.916289271117541e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2458839809526398e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.439917827614286e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.136081942872994e-26, dtype=xp.float64, device=device),
                xp.full(shape, 4.642519873526439e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.458180729223178e-26, dtype=xp.float64, device=device),
                xp.full(shape, -1.0981248328563634e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.760201513874023e-26, dtype=xp.float64, device=device),
                xp.full(shape, 2.029520948685525e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.005281926351588e-25, dtype=xp.float64, device=device),
                xp.full(shape, -3.047419939283611e-9, dtype=xp.float64, device=device),
                xp.full(shape, -5.692965891013187e-26, dtype=xp.float64, device=device),
                xp.full(shape, 3.815819569420859e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.101960638265388e-25, dtype=xp.float64, device=device),
                xp.full(shape, -4.0571337221623465e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.7096123626722907e-9, dtype=xp.float64, device=device),
                xp.full(shape, -2.9419742668831344e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.034062809659076e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.2280018140217574e-9, dtype=xp.float64, device=device),
                xp.full(shape, 6.460366575690942e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1918886316037634e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1339203389309166e-10, dtype=xp.float64, device=device),
                xp.full(shape, 3.2220053017594424e-9, dtype=xp.float64, device=device),
                xp.full(shape, 8.232123170432238e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.7557475143102289e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.99999999999919, dtype=xp.float64, device=device),
                xp.full(shape, 4.1294737322387633e-17, dtype=xp.float64, device=device),
                xp.full(shape, 8.355308652070829e-12, dtype=xp.float64, device=device),
                xp.full(shape, -4.406543999681489e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.229875005110857e-11, dtype=xp.float64, device=device),
                xp.full(shape, -6.011567129257003e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.3997317853846782e-10, dtype=xp.float64, device=device),
                xp.full(shape, -3.763866713866672e-27, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.4020752482512714e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.1442715830611524e-26, dtype=xp.float64, device=device),
                xp.full(shape, 6.469282842093421e-10, dtype=xp.float64, device=device),
                xp.full(shape, 3.6707055834688105e-26, dtype=xp.float64, device=device),
                xp.full(shape, -1.0009694729832743e-9, dtype=xp.float64, device=device),
                xp.full(shape, 6.457321362004817e-26, dtype=xp.float64, device=device),
                xp.full(shape, 1.2938003009913775e-9, dtype=xp.float64, device=device),
                xp.full(shape, -8.168505286293334e-28, dtype=xp.float64, device=device),
                xp.full(shape, -1.4229725473977753e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.3492718351282079e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.1131648670418914e-9, dtype=xp.float64, device=device),
                xp.full(shape, 8.038276962430053e-10, dtype=xp.float64, device=device),
                xp.full(shape, -5.095559532467125e-10, dtype=xp.float64, device=device),
                xp.full(shape, 2.835149788401815e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4073142054539327e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.794437167118883e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.487139925998161e-10, dtype=xp.float64, device=device),
                xp.full(shape, 5.870244900843723e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.990446853148911e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999997803, dtype=xp.float64, device=device),
                xp.full(shape, 2.346911712718253e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.3201854169034982e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.669555100751534e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2035961850186897e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.874032817501779e-28, dtype=xp.float64, device=device),
                xp.full(shape, 4.0850972926261856e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3482892023864046e-28, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.0194522374409617e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5011931940262901e-27, dtype=xp.float64, device=device),
                xp.full(shape, 1.9928104739112077e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.245640166582456e-26, dtype=xp.float64, device=device),
                xp.full(shape, -3.174047514484875e-10, dtype=xp.float64, device=device),
                xp.full(shape, -6.178245064947623e-27, dtype=xp.float64, device=device),
                xp.full(shape, 4.22991316756468e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1318907050654834e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.805515602953351e-10, dtype=xp.float64, device=device),
                xp.full(shape, 4.717208478951883e-10, dtype=xp.float64, device=device),
                xp.full(shape, -4.03978822688431e-10, dtype=xp.float64, device=device),
                xp.full(shape, 3.0383495526400123e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0154808384113582e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.179493762245256e-10, dtype=xp.float64, device=device),
                xp.full(shape, -4.53023644037272e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.7477651288363966e-11, dtype=xp.float64, device=device),
                xp.full(shape, -1.9995237638378988e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.5141718894942436e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.0718517581165633e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999423, dtype=xp.float64, device=device),
                xp.full(shape, -5.171334842093867e-17, dtype=xp.float64, device=device),
                xp.full(shape, 6.244694333342759e-13, dtype=xp.float64, device=device),
                xp.full(shape, 4.408954172132678e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3174938645883407e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2791582233401553e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.1541300959305615e-11, dtype=xp.float64, device=device),
                xp.full(shape, -7.186826592793183e-28, dtype=xp.float64, device=device),
                xp.full(shape, -2.955074938495945e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5356592366518112e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.93329521552471e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9434430326101943e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, -9.718856960553711e-11, dtype=xp.float64, device=device),
                xp.full(shape, -1.04434892146743e-27, dtype=xp.float64, device=device),
                xp.full(shape, 1.3339147120962286e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7600195926620076e-27, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.5633442570528105e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5862424420319577e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.407454314089536e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.0999063706466391e-10, dtype=xp.float64, device=device),
                xp.full(shape, -7.607872806948788e-11, dtype=xp.float64, device=device),
                xp.full(shape, 4.665494312770172e-11, dtype=xp.float64, device=device),
                xp.full(shape, -2.157261407615398e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.2199421927545447e-11, dtype=xp.float64, device=device),
                xp.full(shape, -4.921726894446402e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.8696738560924807e-12, dtype=xp.float64, device=device),
                xp.full(shape, 2.6247908184118332e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999852, dtype=xp.float64, device=device),
                xp.full(shape, 2.7861467917110073e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.629025847446949e-13, dtype=xp.float64, device=device),
                xp.full(shape, 3.6947762587336005e-30, dtype=xp.float64, device=device),
                xp.full(shape, -8.857828045492785e-13, dtype=xp.float64, device=device),
                xp.full(shape, -3.739620197384028e-29, dtype=xp.float64, device=device),
                xp.full(shape, 3.1566618049095696e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.2859109138346983e-28, dtype=xp.float64, device=device),
                xp.full(shape, -8.286913347248204e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5107017144745846e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.707703798879182e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0214767367077843e-28, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.8742287795272965e-11, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2250736785434612e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.058723568483742e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.0571538449008263e-27, dtype=xp.float64, device=device),
                xp.full(shape, -4.901421200063233e-11, dtype=xp.float64, device=device),
                xp.full(shape, 5.1333543477402905e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.7111485304175834e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.8176197496951325e-11, dtype=xp.float64, device=device),
                xp.full(shape, -2.750063642738872e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.7586736428461324e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.086926258500746e-13, dtype=xp.float64, device=device),
                xp.full(shape, 5.101691341280964e-12, dtype=xp.float64, device=device),
                xp.full(shape, -1.2479228520238045e-9, dtype=xp.float64, device=device),
                xp.full(shape, 9.078090332975379e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.713241235818896e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999963, dtype=xp.float64, device=device),
                xp.full(shape, 1.85622823809438e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.118822368239712e-14, dtype=xp.float64, device=device),
                xp.full(shape, 8.76168588705423e-31, dtype=xp.float64, device=device),
                xp.full(shape, -2.29109494233334e-13, dtype=xp.float64, device=device),
                xp.full(shape, 2.7538879702620627e-30, dtype=xp.float64, device=device),
                xp.full(shape, 8.358849665544811e-13, dtype=xp.float64, device=device),
                xp.full(shape, 5.619586023132011e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2484352318183393e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.8570715160597738e-28, dtype=xp.float64, device=device),
                xp.full(shape, 4.752002900829905e-12, dtype=xp.float64, device=device),
                xp.full(shape, 2.6532861822093285e-28, dtype=xp.float64, device=device),
                xp.full(shape, -8.211422650547216e-12, dtype=xp.float64, device=device),
                xp.full(shape, -5.141632088406669e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.1918867449722791e-11, dtype=xp.float64, device=device),
                xp.full(shape, 8.844826490224837e-29, dtype=xp.float64, device=device),
                xp.full(shape, -1.481508402450954e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.5995532977348398e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5161534053847748e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2716073581425988e-11, dtype=xp.float64, device=device),
                xp.full(shape, -9.374961590723108e-12, dtype=xp.float64, device=device),
                xp.full(shape, 6.329414689292152e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1102053234870126e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.018346449240015e-12, dtype=xp.float64, device=device),
                xp.full(shape, 3.4965198966774965e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.0822830171533484e-13, dtype=xp.float64, device=device),
                xp.full(shape, -1.8849605120444098e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999991, dtype=xp.float64, device=device),
                xp.full(shape, 1.395252447367525e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.009360830617358e-14, dtype=xp.float64, device=device),
                xp.full(shape, -7.76712115876026e-31, dtype=xp.float64, device=device),
                xp.full(shape, -5.740739724136226e-14, dtype=xp.float64, device=device),
                xp.full(shape, -2.390787072282813e-30, dtype=xp.float64, device=device),
                xp.full(shape, 2.1430517843810727e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3565363058944055e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.902945521027841e-13, dtype=xp.float64, device=device),
                xp.full(shape, -3.792430221814909e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.2786285525026959e-12, dtype=xp.float64, device=device),
                xp.full(shape, 2.812036853452612e-29, dtype=xp.float64, device=device),
                xp.full(shape, -2.266654750490405e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2546478914963295e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.378878599473075e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.556977096732069e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.3186309826595696e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.801265913374001e-12, dtype=xp.float64, device=device),
                xp.full(shape, -4.693874739577593e-12, dtype=xp.float64, device=device),
                xp.full(shape, 4.068033540998928e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0695969229508697e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.178171551828261e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9001950159272878e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.578902024633271e-13, dtype=xp.float64, device=device),
                xp.full(shape, 2.258423765369555e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.7160377823868072e-13, dtype=xp.float64, device=device),
                xp.full(shape, -1.2173774212844132e-7, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999998, dtype=xp.float64, device=device),
                xp.full(shape, 1.8738728654048252e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.3974421125110683e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0976858906076976e-31, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.39351322789706e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0221994468751073e-31, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.319949021017399e-14, dtype=xp.float64, device=device),
                xp.full(shape, -2.951720758493802e-31, dtype=xp.float64, device=device),
                xp.full(shape, -1.499659743302513e-13, dtype=xp.float64, device=device),
                xp.full(shape, -6.464770655281349e-30, dtype=xp.float64, device=device),
                xp.full(shape, 3.327110432549603e-13, dtype=xp.float64, device=device),
                xp.full(shape, -7.131392605203523e-30, dtype=xp.float64, device=device),
                xp.full(shape, -6.046367199753878e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2734213572762082e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.249119232091348e-13, dtype=xp.float64, device=device),
                xp.full(shape, 9.760262374250483e-29, dtype=xp.float64, device=device),
                xp.full(shape, -1.21444745286981e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.3888175331704227e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3987120669047127e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2508033595711718e-12, dtype=xp.float64, device=device),
                xp.full(shape, -9.551112659396687e-13, dtype=xp.float64, device=device),
                xp.full(shape, 7.176627352598861e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0925401093866823e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.708020620365338e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.3389072918696555e-9, dtype=xp.float64, device=device),
                xp.full(shape, 6.785683314544166e-14, dtype=xp.float64, device=device),
                xp.full(shape, -7.21677711056978e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5844734362343966e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.519225130576564e-16, dtype=xp.float64, device=device),
                xp.full(shape, 3.4744751490836405e-32, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2770399212798267e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9600974178793977e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.2787642184046795e-14, dtype=xp.float64, device=device),
                xp.full(shape, -6.517639424349667e-31, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6870966093499917e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.2013133240336773e-30, dtype=xp.float64, device=device),
                xp.full(shape, 8.373225181675894e-14, dtype=xp.float64, device=device),
                xp.full(shape, 9.35810851480511e-31, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5588782401872947e-13, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.0179241154197424e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.4451630830129224e-13, dtype=xp.float64, device=device),
                xp.full(shape, 5.0653408683670785e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2954944683632686e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.872772363441094e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0124949155664023e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.698545281021447e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2712484364306393e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.2662772391666276e-13, dtype=xp.float64, device=device),
                xp.full(shape, 4.980136447962663e-12, dtype=xp.float64, device=device),
                xp.full(shape, 9.22605157823058e-14, dtype=xp.float64, device=device),
                xp.full(shape, -6.569620294004132e-10, dtype=xp.float64, device=device),
                xp.full(shape, 2.5355436145020103e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.5404049486391726e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5234778603368577e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 5.109225028973444e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 7.600838874027088e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 8.551889705537965e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, 1.759325738772092e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, -7.899853966841582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, -6.656660436056593e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, -3.046782079812471e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 5.2660368715706944e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 1.0410278456845571e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 5.165856758795457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 8.912812676025408e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 3.250710218863827e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 3.8292048369240935e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 5.554203254218079e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 3.982015231465646e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, 6.644981499252301e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(shape, -7.712630692681488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, -1.89878163130253e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 4.658027591836937e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.7113898212968784e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 2.667932131342186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 1.713594918243561e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 2.5382502794888315e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, -7.181536135519454e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8587312100388614e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 8.927282594831732e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 7.70094837980299e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, 9.593797919118849e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, -6.770511658794786e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, -9.614213209051323e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(shape, -9.667293313452913e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2031642489053655e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0237581349939873e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(shape, -5.600377186075216e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, -3.483994556892796e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, 1.4192920154284036e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(shape, -1.016455327754295e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5255981507445384, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1024941712342561e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 7.949834809697621e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(shape, 3.7812070533575275e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0136916471278304e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.593142151342267, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0094406542311964e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, 2.4707192569797888e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(shape, -6.712955084707084e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0125679913674773e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 5.8909926967131e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, 8.199010020581497e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(shape, -8.0237193703977e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, -1.851380418263111e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 3.164389299292957e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 2.960140695448873e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 6.429731796556572e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8227458427912087e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, -9.969531538920349e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 3.283107224245627e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, 9.761887490727594e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, -6.122763413004143e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(shape, 3.4034035352165297e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0619946056195963e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 1.0332385960676326e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 8.960767791036668e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
                xp.full(shape, 4.0388753109278167e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0001692397053021, dtype=xp.float64, device=device),
                xp.full(shape, 9.336185335478462e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003385080526823, dtype=xp.float64, device=device),
                xp.full(shape, -5.141333931318957e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0005078050469876, dtype=xp.float64, device=device),
                xp.full(shape, 6.962424022020573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0006771306930664, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1151232976856676e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0008464849957674, dtype=xp.float64, device=device),
                xp.full(shape, 8.422990024586487e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.001015867959941, dtype=xp.float64, device=device),
                xp.full(shape, -2.824522074776168e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0011852795904375, dtype=xp.float64, device=device),
                xp.full(shape, -7.180424565592132e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0013547198921082, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8973728416792993e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0015241888698057, dtype=xp.float64, device=device),
                xp.full(shape, 9.060441067269122e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0016936865283832, dtype=xp.float64, device=device),
                xp.full(shape, -7.17327634990032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0018632128726943, dtype=xp.float64, device=device),
                xp.full(shape, -1.330719624672266e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002032767907594, dtype=xp.float64, device=device),
                xp.full(shape, 2.5726925943221118e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002202351637938, dtype=xp.float64, device=device),
                xp.full(shape, -3.929937785484517e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0023719640685822, dtype=xp.float64, device=device),
                xp.full(shape, 8.461377247994717e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0025416052043845, dtype=xp.float64, device=device),
                xp.full(shape, -4.19488324163994e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0027112750502025, dtype=xp.float64, device=device),
                xp.full(shape, -3.636615928692264e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0028809736108952, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.6109440632439383e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0030507008913223, dtype=xp.float64, device=device),
                xp.full(shape, 1.753078477982332e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0032204568963443, dtype=xp.float64, device=device),
                xp.full(shape, 5.753923525628267e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0033902416308227, dtype=xp.float64, device=device),
                xp.full(shape, -8.684922005117956e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0035600550996193, dtype=xp.float64, device=device),
                xp.full(shape, 9.490035430981778e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0037298973075977, dtype=xp.float64, device=device),
                xp.full(shape, -8.710380605818422e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.003899768259621, dtype=xp.float64, device=device),
                xp.full(shape, 3.4958916958571545e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004069667960554, dtype=xp.float64, device=device),
                xp.full(shape, 9.753787549840241e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0042395964152628, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0576221196292857e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0044095536286128, dtype=xp.float64, device=device),
                xp.full(shape, 4.209188738127126e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0045795396054717, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6700166857554788e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0047495543507072, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6231463554124514e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.004919597869188, dtype=xp.float64, device=device),
                xp.full(shape, 2.3028539278028117e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0050896701657839, dtype=xp.float64, device=device),
                xp.full(shape, 1.6418046976773032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005259771245365, dtype=xp.float64, device=device),
                xp.full(shape, 3.7266984318284137e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0054299011128027, dtype=xp.float64, device=device),
                xp.full(shape, 9.499186535455032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0056000597729693, dtype=xp.float64, device=device),
                xp.full(shape, -8.680931314444582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005770247230737, dtype=xp.float64, device=device),
                xp.full(shape, 4.000547491030117e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00594046349098, dtype=xp.float64, device=device),
                xp.full(shape, 7.190499111509974e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006110708558573, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3908068671065783e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.006280982438391, dtype=xp.float64, device=device),
                xp.full(shape, -8.14020864257305e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00645128513531, dtype=xp.float64, device=device),
                xp.full(shape, -5.762151043749534e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066216166542072, dtype=xp.float64, device=device),
                xp.full(shape, 6.745278477310457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0067919769999607, dtype=xp.float64, device=device),
                xp.full(shape, 1.8998557240346296e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006962366177449, dtype=xp.float64, device=device),
                xp.full(shape, -9.637430032316407e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0071327841915512, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2528654462453979e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.007303231047148, dtype=xp.float64, device=device),
                xp.full(shape, 3.020578887843694e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0074737067491204, dtype=xp.float64, device=device),
                xp.full(shape, -4.869394258608565e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0076442113023503, dtype=xp.float64, device=device),
                xp.full(shape, 5.224029937687453e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0078147447117207, dtype=xp.float64, device=device),
                xp.full(shape, -9.361543551478456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.007985306982115, dtype=xp.float64, device=device),
                xp.full(shape, -8.65251323306195e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0081558981184175, dtype=xp.float64, device=device),
                xp.full(shape, -3.252058756084308e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0083265181255139, dtype=xp.float64, device=device),
                xp.full(shape, -9.917232268060914e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0084971670082898, dtype=xp.float64, device=device),
                xp.full(shape, -7.136047404162523e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0086678447716324, dtype=xp.float64, device=device),
                xp.full(shape, -1.726868371224322e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0088385514204294, dtype=xp.float64, device=device),
                xp.full(shape, -6.61995469367394e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0090092869595693, dtype=xp.float64, device=device),
                xp.full(shape, 3.5654569015130204e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0091800513939415, dtype=xp.float64, device=device),
                xp.full(shape, 3.717310013708818e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0093508447284363, dtype=xp.float64, device=device),
                xp.full(shape, 7.062572406825528e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0095216669679448, dtype=xp.float64, device=device),
                xp.full(shape, -1.432141230342882e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0096925181173586, dtype=xp.float64, device=device),
                xp.full(shape, 1.566818801313411e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0098633981815708, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1043695780393688e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0100343071654745, dtype=xp.float64, device=device),
                xp.full(shape, -5.767317427160398e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0102052450739643, dtype=xp.float64, device=device),
                xp.full(shape, 4.835484978440383e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0103762119119353, dtype=xp.float64, device=device),
                xp.full(shape, 7.015121289715442e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0105472076842836, dtype=xp.float64, device=device),
                xp.full(shape, 7.161802873619574e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.010718232395906, dtype=xp.float64, device=device),
                xp.full(shape, 1.050465913408405e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -2.465190328815662e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4852771731114363e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 3.1160005756229966e-29, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.251858539263798e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device),
                xp.full(shape, 2.3129646281924797e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.008333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 1.1564812876129254e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.001388888888888889, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3004917668737603e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0001984126984126984, dtype=xp.float64, device=device),
                xp.full(shape, 1.7880653187687483e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.48015873015873e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.755731922398589e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.755731922398594e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.5052108385446677e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.0876756987797107e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.6059043830556912e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.1470745657226231e-11, dtype=xp.float64, device=device),
                xp.full(shape, 7.64716844511659e-13, dtype=xp.float64, device=device),
                xp.full(shape, 4.779449159869906e-14, dtype=xp.float64, device=device),
                xp.full(shape, 2.8095145140663194e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.5683432239737448e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1600760589882384e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.114501953125, dtype=xp.float64, device=device),
                xp.full(shape, 0.16887364264604549, dtype=xp.float64, device=device),
                xp.full(shape, 0.216796875, dtype=xp.float64, device=device),
                xp.full(shape, 0.26171875, dtype=xp.float64, device=device),
                xp.full(shape, 0.3046875, dtype=xp.float64, device=device),
                xp.full(shape, 0.3466796875, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835477563, dtype=xp.float64, device=device),
                xp.full(shape, 7.647004952477486e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.2820947917738781, dtype=xp.float64, device=device),
                xp.full(shape, 0.42314218766074435, dtype=xp.float64, device=device),
                xp.full(shape, -1.0578554691012052, dtype=xp.float64, device=device),
                xp.full(shape, 3.7024941194957735, dtype=xp.float64, device=device),
                xp.full(shape, -16.6612169178168, dtype=xp.float64, device=device),
                xp.full(shape, 91.63533875620472, dtype=xp.float64, device=device),
                xp.full(shape, -595.4359370412257, dtype=xp.float64, device=device),
                xp.full(shape, 4446.443092570289, dtype=xp.float64, device=device),
                xp.full(shape, -36478.90573642061, dtype=xp.float64, device=device),
                xp.full(shape, 288283.1949764638, dtype=xp.float64, device=device),
                xp.full(shape, -1515381.251358662, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835477414, dtype=xp.float64, device=device),
                xp.full(shape, 3.858173186128904e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2820947917645012, dtype=xp.float64, device=device),
                xp.full(shape, 0.4231421849555239, dtype=xp.float64, device=device),
                xp.full(shape, -1.0578549971769506, dtype=xp.float64, device=device),
                xp.full(shape, 3.702438586482678, dtype=xp.float64, device=device),
                xp.full(shape, -16.656562976092594, dtype=xp.float64, device=device),
                xp.full(shape, 91.34974719060226, dtype=xp.float64, device=device),
                xp.full(shape, -582.4733581503226, dtype=xp.float64, device=device),
                xp.full(shape, 4014.6914180887647, dtype=xp.float64, device=device),
                xp.full(shape, -26297.342366520606, dtype=xp.float64, device=device),
                xp.full(shape, 133714.0146805139, dtype=xp.float64, device=device),
                xp.full(shape, -366873.4678479126, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835425426, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4812256700262752e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2820947900148262, dtype=xp.float64, device=device),
                xp.full(shape, 0.42314191474816987, dtype=xp.float64, device=device),
                xp.full(shape, -1.0578296675944567, dtype=xp.float64, device=device),
                xp.full(shape, 3.700833316494298, dtype=xp.float64, device=device),
                xp.full(shape, -16.58415774465104, dtype=xp.float64, device=device),
                xp.full(shape, 88.9717697495384, dtype=xp.float64, device=device),
                xp.full(shape, -525.467340132716, dtype=xp.float64, device=device),
                xp.full(shape, 3035.2162385530473, dtype=xp.float64, device=device),
                xp.full(shape, -14795.286672552795, dtype=xp.float64, device=device),
                xp.full(shape, 50606.20879338539, dtype=xp.float64, device=device),
                xp.full(shape, -87157.52348559917, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895833382452, dtype=xp.float64, device=device),
                xp.full(shape, 4.696952985334286e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.2820947456414857, dtype=xp.float64, device=device),
                xp.full(shape, 0.42313749729457806, dtype=xp.float64, device=device),
                xp.full(shape, -1.057563342659014, dtype=xp.float64, device=device),
                xp.full(shape, 3.6900186094921534, dtype=xp.float64, device=device),
                xp.full(shape, -16.273305052376703, dtype=xp.float64, device=device),
                xp.full(shape, 82.51321360342821, dtype=xp.float64, device=device),
                xp.full(shape, -428.4142075669796, dtype=xp.float64, device=device),
                xp.full(shape, 2001.127133704334, dtype=xp.float64, device=device),
                xp.full(shape, -7354.215544168671, dtype=xp.float64, device=device),
                xp.full(shape, 18066.525349867195, dtype=xp.float64, device=device),
                xp.full(shape, -21673.375264627368, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895806410706, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1261591242025352e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2820943311657056, dtype=xp.float64, device=device),
                xp.full(shape, 0.42310836013936554, dtype=xp.float64, device=device),
                xp.full(shape, -1.0563259237811309, dtype=xp.float64, device=device),
                xp.full(shape, 3.6547299331296594, dtype=xp.float64, device=device),
                xp.full(shape, -15.563506246167252, dtype=xp.float64, device=device),
                xp.full(shape, 72.2354272694362, dtype=xp.float64, device=device),
                xp.full(shape, -321.26267609231724, dtype=xp.float64, device=device),
                xp.full(shape, 1212.8392722805124, dtype=xp.float64, device=device),
                xp.full(shape, -3457.0200430098025, dtype=xp.float64, device=device),
                xp.full(shape, 6415.03090176916, dtype=xp.float64, device=device),
                xp.full(shape, -5718.367637061924, dtype=xp.float64, device=device),
                xp.full(shape, 0.564189562016096, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3646833342401087e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2820921865504735, dtype=xp.float64, device=device),
                xp.full(shape, 0.42299556202270244, dtype=xp.float64, device=device),
                xp.full(shape, -1.052748103511103, dtype=xp.float64, device=device),
                xp.full(shape, 3.5786738170542884, dtype=xp.float64, device=device),
                xp.full(shape, -14.42562102439255, dtype=xp.float64, device=device),
                xp.full(shape, 60.008230707633, dtype=xp.float64, device=device),
                xp.full(shape, -226.8912530224089, dtype=xp.float64, device=device),
                xp.full(shape, 700.137134089562, dtype=xp.float64, device=device),
                xp.full(shape, -1589.8241014069172, dtype=xp.float64, device=device),
                xp.full(shape, 2312.84706657153, dtype=xp.float64, device=device),
                xp.full(shape, -1600.1859955754123, dtype=xp.float64, device=device),
                xp.full(shape, 1.7210087498462123, dtype=xp.float64, device=device),
                xp.full(shape, 0.01493819759435233, dtype=xp.float64, device=device),
                xp.full(shape, 7.523482431670088e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.7309411500703078, dtype=xp.float64, device=device),
                xp.full(shape, 0.014368337483585238, dtype=xp.float64, device=device),
                xp.full(shape, 5.877232323774505e-35, dtype=xp.float64, device=device),
                xp.full(shape, 1.8198487128873029, dtype=xp.float64, device=device),
                xp.full(shape, 0.010063063920083127, dtype=xp.float64, device=device),
                xp.full(shape, 3.3832294968564035e-34, dtype=xp.float64, device=device),
                xp.full(shape, 2.0987392521837647, dtype=xp.float64, device=device),
                xp.full(shape, 0.00299680448555772, dtype=xp.float64, device=device),
                xp.full(shape, 1.0809639350164327e-36, dtype=xp.float64, device=device),
                xp.full(shape, 2.2243252960512105, dtype=xp.float64, device=device),
                xp.full(shape, 0.0016570629364367816, dtype=xp.float64, device=device),
                xp.full(shape, 9.48044438846709e-35, dtype=xp.float64, device=device),
                xp.full(shape, 2.4343658019975942, dtype=xp.float64, device=device),
                xp.full(shape, 0.000575909858936877, dtype=xp.float64, device=device),
                xp.full(shape, 8.809961886149042e-35, dtype=xp.float64, device=device),
                xp.full(shape, 2.9264363241126365, dtype=xp.float64, device=device),
                xp.full(shape, 3.4942251851025195e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6301164381411856e-36, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.9972309555481, dtype=xp.float64, device=device),
                xp.full(shape, 2.247931491829965e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.4801800784617034e-37, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.0734546620407888, dtype=xp.float64, device=device),
                xp.full(shape, 1.3831364682395208e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.7180987054323274e-37, dtype=xp.float64, device=device),
                xp.full(shape, 4.359365252943638, dtype=xp.float64, device=device),
                xp.full(shape, 7.045042494010229e-10, dtype=xp.float64, device=device),
                xp.full(shape, -3.939940884805368e-41, dtype=xp.float64, device=device),
                xp.full(shape, 5.579862787185666, dtype=xp.float64, device=device),
                xp.full(shape, 2.994921939469736e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7455546717558111e-46, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.488908391743213, dtype=xp.float64, device=device),
                xp.full(shape, 4.44495227198847e-20, dtype=xp.float64, device=device),
                xp.full(shape, 6.662895953862475e-51, dtype=xp.float64, device=device),
                xp.full(shape, 6.640330194444573, dtype=xp.float64, device=device),
                xp.full(shape, 5.9520792340377164e-21, dtype=xp.float64, device=device),
                xp.full(shape, 4.80008432397717e-52, dtype=xp.float64, device=device),
                xp.full(shape, 7.7413566645257585, dtype=xp.float64, device=device),
                xp.full(shape, 6.798226027108267e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.9950227285290395e-59, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.697207207029628, dtype=xp.float64, device=device),
                xp.full(shape, 9.090172112447829e-35, dtype=xp.float64, device=device),
                xp.full(shape, 1.4220455586907824e-66, dtype=xp.float64, device=device),
                xp.full(shape, 10.320641227005803, dtype=xp.float64, device=device),
                xp.full(shape, 2.9960597181104564e-48, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0385816786431353e-64, dtype=xp.float64, device=device
                ),
                xp.full(shape, 11.744255300736704, dtype=xp.float64, device=device),
                xp.full(shape, 6.009978864193481e-62, dtype=xp.float64, device=device),
                xp.full(shape, 5.512979099327836e-93, dtype=xp.float64, device=device),
                xp.full(shape, 13.193582885893838, dtype=xp.float64, device=device),
                xp.full(shape, 1.076241874870638e-77, dtype=xp.float64, device=device),
                xp.full(shape, -9.588073174409622e-94, dtype=xp.float64, device=device),
                xp.full(shape, 17.69666381869245, dtype=xp.float64, device=device),
                xp.full(shape, 3.118964941245991e-138, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9833362924800817e-154, dtype=xp.float64, device=device
                ),
                xp.full(shape, 17.82856312063343, dtype=xp.float64, device=device),
                xp.full(shape, 2.856269481809144e-140, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3307314785000643e-156, dtype=xp.float64, device=device
                ),
                xp.full(shape, 19.57013253617069, dtype=xp.float64, device=device),
                xp.full(
                    shape, 1.3451928153499513e-168, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -5.667943613231103e-200, dtype=xp.float64, device=device
                ),
                xp.full(shape, 20.554265199951335, dtype=xp.float64, device=device),
                xp.full(shape, 9.082922114388047e-186, dtype=xp.float64, device=device),
                xp.full(shape, 8.165126103939126e-202, dtype=xp.float64, device=device),
                xp.full(shape, 0.079345703125, dtype=xp.float64, device=device),
                xp.full(shape, 0.1171875, dtype=xp.float64, device=device),
                xp.full(shape, 0.15576171875, dtype=xp.float64, device=device),
                xp.full(shape, 0.19775390625, dtype=xp.float64, device=device),
                xp.full(shape, 0.24462890625, dtype=xp.float64, device=device),
                xp.full(shape, 0.2978515625, dtype=xp.float64, device=device),
                xp.full(shape, 0.3603515625, dtype=xp.float64, device=device),
                xp.full(shape, 0.43359375, dtype=xp.float64, device=device),
                xp.full(shape, 0.521484375, dtype=xp.float64, device=device),
                xp.full(shape, 0.59375, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835477563, dtype=xp.float64, device=device),
                xp.full(shape, 7.667729802857718e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.28209479177387814, dtype=xp.float64, device=device),
                xp.full(shape, -3.83384565925055e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.42314218766081724, dtype=xp.float64, device=device),
                xp.full(shape, -2.205016416214948e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.057855469152043, dtype=xp.float64, device=device),
                xp.full(shape, 8.831942536270353e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.702494142032088, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9692866104249124e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -16.661223639101003, dtype=xp.float64, device=device),
                xp.full(shape, 3.4687813486274074e-16, dtype=xp.float64, device=device),
                xp.full(shape, 91.63672999273122, dtype=xp.float64, device=device),
                xp.full(shape, -595.6387362732748, dtype=xp.float64, device=device),
                xp.full(shape, 4467.287949317636, dtype=xp.float64, device=device),
                xp.full(shape, -37971.36577242894, dtype=xp.float64, device=device),
                xp.full(shape, 360628.3497510521, dtype=xp.float64, device=device),
                xp.full(shape, -3773902.7684403737, dtype=xp.float64, device=device),
                xp.full(shape, 42233760.788784124, dtype=xp.float64, device=device),
                xp.full(shape, -454972518.7899503, dtype=xp.float64, device=device),
                xp.full(shape, 3361145680.4820256, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835477563, dtype=xp.float64, device=device),
                xp.full(shape, 7.6667756783267e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.28209479177387814, dtype=xp.float64, device=device),
                xp.full(shape, -2.177334705815657e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.42314218766081585, dtype=xp.float64, device=device),
                xp.full(shape, 2.28337782166817e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.057855469151368, dtype=xp.float64, device=device),
                xp.full(shape, -5.738044006774438e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.702494141796606, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9281047977297242e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -16.661223578607068, dtype=xp.float64, device=device),
                xp.full(shape, -5.978233793579504e-16, dtype=xp.float64, device=device),
                xp.full(shape, 91.63671815218297, dtype=xp.float64, device=device),
                xp.full(shape, -595.6369350587158, dtype=xp.float64, device=device),
                xp.full(shape, 4467.0729351943155, dtype=xp.float64, device=device),
                xp.full(shape, -37951.225289583876, dtype=xp.float64, device=device),
                xp.full(shape, 359165.8059472107, dtype=xp.float64, device=device),
                xp.full(shape, -3694121.6595779625, dtype=xp.float64, device=device),
                xp.full(shape, 39184292.679484114, dtype=xp.float64, device=device),
                xp.full(shape, -386143833.9212595, dtype=xp.float64, device=device),
                xp.full(shape, 2954682649.443291, dtype=xp.float64, device=device),
                xp.full(shape, -12374518667.253805, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835477563, dtype=xp.float64, device=device),
                xp.full(shape, 6.339372289586882e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.28209479177387686, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4294653068256625e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4231421876602583, dtype=xp.float64, device=device),
                xp.full(shape, 3.844728537246741e-18, dtype=xp.float64, device=device),
                xp.full(shape, -1.0578554689966146, dtype=xp.float64, device=device),
                xp.full(shape, 2.9436261486456877e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.7024941117530807, dtype=xp.float64, device=device),
                xp.full(shape, 1.2524718348813878e-16, dtype=xp.float64, device=device),
                xp.full(shape, -16.661219250124283, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7447115213535035e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 91.63623924809386, dtype=xp.float64, device=device),
                xp.full(shape, -595.5954335243641, dtype=xp.float64, device=device),
                xp.full(shape, 4464.22891031675, dtype=xp.float64, device=device),
                xp.full(shape, -37796.987567180346, dtype=xp.float64, device=device),
                xp.full(shape, 352602.52261007257, dtype=xp.float64, device=device),
                xp.full(shape, -3479446.5911089475, dtype=xp.float64, device=device),
                xp.full(shape, 33995673.81648493, dtype=xp.float64, device=device),
                xp.full(shape, -300275909.90185946, dtype=xp.float64, device=device),
                xp.full(shape, 2140066765.5815692, dtype=xp.float64, device=device),
                xp.full(shape, -10521394661.449703, dtype=xp.float64, device=device),
                xp.full(shape, 26047493437.228584, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.564189583547756, dtype=xp.float64, device=device),
                xp.full(shape, 4.666226993377061e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.28209479177370234, dtype=xp.float64, device=device),
                xp.full(shape, 1.4082510451563728e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.42314218761109934, dtype=xp.float64, device=device),
                xp.full(shape, 1.0148558101880838e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.0578554603105932, dtype=xp.float64, device=device),
                xp.full(shape, 5.78872327132918e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.7024930329215513, dtype=xp.float64, device=device),
                xp.full(shape, 1.5441277693621195e-16, dtype=xp.float64, device=device),
                xp.full(shape, -16.661119282667528, dtype=xp.float64, device=device),
                xp.full(shape, -6.259901930645307e-16, dtype=xp.float64, device=device),
                xp.full(shape, 91.62908410778834, dtype=xp.float64, device=device),
                xp.full(shape, -595.1916178612591, dtype=xp.float64, device=device),
                xp.full(shape, 4446.058614896989, dtype=xp.float64, device=device),
                xp.full(shape, -37142.86800398835, dtype=xp.float64, device=device),
                xp.full(shape, 333833.63837402867, dtype=xp.float64, device=device),
                xp.full(shape, -3055271.6095695137, dtype=xp.float64, device=device),
                xp.full(shape, 26614952.3330006, dtype=xp.float64, device=device),
                xp.full(shape, -205275594.90862727, dtype=xp.float64, device=device),
                xp.full(shape, 1299766985.4540102, dtype=xp.float64, device=device),
                xp.full(shape, -6182106199.785002, dtype=xp.float64, device=device),
                xp.full(shape, 19325340540.437634, dtype=xp.float64, device=device),
                xp.full(shape, -29485185813.721485, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835477316, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9453142008667952e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.28209479176387714, dtype=xp.float64, device=device),
                xp.full(shape, 9.987775756469876e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4231421857343796, dtype=xp.float64, device=device),
                xp.full(shape, -6.499173474679922e-19, dtype=xp.float64, device=device),
                xp.full(shape, -1.057855234503067, dtype=xp.float64, device=device),
                xp.full(shape, -8.077837544491385e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.7024738523517144, dtype=xp.float64, device=device),
                xp.full(shape, 1.6388473269105723e-16, dtype=xp.float64, device=device),
                xp.full(shape, -16.65989792252481, dtype=xp.float64, device=device),
                xp.full(shape, 3.797119187755615e-16, dtype=xp.float64, device=device),
                xp.full(shape, 91.56867933677019, dtype=xp.float64, device=device),
                xp.full(shape, -592.8205953307569, dtype=xp.float64, device=device),
                xp.full(shape, 4371.258985960886, dtype=xp.float64, device=device),
                xp.full(shape, -35235.42256091324, dtype=xp.float64, device=device),
                xp.full(shape, 294525.7022803388, dtype=xp.float64, device=device),
                xp.full(shape, -2404813.778906805, dtype=xp.float64, device=device),
                xp.full(shape, 18088606.80185507, dtype=xp.float64, device=device),
                xp.full(shape, -118801277.30027173, dtype=xp.float64, device=device),
                xp.full(shape, 647465335.6001956, dtype=xp.float64, device=device),
                xp.full(shape, -2770068115.1277504, dtype=xp.float64, device=device),
                xp.full(shape, 8643284893.52024, dtype=xp.float64, device=device),
                xp.full(shape, -17389559003.657627, dtype=xp.float64, device=device),
                xp.full(shape, 16867786875.78021, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.564189583546676, dtype=xp.float64, device=device),
                xp.full(shape, 3.5870613717558605e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2820947914648557, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0884820752603522e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4231421454551935, dtype=xp.float64, device=device),
                xp.full(shape, -1.440267909453363e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.0578518046837668, dtype=xp.float64, device=device),
                xp.full(shape, 8.266762884069868e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.7022668668590026, dtype=xp.float64, device=device),
                xp.full(shape, 1.9414562875687878e-17, dtype=xp.float64, device=device),
                xp.full(shape, -16.650492629026555, dtype=xp.float64, device=device),
                xp.full(shape, 4.583681218351e-16, dtype=xp.float64, device=device),
                xp.full(shape, 91.23507213820685, dtype=xp.float64, device=device),
                xp.full(shape, -583.373395117111, dtype=xp.float64, device=device),
                xp.full(shape, 4154.704358693613, dtype=xp.float64, device=device),
                xp.full(shape, -31187.214320133164, dtype=xp.float64, device=device),
                xp.full(shape, 232675.42231374935, dtype=xp.float64, device=device),
                xp.full(shape, -1634615.4265487725, dtype=xp.float64, device=device),
                xp.full(shape, 10334739.69180606, dtype=xp.float64, device=device),
                xp.full(shape, -56615324.154469594, dtype=xp.float64, device=device),
                xp.full(shape, 259588387.57249853, dtype=xp.float64, device=device),
                xp.full(shape, -960408773.9307239, dtype=xp.float64, device=device),
                xp.full(shape, 2739126983.0475926, dtype=xp.float64, device=device),
                xp.full(shape, -5631182782.028261, dtype=xp.float64, device=device),
                xp.full(shape, 7408894814.893261, dtype=xp.float64, device=device),
                xp.full(shape, -4677392478.890542, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895835175049, dtype=xp.float64, device=device),
                xp.full(shape, 3.6247203396235625e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.28209478553490464, dtype=xp.float64, device=device),
                xp.full(shape, 5.974023098419595e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.42314157051865275, dtype=xp.float64, device=device),
                xp.full(shape, 1.0995437374742217e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.057816449953662, dtype=xp.float64, device=device),
                xp.full(shape, -6.963870429228678e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.7007203420568295, dtype=xp.float64, device=device),
                xp.full(shape, 2.2119358115864857e-16, dtype=xp.float64, device=device),
                xp.full(shape, -16.599344561465774, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7447450704234888e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 89.90834920605516, dtype=xp.float64, device=device),
                xp.full(shape, -555.7481318020351, dtype=xp.float64, device=device),
                xp.full(shape, 3686.080287067207, dtype=xp.float64, device=device),
                xp.full(shape, -24653.83835183495, dtype=xp.float64, device=device),
                xp.full(shape, 157517.88541486234, dtype=xp.float64, device=device),
                xp.full(shape, -921422.8772077579, dtype=xp.float64, device=device),
                xp.full(shape, 4777466.5598296765, dtype=xp.float64, device=device),
                xp.full(shape, -21389797.698887892, dtype=xp.float64, device=device),
                xp.full(shape, 80759001.94762142, dtype=xp.float64, device=device),
                xp.full(shape, -250787278.74847233, dtype=xp.float64, device=device),
                xp.full(shape, 621427502.2662483, dtype=xp.float64, device=device),
                xp.full(shape, -1178640107.7619624, dtype=xp.float64, device=device),
                xp.full(shape, 1604248282.677287, dtype=xp.float64, device=device),
                xp.full(shape, -1393630037.6669393, dtype=xp.float64, device=device),
                xp.full(shape, 580010784.5001532, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895829542227, dtype=xp.float64, device=device),
                xp.full(shape, 4.544804060822149e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2820947025185363, dtype=xp.float64, device=device),
                xp.full(shape, 1.999028037948073e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4231357182433909, dtype=xp.float64, device=device),
                xp.full(shape, 1.775923084764696e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.0575539601357133, dtype=xp.float64, device=device),
                xp.full(shape, -1.874152037419873e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.692316328102489, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5927271461431483e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -16.39512605787702, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.4782691520945375e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 85.99941060334751, dtype=xp.float64, device=device),
                xp.full(shape, -495.3902748358405, dtype=xp.float64, device=device),
                xp.full(shape, 2922.4751915526404, dtype=xp.float64, device=device),
                xp.full(shape, -16661.04259572395, dtype=xp.float64, device=device),
                xp.full(shape, 87931.94361254282, dtype=xp.float64, device=device),
                xp.full(shape, -416779.97313099244, dtype=xp.float64, device=device),
                xp.full(shape, 1735393.1692656144, dtype=xp.float64, device=device),
                xp.full(shape, -6236412.241962352, dtype=xp.float64, device=device),
                xp.full(shape, 19029400.224179026, dtype=xp.float64, device=device),
                xp.full(shape, -48451029.547454104, dtype=xp.float64, device=device),
                xp.full(shape, 100800713.03356215, dtype=xp.float64, device=device),
                xp.full(shape, -166671411.5204398, dtype=xp.float64, device=device),
                xp.full(shape, 210451055.15194634, dtype=xp.float64, device=device),
                xp.full(shape, -190457440.67864043, dtype=xp.float64, device=device),
                xp.full(shape, 109950648.23735619, dtype=xp.float64, device=device),
                xp.full(shape, -30407703.280917987, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895749791672, dtype=xp.float64, device=device),
                xp.full(shape, -5.608328916416345e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.28209384643727353, dtype=xp.float64, device=device),
                xp.full(shape, 2.6674443920028875e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4230916429443067, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8198892930244498e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.056105921526934, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6640707159867717e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.6582481901634574, dtype=xp.float64, device=device),
                xp.full(shape, 6.156403328338436e-17, dtype=xp.float64, device=device),
                xp.full(shape, -15.784621918399699, dtype=xp.float64, device=device),
                xp.full(shape, -7.941348351924912e-16, dtype=xp.float64, device=device),
                xp.full(shape, 77.34787732896534, dtype=xp.float64, device=device),
                xp.full(shape, -396.0493340552098, dtype=xp.float64, device=device),
                xp.full(shape, 1983.1691238492751, dtype=xp.float64, device=device),
                xp.full(shape, -9270.085662372514, dtype=xp.float64, device=device),
                xp.full(shape, 39230.565177054676, dtype=xp.float64, device=device),
                xp.full(shape, -147287.7077053166, dtype=xp.float64, device=device),
                xp.full(shape, 483513.0539367402, dtype=xp.float64, device=device),
                xp.full(shape, -1371550.1873408502, dtype=xp.float64, device=device),
                xp.full(shape, 3324171.725369776, dtype=xp.float64, device=device),
                xp.full(shape, -6799451.759999791, dtype=xp.float64, device=device),
                xp.full(shape, 11564110.78426811, dtype=xp.float64, device=device),
                xp.full(shape, -16039409.005459972, dtype=xp.float64, device=device),
                xp.full(shape, 17664520.086326193, dtype=xp.float64, device=device),
                xp.full(shape, -14852373.65588207, dtype=xp.float64, device=device),
                xp.full(shape, 8952020.93050328, dtype=xp.float64, device=device),
                xp.full(shape, -3443451.2328741956, dtype=xp.float64, device=device),
                xp.full(shape, 634927.2969859696, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5641895264656439, dtype=xp.float64, device=device),
                xp.full(shape, 3.241874539337608e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2820898555934705, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5562919746079237e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4229341370143384, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1561605058307385e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.0521381058488168, dtype=xp.float64, device=device),
                xp.full(shape, -5.547165962362225e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.5866473774257357, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6653392429049838e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -14.8000940670869, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7423585181790176e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 66.6361733311029, dtype=xp.float64, device=device),
                xp.full(shape, -301.5318697480832, dtype=xp.float64, device=device),
                xp.full(shape, 1295.4679111027424, dtype=xp.float64, device=device),
                xp.full(shape, -5097.874077524315, dtype=xp.float64, device=device),
                xp.full(shape, 17973.21835200849, dtype=xp.float64, device=device),
                xp.full(shape, -55976.49294175712, dtype=xp.float64, device=device),
                xp.full(shape, 152470.89016996932, dtype=xp.float64, device=device),
                xp.full(shape, -360231.1922925247, dtype=xp.float64, device=device),
                xp.full(shape, 732298.9941818622, dtype=xp.float64, device=device),
                xp.full(shape, -1269429.9868300215, dtype=xp.float64, device=device),
                xp.full(shape, 1856097.9248175344, dtype=xp.float64, device=device),
                xp.full(shape, -2257190.3575719576, dtype=xp.float64, device=device),
                xp.full(shape, 2240425.8366998197, dtype=xp.float64, device=device),
                xp.full(shape, -1767777.390188145, dtype=xp.float64, device=device),
                xp.full(shape, 1066314.2280850052, dtype=xp.float64, device=device),
                xp.full(shape, -461743.02854043676, dtype=xp.float64, device=device),
                xp.full(shape, 127794.46327024109, dtype=xp.float64, device=device),
                xp.full(shape, -16979.98023939059, dtype=xp.float64, device=device),
                xp.full(shape, -9.839095376804142e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000000000002, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.855185839123727e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.000000000000001, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.2469014743453666e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0000000000000038, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.0662100291288697e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0000000000000024, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -6.7889758099948575e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0000000000000078, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -5.6082843647783605e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0000000000000064, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.4275929195618636e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.000000000000005, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.3543809959032205e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0000000000152827, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2480597312614749e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0000000000140827, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.207877064611988e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.000000000474808, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, -4.978902847907562e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000561809024, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, -3.4925048122861422e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000039408696713, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.201913520939e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000474135167619, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0003152647487636044, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003557381628385, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020784191828696354, dtype=xp.float64, device=device),
                xp.full(shape, 1.0023452415294292, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, -0.11442522279049103, dtype=xp.float64, device=device),
                xp.full(shape, 1.1285537373980785, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251563e-16, dtype=xp.float64, device=device),
                xp.full(shape, -1.975168349637948, dtype=xp.float64, device=device),
                xp.full(shape, 1.9947828311053846, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251563e-16, dtype=xp.float64, device=device),
                xp.full(shape, 4.919547688402071e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999999, dtype=xp.float64, device=device),
                xp.full(shape, 5.5511151231257815e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.4275929195618636e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999994, dtype=xp.float64, device=device),
                xp.full(shape, 5.5511151231257815e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0331050145644348e-15, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999988, dtype=xp.float64, device=device),
                xp.full(shape, 5.5511151231257815e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6234507371726833e-15, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999981, dtype=xp.float64, device=device),
                xp.full(shape, 5.5511151231257815e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.2137964597809318e-15, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999974, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.8041421823891803e-15, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999968, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.3944879049974288e-15, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999999961, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 6.2402986563073746e-12, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999929586, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.5511151231257815e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.771904979516102e-12, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999923587, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.925250229213085e-11, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999999782759, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.5511151231257815e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.738379983861333e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999923965525, dtype=xp.float64, device=device),
                xp.full(shape, -5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0563735748533497e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999880801006, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.778147317001403e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999686519644, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 7.46126706323139e-8, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999158086169, dtype=xp.float64, device=device),
                xp.full(shape, -5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.003019464906865681, dtype=xp.float64, device=device),
                xp.full(shape, 0.9965929090576605, dtype=xp.float64, device=device),
                xp.full(shape, -5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.11442522279049103, dtype=xp.float64, device=device),
                xp.full(shape, 0.8714462626019214, dtype=xp.float64, device=device),
                xp.full(shape, 2.3616646519579948e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.29898478160472164, dtype=xp.float64, device=device),
                xp.full(shape, 0.6724205141579572, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8304470082213338, dtype=xp.float64, device=device),
                xp.full(shape, 0.24022306623565587, dtype=xp.float64, device=device),
                xp.full(shape, 9.863311572998458e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.8677245158042577, dtype=xp.float64, device=device),
                xp.full(shape, 0.2197670528304438, dtype=xp.float64, device=device),
                xp.full(shape, -6.369083707149132e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.9667319185877572, dtype=xp.float64, device=device),
                xp.full(shape, 0.1715734707941544, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3877787807814452e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9948548540264539, dtype=xp.float64, device=device),
                xp.full(shape, 0.1594460034615386, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5034997691081706e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1397476179341788, dtype=xp.float64, device=device),
                xp.full(shape, 0.10699533809350785, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0632338784928077e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2265812299318992, dtype=xp.float64, device=device),
                xp.full(shape, 0.08280320553126813, dtype=xp.float64, device=device),
                xp.full(shape, 2.2593687729512042e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.3461263912952595, dtype=xp.float64, device=device),
                xp.full(shape, 0.05694793738101517, dtype=xp.float64, device=device),
                xp.full(shape, 8.27441384567298e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.4589825465013624, dtype=xp.float64, device=device),
                xp.full(shape, 0.039082908794555137, dtype=xp.float64, device=device),
                xp.full(shape, 5.6279289287778806e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.4659619104000299, dtype=xp.float64, device=device),
                xp.full(shape, 0.038155231821242606, dtype=xp.float64, device=device),
                xp.full(shape, 4.760852732476088e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.602453194363033, dtype=xp.float64, device=device),
                xp.full(shape, 0.023438464987446006, dtype=xp.float64, device=device),
                xp.full(shape, -5.108623330639295e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.6417299330484112, dtype=xp.float64, device=device),
                xp.full(shape, 0.020246037984261434, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4165073500220545e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.683726202879563, dtype=xp.float64, device=device),
                xp.full(shape, 0.017258756161161053, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7347234759767998e-18, dtype=xp.float64, device=device
                ),
            ],
            axis=0,
        )
    )
)


def fast_two_sum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = utils._copy_array(xp, a)
    b = utils._copy_array(xp, b)
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi[0] = (a) + (b)
    e = (hi[0]) - (a)
    lo[0] = (b) - (e)


def two_sum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = utils._copy_array(xp, a)
    b = utils._copy_array(xp, b)
    hi[0] = (a) + (b)
    aa: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    aa = (hi[0]) - (b)
    bb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    bb = (hi[0]) - (aa)
    da: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    da = (a) - (aa)
    db: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    db = (b) - (bb)
    lo[0] = (da) + (db)


def a_mul[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = utils._copy_array(xp, a)
    b = utils._copy_array(xp, b)
    hi[0] = (a) * (b)
    lo[0] = utils.mul_add_float64(xp, a, b, -(hi[0]))


def cr_erf_fast[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    z = utils._copy_array(xp, z)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: utils._cast_bool(
                xp, (z) < (xp.full(shape, 0.0625, dtype=xp.float64, device=device))
            ),
            cond,
            ...,
            shape=shape,
            z=z,
        )
        if xp.any(cond):
            z2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            hi_z2h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_z2h = [z2h]
            lo_z2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_z2l = [z2l]
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, hi_z2h, lo_z2l, z: a_mul(
                    xp, shape, device, hi_z2h, lo_z2l, z, z
                ),
                ...,
                shape=shape,
                hi_z2h=hi_z2h,
                lo_z2l=lo_z2l,
                z=z,
            )
            z2h = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, hi_z2h: hi_z2h[0],
                z2h,
                ...,
                shape=shape,
                hi_z2h=hi_z2h,
            )
            z2l = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, lo_z2l: lo_z2l[0],
                z2l,
                ...,
                shape=shape,
                lo_z2l=lo_z2l,
            )
            z4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, z2h: (z2h) * (z2h),
                z4,
                ...,
                shape=shape,
                z2h=z2h,
            )
            c9: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c9 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, z2h: utils.mul_add_float64(
                    xp,
                    xp.full(
                        shape, -0.0008537735898387047, dtype=xp.float64, device=device
                    ),
                    z2h,
                    xp.full(
                        shape, 0.005223974478269176, dtype=xp.float64, device=device
                    ),
                ),
                c9,
                ...,
                shape=shape,
                z2h=z2h,
            )
            c5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            c5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, z2h: utils.mul_add_float64(
                    xp,
                    xp.full(
                        shape, -0.02686617064150544, dtype=xp.float64, device=device
                    ),
                    z2h,
                    xp.full(
                        shape, 0.11283791670954989, dtype=xp.float64, device=device
                    ),
                ),
                c5,
                ...,
                shape=shape,
                z2h=z2h,
            )
            c5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, c9, z4, c5: utils.mul_add_float64(xp, c9, z4, c5),
                c5,
                ...,
                shape=shape,
                c9=c9,
                z4=z4,
                c5=c5,
            )
            hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th = [th]
            lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, hi_th, lo_tl, z2h, c5: a_mul(
                    xp, shape, device, hi_th, lo_tl, z2h, c5
                ),
                ...,
                shape=shape,
                hi_th=hi_th,
                lo_tl=lo_tl,
                z2h=z2h,
                c5=c5,
            )
            th = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, hi_th: hi_th[0],
                th,
                ...,
                shape=shape,
                hi_th=hi_th,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, lo_tl: lo_tl[0],
                tl,
                ...,
                shape=shape,
                lo_tl=lo_tl,
            )
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, h, l, th: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    l,
                    xp.full(
                        shape, -0.37612638903183754, dtype=xp.float64, device=device
                    ),
                    th,
                ),
                ...,
                shape=shape,
                h=h,
                l=l,
                th=th,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, l, tl: (
                    (l[0])
                    + (
                        (tl)
                        + (
                            xp.full(
                                shape,
                                1.3488819958138915e-17,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                l[0],
                ...,
                shape=shape,
                l=l,
                tl=tl,
            )
            h_copy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            h_copy = utils._apply_where_with_out(
                xp, cond, lambda shape, h: h[0], h_copy, ..., shape=shape, h=h
            )
            hi_th_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0 = [th]
            lo_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, hi_th_0, lo_tl_0, z2h, h: a_mul(
                    xp, shape, device, hi_th_0, lo_tl_0, z2h, h[0]
                ),
                ...,
                shape=shape,
                hi_th_0=hi_th_0,
                lo_tl_0=lo_tl_0,
                z2h=z2h,
                h=h,
            )
            th = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, hi_th_0: hi_th_0[0],
                th,
                ...,
                shape=shape,
                hi_th_0=hi_th_0,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, lo_tl_0: lo_tl_0[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0=lo_tl_0,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, tl, z2h, l: (
                    (tl)
                    + (
                        utils.mul_add_float64(
                            xp,
                            z2h,
                            l[0],
                            xp.full(
                                shape,
                                1.5335458324517626e-17,
                                dtype=xp.float64,
                                device=device,
                            ),
                        )
                    )
                ),
                tl,
                ...,
                shape=shape,
                tl=tl,
                z2h=z2h,
                l=l,
            )
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, h, l, th: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    l,
                    xp.full(shape, 1.1283791670955126, dtype=xp.float64, device=device),
                    th,
                ),
                ...,
                shape=shape,
                h=h,
                l=l,
                th=th,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, l, z2l, h_copy, tl: (
                    (l[0]) + (utils.mul_add_float64(xp, z2l, h_copy, tl))
                ),
                l[0],
                ...,
                shape=shape,
                l=l,
                z2l=z2l,
                h_copy=h_copy,
                tl=tl,
            )
            lo_tl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, h, lo_tl_0_1, z: a_mul(
                    xp, shape, device, h, lo_tl_0_1, h[0], z
                ),
                ...,
                shape=shape,
                h=h,
                lo_tl_0_1=lo_tl_0_1,
                z=z,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, lo_tl_0_1: lo_tl_0_1[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0_1=lo_tl_0_1,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                l[0],
                ...,
                shape=shape,
                l=l,
                z=z,
                tl=tl,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, 2.4881592825595072e-21, dtype=xp.float64, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: xp.floor(
                (xp.full(shape, 16.0, dtype=xp.float64, device=device)) * (z)
            ),
            v,
            ...,
            shape=shape,
            z=z,
        )
        i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: xp.astype(
                (xp.full(shape, 16.0, dtype=xp.float64, device=device)) * (z), xp.uint32
            ),
            i,
            ...,
            shape=shape,
            z=z,
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, v: (
                ((z) - (xp.full(shape, 0.03125, dtype=xp.float64, device=device)))
                - ((xp.full(shape, 0.0625, dtype=xp.float64, device=device)) * (v))
            ),
            z,
            ...,
            shape=shape,
            z=z,
            v=v,
        )
        c: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        c = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (
                (
                    xp.astype(
                        (i) - (xp.full(shape, 1, dtype=xp.uint32, device=device)),
                        xp.uint64,
                    )
                )
                * (xp.full(shape, 13, dtype=xp.uint64, device=device))
            ),
            c,
            ...,
            shape=shape,
            i=i,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4_0,
            ...,
            shape=shape,
            z2=z2,
        )
        c9_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c9_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c, z: utils.mul_add_float64(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 12, dtype=xp.uint64, device=device)),
                ),
                z,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 11, dtype=xp.uint64, device=device)),
                ),
            ),
            c9_0,
            ...,
            shape=shape,
            c=c,
            z=z,
        )
        c7: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c7 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c, z: utils.mul_add_float64(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 10, dtype=xp.uint64, device=device)),
                ),
                z,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 9, dtype=xp.uint64, device=device)),
                ),
            ),
            c7,
            ...,
            shape=shape,
            c=c,
            z=z,
        )
        c5_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c5_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c, z: utils.mul_add_float64(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 8, dtype=xp.uint64, device=device)),
                ),
                z,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 7, dtype=xp.uint64, device=device)),
                ),
            ),
            c5_0,
            ...,
            shape=shape,
            c=c,
            z=z,
        )
        c3h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c3l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        hi_c3h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_c3h = [c3h]
        lo_c3l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_c3l = [c3l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c3h, lo_c3l, c, z: fast_two_sum(
                xp,
                shape,
                device,
                hi_c3h,
                lo_c3l,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                ),
                (z)
                * (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
                    )
                ),
            ),
            ...,
            shape=shape,
            hi_c3h=hi_c3h,
            lo_c3l=lo_c3l,
            c=c,
            z=z,
        )
        c3h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c3h: hi_c3h[0],
            c3h,
            ...,
            shape=shape,
            hi_c3h=hi_c3h,
        )
        c3l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_c3l: lo_c3l[0],
            c3l,
            ...,
            shape=shape,
            lo_c3l=lo_c3l,
        )
        c7 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c9_0, z2, c7: utils.mul_add_float64(xp, c9_0, z2, c7),
            c7,
            ...,
            shape=shape,
            c9_0=c9_0,
            z2=z2,
            c7=c7,
        )
        hi_c3h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_c3h_0 = [c3h]
        lo_tl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_tl_0_1_2 = [tl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c3h_0, lo_tl_0_1_2, c3h, c5_0, z2: fast_two_sum(
                xp, shape, device, hi_c3h_0, lo_tl_0_1_2, c3h, (c5_0) * (z2)
            ),
            ...,
            shape=shape,
            hi_c3h_0=hi_c3h_0,
            lo_tl_0_1_2=lo_tl_0_1_2,
            c3h=c3h,
            c5_0=c5_0,
            z2=z2,
        )
        c3h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c3h_0: hi_c3h_0[0],
            c3h,
            ...,
            shape=shape,
            hi_c3h_0=hi_c3h_0,
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_tl_0_1_2: lo_tl_0_1_2[0],
            tl,
            ...,
            shape=shape,
            lo_tl_0_1_2=lo_tl_0_1_2,
        )
        c3l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c3l, tl: (c3l) + (tl),
            c3l,
            ...,
            shape=shape,
            c3l=c3l,
            tl=tl,
        )
        hi_c3h_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_c3h_0_1 = [c3h]
        lo_tl_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_tl_0_1_2_3 = [tl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c3h_0_1, lo_tl_0_1_2_3, c3h, c7, z4_0: fast_two_sum(
                xp, shape, device, hi_c3h_0_1, lo_tl_0_1_2_3, c3h, (c7) * (z4_0)
            ),
            ...,
            shape=shape,
            hi_c3h_0_1=hi_c3h_0_1,
            lo_tl_0_1_2_3=lo_tl_0_1_2_3,
            c3h=c3h,
            c7=c7,
            z4_0=z4_0,
        )
        c3h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c3h_0_1: hi_c3h_0_1[0],
            c3h,
            ...,
            shape=shape,
            hi_c3h_0_1=hi_c3h_0_1,
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_tl_0_1_2_3: lo_tl_0_1_2_3[0],
            tl,
            ...,
            shape=shape,
            lo_tl_0_1_2_3=lo_tl_0_1_2_3,
        )
        c3l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c3l, tl: (c3l) + (tl),
            c3l,
            ...,
            shape=shape,
            c3l=c3l,
            tl=tl,
        )
        c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        hi_th_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_th_0_1 = [th]
        lo_tl_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_tl_0_1_2_3_4 = [tl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_th_0_1, lo_tl_0_1_2_3_4, z, c3h: a_mul(
                xp, shape, device, hi_th_0_1, lo_tl_0_1_2_3_4, z, c3h
            ),
            ...,
            shape=shape,
            hi_th_0_1=hi_th_0_1,
            lo_tl_0_1_2_3_4=lo_tl_0_1_2_3_4,
            z=z,
            c3h=c3h,
        )
        th = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_th_0_1: hi_th_0_1[0],
            th,
            ...,
            shape=shape,
            hi_th_0_1=hi_th_0_1,
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_tl_0_1_2_3_4: lo_tl_0_1_2_3_4[0],
            tl,
            ...,
            shape=shape,
            lo_tl_0_1_2_3_4=lo_tl_0_1_2_3_4,
        )
        hi_c2h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_c2h = [c2h]
        lo_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_c2l = [c2l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c2h, lo_c2l, c, th: fast_two_sum(
                xp,
                shape,
                device,
                hi_c2h,
                lo_c2l,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                ),
                th,
            ),
            ...,
            shape=shape,
            hi_c2h=hi_c2h,
            lo_c2l=lo_c2l,
            c=c,
            th=th,
        )
        c2h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_c2h: hi_c2h[0],
            c2h,
            ...,
            shape=shape,
            hi_c2h=hi_c2h,
        )
        c2l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_c2l: lo_c2l[0],
            c2l,
            ...,
            shape=shape,
            lo_c2l=lo_c2l,
        )
        c2l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c2l, z, c3l, tl: (
                (c2l) + (utils.mul_add_float64(xp, z, c3l, tl))
            ),
            c2l,
            ...,
            shape=shape,
            c2l=c2l,
            z=z,
            c3l=c3l,
            tl=tl,
        )
        hi_th_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_th_0_1_2 = [th]
        lo_tl_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_tl_0_1_2_3_4_5 = [tl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_th_0_1_2, lo_tl_0_1_2_3_4_5, z, c2h: a_mul(
                xp, shape, device, hi_th_0_1_2, lo_tl_0_1_2_3_4_5, z, c2h
            ),
            ...,
            shape=shape,
            hi_th_0_1_2=hi_th_0_1_2,
            lo_tl_0_1_2_3_4_5=lo_tl_0_1_2_3_4_5,
            z=z,
            c2h=c2h,
        )
        th = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_th_0_1_2: hi_th_0_1_2[0],
            th,
            ...,
            shape=shape,
            hi_th_0_1_2=hi_th_0_1_2,
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_tl_0_1_2_3_4_5: lo_tl_0_1_2_3_4_5[0],
            tl,
            ...,
            shape=shape,
            lo_tl_0_1_2_3_4_5=lo_tl_0_1_2_3_4_5,
        )
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, c, th: fast_two_sum(
                xp,
                shape,
                device,
                h,
                l,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                ),
                th,
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            c=c,
            th=th,
        )
        l[0] = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, tl, z, c2l, c: (
                (l[0])
                + (
                    (tl)
                    + (
                        utils.mul_add_float64(
                            xp,
                            z,
                            c2l,
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                            ),
                        )
                    )
                )
            ),
            l[0],
            ...,
            shape=shape,
            l=l,
            tl=tl,
            z=z,
            c2l=c2l,
            c=c,
        )
        hi_th_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_th_0_1_2_3 = [th]
        lo_tl_0_1_2_3_4_5_6: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_tl_0_1_2_3_4_5_6 = [tl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_th_0_1_2_3, lo_tl_0_1_2_3_4_5_6, z, h: a_mul(
                xp, shape, device, hi_th_0_1_2_3, lo_tl_0_1_2_3_4_5_6, z, h[0]
            ),
            ...,
            shape=shape,
            hi_th_0_1_2_3=hi_th_0_1_2_3,
            lo_tl_0_1_2_3_4_5_6=lo_tl_0_1_2_3_4_5_6,
            z=z,
            h=h,
        )
        th = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_th_0_1_2_3: hi_th_0_1_2_3[0],
            th,
            ...,
            shape=shape,
            hi_th_0_1_2_3=hi_th_0_1_2_3,
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_tl_0_1_2_3_4_5_6: lo_tl_0_1_2_3_4_5_6[0],
            tl,
            ...,
            shape=shape,
            lo_tl_0_1_2_3_4_5_6=lo_tl_0_1_2_3_4_5_6,
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, l, tl: utils.mul_add_float64(xp, z, l[0], tl),
            tl,
            ...,
            shape=shape,
            z=z,
            l=l,
            tl=tl,
        )
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, c, th: fast_two_sum(
                xp,
                shape,
                device,
                h,
                l,
                utils._index_array(xp, utils.Constant.eval(xp, device, clut), c),
                th,
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            c=c,
            th=th,
        )
        l[0] = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, tl, c: (
                (l[0])
                + (
                    (tl)
                    + (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (c) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                )
            ),
            l[0],
            ...,
            shape=shape,
            l=l,
            tl=tl,
            c=c,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(
                shape, 1.8065624578158124e-21, dtype=xp.float64, device=device
            ),
            out,
            ...,
            shape=shape,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_erf_fast\n", end="")
    raise RuntimeError()


def cr_erf_accurate_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    z = utils._copy_array(xp, z)
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h[0] = xp.full(shape, 5.223262589242022e-8, dtype=xp.float64, device=device)
    j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    j = xp.full(shape, 19, dtype=xp.int32, device=device)
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, j: utils._cast_bool(
                    xp, (j) <= (xp.full(shape, 11, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                j=j,
            )
            if xp.any(cond):
                r_break = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            h[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, h, z2, j: utils.mul_add_float64(
                    xp,
                    h[0],
                    z2,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 1222, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (
                                    (j)
                                    // (
                                        xp.full(shape, 2, dtype=xp.int32, device=device)
                                    )
                                )
                                + (xp.full(shape, 4, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        ),
                    ),
                ),
                h[0],
                ...,
                shape=shape,
                h=h,
                z2=z2,
                j=j,
            )
            j = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, j: (
                    (j) - (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                j,
                ...,
                shape=shape,
                j=j,
            )

        if xp.all(r_break):
            break

    l[0] = xp.full(shape, 0.0, dtype=xp.float64, device=device)
    j_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    j_0 = xp.full(shape, 11, dtype=xp.int32, device=device)
    break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    break_0 = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak_0):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, j_0: utils._cast_bool(
                    xp, (j_0) <= (xp.full(shape, 7, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                j_0=j_0,
            )
            if xp.any(cond_0):
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                    shape=shape,
                )
                if xp.all(break_0):
                    break

                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond_nobreak_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, break_0: ~(break_0),
                cond_nobreak_0,
                ...,
                shape=shape,
                break_0=break_0,
            )
            hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th = [th]
            lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, hi_th, lo_tl, h, z: a_mul(
                    xp, shape, device, hi_th, lo_tl, h[0], z
                ),
                ...,
                shape=shape,
                hi_th=hi_th,
                lo_tl=lo_tl,
                h=h,
                z=z,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, hi_th: hi_th[0],
                th,
                ...,
                shape=shape,
                hi_th=hi_th,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, lo_tl: lo_tl[0],
                tl,
                ...,
                shape=shape,
                lo_tl=lo_tl,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                tl,
                ...,
                shape=shape,
                l=l,
                z=z,
                tl=tl,
            )
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, h, l, th, z: a_mul(xp, shape, device, h, l, th, z),
                ...,
                shape=shape,
                h=h,
                l=l,
                th=th,
                z=z,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, tl, z, l: utils.mul_add_float64(xp, tl, z, l[0]),
                l[0],
                ...,
                shape=shape,
                tl=tl,
                z=z,
                l=l,
            )
            lo_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, h, lo_tl_0, j_0: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_tl_0,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 1222, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (
                                    (j_0)
                                    // (
                                        xp.full(shape, 2, dtype=xp.int32, device=device)
                                    )
                                )
                                + (xp.full(shape, 4, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        ),
                    ),
                    h[0],
                ),
                ...,
                shape=shape,
                h=h,
                lo_tl_0=lo_tl_0,
                j_0=j_0,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, lo_tl_0: lo_tl_0[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0=lo_tl_0,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, l, tl: (l[0]) + (tl),
                l[0],
                ...,
                shape=shape,
                l=l,
                tl=tl,
            )
            j_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, j_0: (
                    (j_0) - (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                j_0,
                ...,
                shape=shape,
                j_0=j_0,
            )

        if xp.all(break_0):
            break

    j_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    j_0_1 = xp.full(shape, 7, dtype=xp.int32, device=device)
    break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    break_0_1 = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak_0_1 = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak_0_1):
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, j_0_1: utils._cast_bool(
                    xp, (j_0_1) < (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                cond_0_1,
                ...,
                shape=shape,
                j_0_1=j_0_1,
            )
            if xp.any(cond_0_1):
                break_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    break_0_1,
                    ...,
                    shape=shape,
                )
                if xp.all(break_0_1):
                    break

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_nobreak_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, break_0_1: ~(break_0_1),
                cond_nobreak_0_1,
                ...,
                shape=shape,
                break_0_1=break_0_1,
            )
            hi_th_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0 = [th]
            lo_tl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, hi_th_0, lo_tl_0_1, h, z: a_mul(
                    xp, shape, device, hi_th_0, lo_tl_0_1, h[0], z
                ),
                ...,
                shape=shape,
                hi_th_0=hi_th_0,
                lo_tl_0_1=lo_tl_0_1,
                h=h,
                z=z,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, hi_th_0: hi_th_0[0],
                th,
                ...,
                shape=shape,
                hi_th_0=hi_th_0,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, lo_tl_0_1: lo_tl_0_1[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0_1=lo_tl_0_1,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                tl,
                ...,
                shape=shape,
                l=l,
                z=z,
                tl=tl,
            )
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, h, l, th, z: a_mul(xp, shape, device, h, l, th, z),
                ...,
                shape=shape,
                h=h,
                l=l,
                th=th,
                z=z,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, tl, z, l: utils.mul_add_float64(xp, tl, z, l[0]),
                l[0],
                ...,
                shape=shape,
                tl=tl,
                z=z,
                l=l,
            )
            lo_tl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1_2 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, h, lo_tl_0_1_2, j_0_1: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_tl_0_1_2,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 1222, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (j_0_1)
                                - (xp.full(shape, 1, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        ),
                    ),
                    h[0],
                ),
                ...,
                shape=shape,
                h=h,
                lo_tl_0_1_2=lo_tl_0_1_2,
                j_0_1=j_0_1,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, lo_tl_0_1_2: lo_tl_0_1_2[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0_1_2=lo_tl_0_1_2,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, l, j_0_1, tl: (
                    (l[0])
                    + (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 1222, dtype=xp.uint64, device=device))
                                + (xp.astype(j_0_1, xp.uint64)),
                            )
                        )
                        + (tl)
                    )
                ),
                l[0],
                ...,
                shape=shape,
                l=l,
                j_0_1=j_0_1,
                tl=tl,
            )
            j_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, j_0_1: (
                    (j_0_1) - (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                j_0_1,
                ...,
                shape=shape,
                j_0_1=j_0_1,
            )

        if xp.all(break_0_1):
            break

    lo_tl_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_tl_0_1_2_3 = [tl]
    a_mul(xp, shape, device, h, lo_tl_0_1_2_3, h[0], z)
    tl = lo_tl_0_1_2_3[0]
    l[0] = utils.mul_add_float64(xp, l[0], z, tl)


def cr_erf_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    z: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    z = utils._copy_array(xp, z)
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: utils._cast_bool(
                xp, (z) < (xp.full(shape, 0.125, dtype=xp.float64, device=device))
            ),
            cond,
            ...,
            shape=shape,
            z=z,
        )
        if xp.any(cond):
            utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, h, l, z: cr_erf_accurate_tiny(xp, shape, device, h, l, z),
                ...,
                shape=shape,
                h=h,
                l=l,
                z=z,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: xp.floor(
                (xp.full(shape, 8.0, dtype=xp.float64, device=device)) * (z)
            ),
            v,
            ...,
            shape=shape,
            z=z,
        )
        i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: xp.astype(
                (xp.full(shape, 8.0, dtype=xp.float64, device=device)) * (z), xp.uint32
            ),
            i,
            ...,
            shape=shape,
            z=z,
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, v: (
                ((z) - (xp.full(shape, 0.0625, dtype=xp.float64, device=device)))
                - ((xp.full(shape, 0.125, dtype=xp.float64, device=device)) * (v))
            ),
            z,
            ...,
            shape=shape,
            z=z,
            v=v,
        )
        p: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (
                (xp.full(shape, 1237, dtype=xp.uint64, device=device))
                + (
                    (
                        xp.astype(
                            (i) - (xp.full(shape, 1, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    )
                    * (xp.full(shape, 27, dtype=xp.uint64, device=device))
                )
            ),
            p,
            ...,
            shape=shape,
            i=i,
        )
        h[0] = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (p) + (xp.full(shape, 26, dtype=xp.uint64, device=device)),
            ),
            h[0],
            ...,
            shape=shape,
            p=p,
        )
        j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 17, dtype=xp.int32, device=device),
            j,
            ...,
            shape=shape,
        )
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        r_break = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            r_break,
            ...,
            shape=shape,
        )
        cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak):
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, j: utils._cast_bool(
                        xp, (j) <= (xp.full(shape, 10, dtype=xp.int32, device=device))
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    j=j,
                )
                if xp.any(cond_0):
                    r_break = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0,
                        ...,
                        shape=shape,
                    )

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                h[0] = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, h, z, p, j: utils.mul_add_float64(
                        xp,
                        h[0],
                        z,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p)
                            + (
                                xp.astype(
                                    (xp.full(shape, 8, dtype=xp.int32, device=device))
                                    + (j),
                                    xp.uint64,
                                )
                            ),
                        ),
                    ),
                    h[0],
                    ...,
                    shape=shape,
                    h=h,
                    z=z,
                    p=p,
                    j=j,
                )
                j = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, j: (
                        (j) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    j,
                    ...,
                    shape=shape,
                    j=j,
                )

            if xp.all(r_break):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        l[0] = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
            l[0],
            ...,
            shape=shape,
        )
        j_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 10, dtype=xp.int32, device=device),
            j_0,
            ...,
            shape=shape,
        )
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0,
            ...,
            shape=shape,
        )
        cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0):
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, j_0: utils._cast_bool(
                        xp, (j_0) <= (xp.full(shape, 7, dtype=xp.int32, device=device))
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    j_0=j_0,
                )
                if xp.any(cond_0_1):
                    break_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, break_0: ~(break_0),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                    break_0=break_0,
                )
                hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_th = [th]
                lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_tl = [tl]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, hi_th, lo_tl, h, z: a_mul(
                        xp, shape, device, hi_th, lo_tl, h[0], z
                    ),
                    ...,
                    shape=shape,
                    hi_th=hi_th,
                    lo_tl=lo_tl,
                    h=h,
                    z=z,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, hi_th: hi_th[0],
                    th,
                    ...,
                    shape=shape,
                    hi_th=hi_th,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, lo_tl: lo_tl[0],
                    tl,
                    ...,
                    shape=shape,
                    lo_tl=lo_tl,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                    tl,
                    ...,
                    shape=shape,
                    l=l,
                    z=z,
                    tl=tl,
                )
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, h, l, p, j_0, th: two_sum(
                        xp,
                        shape,
                        device,
                        h,
                        l,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p)
                            + (
                                xp.astype(
                                    (xp.full(shape, 8, dtype=xp.int32, device=device))
                                    + (j_0),
                                    xp.uint64,
                                )
                            ),
                        ),
                        th,
                    ),
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                    p=p,
                    j_0=j_0,
                    th=th,
                )
                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, l, tl: (l[0]) + (tl),
                    l[0],
                    ...,
                    shape=shape,
                    l=l,
                    tl=tl,
                )
                j_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, j_0: (
                        (j_0) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    j_0,
                    ...,
                    shape=shape,
                    j_0=j_0,
                )

            if xp.all(break_0):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        j_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 7, dtype=xp.int32, device=device),
            j_0_1,
            ...,
            shape=shape,
        )
        break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0_1,
            ...,
            shape=shape,
        )
        cond_nobreak_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0_1,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0_1):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, j_0_1: utils._cast_bool(
                        xp, (j_0_1) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    j_0_1=j_0_1,
                )
                if xp.any(cond_0_1_2):
                    break_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0_1,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0_1):
                        break

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, break_0_1: ~(break_0_1),
                    cond_nobreak_0_1,
                    ...,
                    shape=shape,
                    break_0_1=break_0_1,
                )
                hi_th_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_th_0 = [th]
                lo_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_tl_0 = [tl]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, hi_th_0, lo_tl_0, h, z: a_mul(
                        xp, shape, device, hi_th_0, lo_tl_0, h[0], z
                    ),
                    ...,
                    shape=shape,
                    hi_th_0=hi_th_0,
                    lo_tl_0=lo_tl_0,
                    h=h,
                    z=z,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, hi_th_0: hi_th_0[0],
                    th,
                    ...,
                    shape=shape,
                    hi_th_0=hi_th_0,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, lo_tl_0: lo_tl_0[0],
                    tl,
                    ...,
                    shape=shape,
                    lo_tl_0=lo_tl_0,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, l, z, tl: utils.mul_add_float64(xp, l[0], z, tl),
                    tl,
                    ...,
                    shape=shape,
                    l=l,
                    z=z,
                    tl=tl,
                )
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, h, l, p, j_0_1, th: two_sum(
                        xp,
                        shape,
                        device,
                        h,
                        l,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p)
                            + (
                                xp.astype(
                                    (xp.full(shape, 2, dtype=xp.int32, device=device))
                                    * (j_0_1),
                                    xp.uint64,
                                )
                            ),
                        ),
                        th,
                    ),
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                    p=p,
                    j_0_1=j_0_1,
                    th=th,
                )
                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, l, p, j_0_1, tl: (
                        (l[0])
                        + (
                            (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (p)
                                    + (
                                        xp.astype(
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        2,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                                * (j_0_1)
                                            )
                                            + (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            ),
                                            xp.uint64,
                                        )
                                    ),
                                )
                            )
                            + (tl)
                        )
                    ),
                    l[0],
                    ...,
                    shape=shape,
                    l=l,
                    p=p,
                    j_0_1=j_0_1,
                    tl=tl,
                )
                j_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, j_0_1: (
                        (j_0_1) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    j_0_1,
                    ...,
                    shape=shape,
                    j_0_1=j_0_1,
                )

            if xp.all(break_0_1):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )

    print("not all control flow returned in cr_erf_accurate\n", end="")
    raise RuntimeError()


def s_mul[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    bh: utils.ShapedArray[Shape, Device, utils.float64],
    bl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = utils._copy_array(xp, a)
    bh = utils._copy_array(xp, bh)
    bl = utils._copy_array(xp, bl)
    a_mul(xp, shape, device, hi, lo, a, bh)
    lo[0] = utils.mul_add_float64(xp, a, bl, lo[0])


def d_mul[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    ah: utils.ShapedArray[Shape, Device, utils.float64],
    al: utils.ShapedArray[Shape, Device, utils.float64],
    bh: utils.ShapedArray[Shape, Device, utils.float64],
    bl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    ah = utils._copy_array(xp, ah)
    al = utils._copy_array(xp, al)
    bh = utils._copy_array(xp, bh)
    bl = utils._copy_array(xp, bl)
    a_mul(xp, shape, device, hi, lo, ah, bh)
    lo[0] = utils.mul_add_float64(xp, ah, bl, lo[0])
    lo[0] = utils.mul_add_float64(xp, al, bh, lo[0])


def fast_sum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    a: utils.ShapedArray[Shape, Device, utils.float64],
    bh: utils.ShapedArray[Shape, Device, utils.float64],
    bl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    a = utils._copy_array(xp, a)
    bh = utils._copy_array(xp, bh)
    bl = utils._copy_array(xp, bl)
    fast_two_sum(xp, shape, device, hi, lo, a, bh)
    lo[0] = (lo[0]) + (bl)


def q_1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    zh: utils.ShapedArray[Shape, Device, utils.float64],
    zl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    zh = utils._copy_array(xp, zh)
    zl = utils._copy_array(xp, zl)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (zh) + (zl)
    q: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    q = utils.mul_add_float64(
        xp,
        xp.full(shape, 0.0416666666881331, dtype=xp.float64, device=device),
        zh,
        xp.full(shape, 0.16666666679041395, dtype=xp.float64, device=device),
    )
    q = utils.mul_add_float64(
        xp, q, z, xp.full(shape, 0.5, dtype=xp.float64, device=device)
    )
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        (q) * (z),
    )
    d_mul(xp, shape, device, hi, lo, zh, zl, hi[0], lo[0])
    fast_sum(
        xp,
        shape,
        device,
        hi,
        lo,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        hi[0],
        lo[0],
    )


def exp_1[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k = xp.round(
        (xh) * (xp.full(shape, 5909.278887481194, dtype=xp.float64, device=device))
    )
    kh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    kl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_kh: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_kh = [kh]
    lo_kl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_kl = [kl]
    s_mul(
        xp,
        shape,
        device,
        hi_kh,
        lo_kl,
        k,
        xp.full(shape, 0.0001692253858788929, dtype=xp.float64, device=device),
        xp.full(shape, 5.661735385366942e-21, dtype=xp.float64, device=device),
    )
    kh = hi_kh[0]
    kl = lo_kl[0]
    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_yh: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_yh = [yh]
    lo_yl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_yl = [yl]
    fast_two_sum(xp, shape, device, hi_yh, lo_yl, (xh) - (kh), xl)
    yh = hi_yh[0]
    yl = lo_yl[0]
    yl = (yl) - (kl)
    K: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    K = xp.astype(k, xp.int64)
    M: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    M = ((K) >> (xp.full(shape, 12, dtype=xp.int64, device=device))) + (
        xp.full(shape, 1023, dtype=xp.int64, device=device)
    )
    i2: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i2 = ((K) >> (xp.full(shape, 6, dtype=xp.int64, device=device))) & (
        xp.full(shape, 63, dtype=xp.int64, device=device)
    )
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i1 = (K) & (xp.full(shape, 63, dtype=xp.int64, device=device))
    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1h = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 2506, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i2, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1l = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 2506, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i2, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2h = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 2634, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i1, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    t2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2l = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 2634, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    d_mul(xp, shape, device, hi, lo, t2h, t2l, t1h, t1l)
    qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_qh: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_qh = [qh]
    lo_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_ql = [ql]
    q_1(xp, shape, device, hi_qh, lo_ql, yh, yl)
    qh = hi_qh[0]
    ql = lo_ql[0]
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], qh, ql)
    _d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    _d = utils._view_uint64_as_float64(
        xp,
        xp.astype(
            (M) << (xp.full(shape, 52, dtype=xp.int64, device=device)), xp.uint64
        ),
    )
    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def exp_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    e: list[utils.ShapedArray[Shape, Device, utils.int32]],
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    k = xp.astype(
        xp.round(
            (xh) * (xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device))
        ),
        xp.int32,
    )
    yh = utils.mul_add_float64(
        xp,
        xp.astype(-(k), xp.float64),
        xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
        xh,
    )
    hi_th: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_th = [th]
    lo_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_tl = [tl]
    two_sum(
        xp,
        shape,
        device,
        hi_th,
        lo_tl,
        (-(xp.astype(k, xp.float64)))
        * (xp.full(shape, 2.31904681384628e-17, dtype=xp.float64, device=device)),
        xl,
    )
    th = hi_th[0]
    tl = lo_tl[0]
    hi_yh: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_yh = [yh]
    lo_yl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_yl = [yl]
    fast_two_sum(xp, shape, device, hi_yh, lo_yl, yh, th)
    yh = hi_yh[0]
    yl = lo_yl[0]
    yl = utils.mul_add_float64(
        xp,
        xp.astype(-(k), xp.float64),
        xp.full(shape, 1.94704509238075e-31, dtype=xp.float64, device=device),
        (yl) + (tl),
    )
    h[0] = xp.full(shape, 1.1600760589882384e-17, dtype=xp.float64, device=device)
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.full(shape, 18, dtype=xp.int32, device=device)
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, i: utils._cast_bool(
                    xp, (i) < (xp.full(shape, 16, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                i=i,
            )
            if xp.any(cond):
                r_break = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            h[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, h, yh, i: utils.mul_add_float64(
                    xp,
                    h[0],
                    yh,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 2762, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (i)
                                + (xp.full(shape, 8, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        ),
                    ),
                ),
                h[0],
                ...,
                shape=shape,
                h=h,
                yh=yh,
                i=i,
            )
            i = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, i: (
                    (i) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                i,
                ...,
                shape=shape,
                i=i,
            )

        if xp.all(r_break):
            break

    hi_th_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_th_0 = [th]
    lo_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_tl_0 = [tl]
    a_mul(xp, shape, device, hi_th_0, lo_tl_0, h[0], yh)
    th = hi_th_0[0]
    tl = lo_tl_0[0]
    tl = utils.mul_add_float64(xp, h[0], yl, tl)
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        l,
        xp.full(shape, 7.64716844511659e-13, dtype=xp.float64, device=device),
        th,
    )
    l[0] = (l[0]) + (tl)
    i_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i_0 = xp.full(shape, 14, dtype=xp.int32, device=device)
    break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    break_0 = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak_0):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, i_0: utils._cast_bool(
                    xp, (i_0) < (xp.full(shape, 8, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                i_0=i_0,
            )
            if xp.any(cond_0):
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                    shape=shape,
                )
                if xp.all(break_0):
                    break

                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond_nobreak_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, break_0: ~(break_0),
                cond_nobreak_0,
                ...,
                shape=shape,
                break_0=break_0,
            )
            hi_th_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0_1 = [th]
            lo_tl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, hi_th_0_1, lo_tl_0_1, h, yh: a_mul(
                    xp, shape, device, hi_th_0_1, lo_tl_0_1, h[0], yh
                ),
                ...,
                shape=shape,
                hi_th_0_1=hi_th_0_1,
                lo_tl_0_1=lo_tl_0_1,
                h=h,
                yh=yh,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, hi_th_0_1: hi_th_0_1[0],
                th,
                ...,
                shape=shape,
                hi_th_0_1=hi_th_0_1,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, lo_tl_0_1: lo_tl_0_1[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0_1=lo_tl_0_1,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, h, yl, tl: utils.mul_add_float64(xp, h[0], yl, tl),
                tl,
                ...,
                shape=shape,
                h=h,
                yl=yl,
                tl=tl,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, l, yh, tl: utils.mul_add_float64(xp, l[0], yh, tl),
                tl,
                ...,
                shape=shape,
                l=l,
                yh=yh,
                tl=tl,
            )
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, h, l, i_0, th: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    l,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 2762, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (i_0)
                                + (xp.full(shape, 8, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        ),
                    ),
                    th,
                ),
                ...,
                shape=shape,
                h=h,
                l=l,
                i_0=i_0,
                th=th,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, l, tl: (l[0]) + (tl),
                l[0],
                ...,
                shape=shape,
                l=l,
                tl=tl,
            )
            i_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0,
                lambda shape, i_0: (
                    (i_0) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                i_0,
                ...,
                shape=shape,
                i_0=i_0,
            )

        if xp.all(break_0):
            break

    i_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i_0_1 = xp.full(shape, 7, dtype=xp.int32, device=device)
    break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    break_0_1 = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak_0_1 = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak_0_1):
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, i_0_1: utils._cast_bool(
                    xp, (i_0_1) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond_0_1,
                ...,
                shape=shape,
                i_0_1=i_0_1,
            )
            if xp.any(cond_0_1):
                break_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    break_0_1,
                    ...,
                    shape=shape,
                )
                if xp.all(break_0_1):
                    break

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_nobreak_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, break_0_1: ~(break_0_1),
                cond_nobreak_0_1,
                ...,
                shape=shape,
                break_0_1=break_0_1,
            )
            hi_th_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_th_0_1_2 = [th]
            lo_tl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_tl_0_1_2 = [tl]
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, hi_th_0_1_2, lo_tl_0_1_2, h, yh: a_mul(
                    xp, shape, device, hi_th_0_1_2, lo_tl_0_1_2, h[0], yh
                ),
                ...,
                shape=shape,
                hi_th_0_1_2=hi_th_0_1_2,
                lo_tl_0_1_2=lo_tl_0_1_2,
                h=h,
                yh=yh,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, hi_th_0_1_2: hi_th_0_1_2[0],
                th,
                ...,
                shape=shape,
                hi_th_0_1_2=hi_th_0_1_2,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, lo_tl_0_1_2: lo_tl_0_1_2[0],
                tl,
                ...,
                shape=shape,
                lo_tl_0_1_2=lo_tl_0_1_2,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, h, yl, tl: utils.mul_add_float64(xp, h[0], yl, tl),
                tl,
                ...,
                shape=shape,
                h=h,
                yl=yl,
                tl=tl,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, l, yh, tl: utils.mul_add_float64(xp, l[0], yh, tl),
                tl,
                ...,
                shape=shape,
                l=l,
                yh=yh,
                tl=tl,
            )
            utils._apply_where_unit_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, h, l, i_0_1, th: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    l,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 2762, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (xp.full(shape, 2, dtype=xp.int32, device=device))
                                * (i_0_1),
                                xp.uint64,
                            )
                        ),
                    ),
                    th,
                ),
                ...,
                shape=shape,
                h=h,
                l=l,
                i_0_1=i_0_1,
                th=th,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, l, tl, i_0_1: (
                    (l[0])
                    + (
                        (tl)
                        + (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 2762, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    2,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                            * (i_0_1)
                                        )
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    )
                ),
                l[0],
                ...,
                shape=shape,
                l=l,
                tl=tl,
                i_0_1=i_0_1,
            )
            i_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak_0_1,
                lambda shape, i_0_1: (
                    (i_0_1) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                i_0_1,
                ...,
                shape=shape,
                i_0_1=i_0_1,
            )

        if xp.all(break_0_1):
            break

    e[0] = k


def erfc_asympt_fast[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp,
                (x)
                >= (xp.full(shape, 25.85589130550742, dtype=xp.float64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            x=x,
        )
        if xp.any(cond):
            h[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                h[0],
                ...,
                shape=shape,
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                l[0],
                ...,
                shape=shape,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        eh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        uh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        hi_uh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh = [uh]
        lo_ul: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh, lo_ul, x: a_mul(xp, shape, device, hi_uh, lo_ul, x, x),
            ...,
            shape=shape,
            hi_uh=hi_uh,
            lo_ul=lo_ul,
            x=x,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh: hi_uh[0],
            uh,
            ...,
            shape=shape,
            hi_uh=hi_uh,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul: lo_ul[0],
            ul,
            ...,
            shape=shape,
            lo_ul=lo_ul,
        )
        hi_eh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_eh = [eh]
        lo_el: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_el = [el]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_eh, lo_el, uh, ul: exp_1(
                xp, shape, device, hi_eh, lo_el, -(uh), -(ul)
            ),
            ...,
            shape=shape,
            hi_eh=hi_eh,
            lo_el=lo_el,
            uh=uh,
            ul=ul,
        )
        eh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_eh: hi_eh[0],
            eh,
            ...,
            shape=shape,
            hi_eh=hi_eh,
        )
        el = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_el: lo_el[0],
            el,
            ...,
            shape=shape,
            lo_el=lo_el,
        )
        yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (x)
            ),
            yh,
            ...,
            shape=shape,
            x=x,
        )
        yl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yh, x: (
                (yh)
                * (
                    utils.mul_add_float64(
                        xp,
                        -(x),
                        yh,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    )
                )
            ),
            yl,
            ...,
            shape=shape,
            yh=yh,
            x=x,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            i,
            ...,
            shape=shape,
        )
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        r_break = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            r_break,
            ...,
            shape=shape,
        )
        cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak):
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, yh, i: utils._cast_bool(
                        xp,
                        (yh)
                        <= (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 2790, dtype=xp.uint64, device=device))
                                + (xp.astype(i, xp.uint64)),
                            )
                        ),
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    yh=yh,
                    i=i,
                )
                if xp.any(cond_0):
                    r_break = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0,
                        ...,
                        shape=shape,
                    )

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, i: (
                        (i) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    i,
                    ...,
                    shape=shape,
                    i=i,
                )

            if xp.all(r_break):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        p: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (
                (xp.full(shape, 2796, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 13, dtype=xp.uint64, device=device))
                )
            ),
            p,
            ...,
            shape=shape,
            i=i,
        )
        hi_uh_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh_0 = [uh]
        lo_ul_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul_0 = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0, lo_ul_0, yh: a_mul(
                xp, shape, device, hi_uh_0, lo_ul_0, yh, yh
            ),
            ...,
            shape=shape,
            hi_uh_0=hi_uh_0,
            lo_ul_0=lo_ul_0,
            yh=yh,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0: hi_uh_0[0],
            uh,
            ...,
            shape=shape,
            hi_uh_0=hi_uh_0,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul_0: lo_ul_0[0],
            ul,
            ...,
            shape=shape,
            lo_ul_0=lo_ul_0,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yh, yl, ul: utils.mul_add_float64(
                xp,
                (xp.full(shape, 2.0, dtype=xp.float64, device=device)) * (yh),
                yl,
                ul,
            ),
            ul,
            ...,
            shape=shape,
            yh=yh,
            yl=yl,
            ul=ul,
        )
        zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (p) + (xp.full(shape, 12, dtype=xp.uint64, device=device)),
            ),
            zh,
            ...,
            shape=shape,
            p=p,
        )
        zh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zh, uh, p: utils.mul_add_float64(
                xp,
                zh,
                uh,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 11, dtype=xp.uint64, device=device)),
                ),
            ),
            zh,
            ...,
            shape=shape,
            zh=zh,
            uh=uh,
            p=p,
        )
        zh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zh, uh, p: utils.mul_add_float64(
                xp,
                zh,
                uh,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 10, dtype=xp.uint64, device=device)),
                ),
            ),
            zh,
            ...,
            shape=shape,
            zh=zh,
            uh=uh,
            p=p,
        )
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, zh, uh, ul: s_mul(xp, shape, device, h, l, zh, uh, ul),
            ...,
            shape=shape,
            h=h,
            l=l,
            zh=zh,
            uh=uh,
            ul=ul,
        )
        hi_zh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_zh = [zh]
        lo_zl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_zl = [zl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_zh, lo_zl, p, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_zh,
                lo_zl,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (p) + (xp.full(shape, 9, dtype=xp.uint64, device=device)),
                ),
                h[0],
            ),
            ...,
            shape=shape,
            hi_zh=hi_zh,
            lo_zl=lo_zl,
            p=p,
            h=h,
        )
        zh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_zh: hi_zh[0],
            zh,
            ...,
            shape=shape,
            hi_zh=hi_zh,
        )
        zl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_zl: lo_zl[0],
            zl,
            ...,
            shape=shape,
            lo_zl=lo_zl,
        )
        zl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zl, l: (zl) + (l[0]),
            zl,
            ...,
            shape=shape,
            zl=zl,
            l=l,
        )
        j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 15, dtype=xp.int32, device=device),
            j,
            ...,
            shape=shape,
        )
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0,
            ...,
            shape=shape,
        )
        cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0):
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, j: utils._cast_bool(
                        xp, (j) < (xp.full(shape, 3, dtype=xp.int32, device=device))
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    j=j,
                )
                if xp.any(cond_0_1):
                    break_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, break_0: ~(break_0),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                    break_0=break_0,
                )
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, h, l, zh, zl, uh, ul: d_mul(
                        xp, shape, device, h, l, zh, zl, uh, ul
                    ),
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                    zh=zh,
                    zl=zl,
                    uh=uh,
                    ul=ul,
                )
                hi_zh_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_zh_0 = [zh]
                lo_zl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_zl_0 = [zl]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, hi_zh_0, lo_zl_0, p, j, h: fast_two_sum(
                        xp,
                        shape,
                        device,
                        hi_zh_0,
                        lo_zl_0,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p)
                            + (
                                xp.astype(
                                    (
                                        (j)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    // (
                                        xp.full(shape, 2, dtype=xp.int32, device=device)
                                    ),
                                    xp.uint64,
                                )
                            ),
                        ),
                        h[0],
                    ),
                    ...,
                    shape=shape,
                    hi_zh_0=hi_zh_0,
                    lo_zl_0=lo_zl_0,
                    p=p,
                    j=j,
                    h=h,
                )
                zh = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, hi_zh_0: hi_zh_0[0],
                    zh,
                    ...,
                    shape=shape,
                    hi_zh_0=hi_zh_0,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, lo_zl_0: lo_zl_0[0],
                    zl,
                    ...,
                    shape=shape,
                    lo_zl_0=lo_zl_0,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, zl, l: (zl) + (l[0]),
                    zl,
                    ...,
                    shape=shape,
                    zl=zl,
                    l=l,
                )
                j = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, j: (
                        (j) - (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    j,
                    ...,
                    shape=shape,
                    j=j,
                )

            if xp.all(break_0):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, zh, zl, uh, ul: d_mul(
                xp, shape, device, h, l, zh, zl, uh, ul
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            zh=zh,
            zl=zl,
            uh=uh,
            ul=ul,
        )
        hi_zh_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_zh_0_1 = [zh]
        lo_zl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_zl_0_1 = [zl]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_zh_0_1, lo_zl_0_1, p, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_zh_0_1,
                lo_zl_0_1,
                utils._index_array(xp, utils.Constant.eval(xp, device, clut), p),
                h[0],
            ),
            ...,
            shape=shape,
            hi_zh_0_1=hi_zh_0_1,
            lo_zl_0_1=lo_zl_0_1,
            p=p,
            h=h,
        )
        zh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_zh_0_1: hi_zh_0_1[0],
            zh,
            ...,
            shape=shape,
            hi_zh_0_1=hi_zh_0_1,
        )
        zl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_zl_0_1: lo_zl_0_1[0],
            zl,
            ...,
            shape=shape,
            lo_zl_0_1=lo_zl_0_1,
        )
        zl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zl, l, p: (
                (zl)
                + (
                    (l[0])
                    + (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                )
            ),
            zl,
            ...,
            shape=shape,
            zl=zl,
            l=l,
            p=p,
        )
        hi_uh_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh_0_1 = [uh]
        lo_ul_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul_0_1 = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0_1, lo_ul_0_1, zh, zl, yh, yl: d_mul(
                xp, shape, device, hi_uh_0_1, lo_ul_0_1, zh, zl, yh, yl
            ),
            ...,
            shape=shape,
            hi_uh_0_1=hi_uh_0_1,
            lo_ul_0_1=lo_ul_0_1,
            zh=zh,
            zl=zl,
            yh=yh,
            yl=yl,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0_1: hi_uh_0_1[0],
            uh,
            ...,
            shape=shape,
            hi_uh_0_1=hi_uh_0_1,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul_0_1: lo_ul_0_1[0],
            ul,
            ...,
            shape=shape,
            lo_ul_0_1=lo_ul_0_1,
        )
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, uh, ul, eh, el: d_mul(
                xp, shape, device, h, l, uh, ul, eh, el
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            uh=uh,
            ul=ul,
            eh=eh,
            el=el,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: utils._cast_bool(
                xp,
                (h[0])
                >= (
                    xp.full(
                        shape, 3.5543726719065856e-288, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            h=h,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, h: (
                    (
                        xp.full(
                            shape,
                            6.2601028758013134e-21,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (h[0])
                ),
                out,
                ...,
                shape=shape,
                h=h,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape: xp.full(
                    shape, 2.2250738585072014e-308, dtype=xp.float64, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_0_1,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in erfc_asympt_fast\n", end="")
    raise RuntimeError()


def cr_erfc_fast[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp, (x) < (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond,
            ...,
            shape=shape,
            x=x,
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, h, l, x: cr_erf_fast(xp, shape, device, h, l, -(x)),
                impure,
                ...,
                shape=shape,
                h=h,
                l=l,
                x=x,
            )
            err = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure: impure,
                err,
                ...,
                shape=shape,
                impure=impure,
            )
            err = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, err, h: (err) * (h[0]),
                err,
                ...,
                shape=shape,
                err=err,
                h=h,
            )
            t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t = [t]
            utils._apply_where_unit_with_out(
                xp,
                cond_0,
                lambda shape, h, lo_t: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_t,
                    xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    h[0],
                ),
                ...,
                shape=shape,
                h=h,
                lo_t=lo_t,
            )
            t = utils._apply_where_with_out(
                xp, cond_0, lambda shape, lo_t: lo_t[0], t, ..., shape=shape, lo_t=lo_t
            )
            l[0] = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t, l: (t) + (l[0]),
                l[0],
                ...,
                shape=shape,
                t=t,
                l=l,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, err: (
                    (err)
                    + (
                        xp.full(
                            shape,
                            2.465190328815662e-31,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                err=err,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    <= (
                        xp.full(
                            shape, 2.8845070422535213, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_1):
                err_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, h, l, x: cr_erf_fast(xp, shape, device, h, l, x),
                    impure_0,
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                    x=x,
                )
                err_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, impure_0: impure_0,
                    err_0,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                err_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, err_0, h: (err_0) * (h[0]),
                    err_0,
                    ...,
                    shape=shape,
                    err_0=err_0,
                    h=h,
                )
                t_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_t_0 = [t_0]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, h, lo_t_0: fast_two_sum(
                        xp,
                        shape,
                        device,
                        h,
                        lo_t_0,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        -(h[0]),
                    ),
                    ...,
                    shape=shape,
                    h=h,
                    lo_t_0=lo_t_0,
                )
                t_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, lo_t_0: lo_t_0[0],
                    t_0,
                    ...,
                    shape=shape,
                    lo_t_0=lo_t_0,
                )
                l[0] = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, t_0, l: (t_0) - (l[0]),
                    l[0],
                    ...,
                    shape=shape,
                    t_0=t_0,
                    l=l,
                )
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, x: utils._cast_bool(
                        xp,
                        (x)
                        >= (
                            xp.full(
                                shape,
                                0.4769362762044699,
                                dtype=xp.float64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    x=x,
                )
                if xp.any(cond_0_1_2):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, err_0: err_0,
                        out,
                        ...,
                        shape=shape,
                        err_0=err_0,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, err_0: (
                        (err_0)
                        + (
                            xp.full(
                                shape,
                                6.162975822039155e-32,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    err_0=err_0,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, x: erfc_asympt_fast(xp, shape, device, h, l, x),
            impure_0_1,
            ...,
            shape=shape,
            h=h,
            l=l,
            x=x,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1: impure_0_1,
            out,
            ...,
            shape=shape,
            impure_0_1=impure_0_1,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_erfc_fast\n", end="")
    raise RuntimeError()


def erfc_asympt_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            i,
            ...,
            shape=shape,
        )
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        r_break = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            r_break,
            ...,
            shape=shape,
        )
        cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak):
                cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, i: utils._cast_bool(
                        xp, (i) >= (xp.full(shape, 22, dtype=xp.int32, device=device))
                    ),
                    cond,
                    ...,
                    shape=shape,
                    i=i,
                )
                if xp.any(cond):
                    r_break = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond,
                        ...,
                        shape=shape,
                    )

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, x, i: utils._cast_bool(
                        xp,
                        (x)
                        == (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 2874, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        ),
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    x=x,
                    i=i,
                )
                if xp.any(cond_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape, i: (
                            (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                2874,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (xp.astype(i, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        xp.full(
                                            shape, 1, dtype=xp.uint64, device=device
                                        )
                                    ),
                                )
                            )
                            + (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                2874,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (xp.astype(i, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    ),
                                )
                            )
                        ),
                        out,
                        ...,
                        shape=shape,
                        i=i,
                    )
                    r_break = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, i: (
                        (i) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    i,
                    ...,
                    shape=shape,
                    i=i,
                )

            if xp.all(r_break):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp,
                (x)
                == (
                    xp.full(shape, 26.560485590559058, dtype=xp.float64, device=device)
                ),
            ),
            cond_0_1,
            ...,
            shape=shape,
            x=x,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(
                    shape, 8.907573520005566e-309, dtype=xp.float64, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        eh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        uh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        hi_uh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh = [uh]
        lo_ul: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh, lo_ul, x: a_mul(xp, shape, device, hi_uh, lo_ul, x, x),
            ...,
            shape=shape,
            hi_uh=hi_uh,
            lo_ul=lo_ul,
            x=x,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh: hi_uh[0],
            uh,
            ...,
            shape=shape,
            hi_uh=hi_uh,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul: lo_ul[0],
            ul,
            ...,
            shape=shape,
            lo_ul=lo_ul,
        )
        e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        h_eh: list[utils.ShapedArray[Shape, Device, utils.float64]]
        h_eh = [eh]
        l_el: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_el = [el]
        e_e: list[utils.ShapedArray[Shape, Device, utils.int32]]
        e_e = [e]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_eh, l_el, e_e, uh, ul: exp_accurate(
                xp, shape, device, h_eh, l_el, e_e, -(uh), -(ul)
            ),
            ...,
            shape=shape,
            h_eh=h_eh,
            l_el=l_el,
            e_e=e_e,
            uh=uh,
            ul=ul,
        )
        eh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_eh: h_eh[0],
            eh,
            ...,
            shape=shape,
            h_eh=h_eh,
        )
        el = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l_el: l_el[0],
            el,
            ...,
            shape=shape,
            l_el=l_el,
        )
        e = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, e_e: e_e[0], e, ..., shape=shape, e_e=e_e
        )
        yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (x)
            ),
            yh,
            ...,
            shape=shape,
            x=x,
        )
        yl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yh, x: (
                (yh)
                * (
                    utils.mul_add_float64(
                        xp,
                        -(x),
                        yh,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    )
                )
            ),
            yl,
            ...,
            shape=shape,
            yh=yh,
            x=x,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            i_0,
            ...,
            shape=shape,
        )
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0,
            ...,
            shape=shape,
        )
        cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, yh, i_0: utils._cast_bool(
                        xp,
                        (yh)
                        <= (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 2940, dtype=xp.uint64, device=device))
                                + (xp.astype(i_0, xp.uint64)),
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    yh=yh,
                    i_0=i_0,
                )
                if xp.any(cond_0_1_2):
                    break_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, break_0: ~(break_0),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                    break_0=break_0,
                )
                i_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, i_0: (
                        (i_0) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    i_0,
                    ...,
                    shape=shape,
                    i_0=i_0,
                )

            if xp.all(break_0):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        p: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i_0: (
                (xp.full(shape, 2950, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i_0, xp.uint64))
                    * (xp.full(shape, 30, dtype=xp.uint64, device=device))
                )
            ),
            p,
            ...,
            shape=shape,
            i_0=i_0,
        )
        hi_uh_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh_0 = [uh]
        lo_ul_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul_0 = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0, lo_ul_0, yh: a_mul(
                xp, shape, device, hi_uh_0, lo_ul_0, yh, yh
            ),
            ...,
            shape=shape,
            hi_uh_0=hi_uh_0,
            lo_ul_0=lo_ul_0,
            yh=yh,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0: hi_uh_0[0],
            uh,
            ...,
            shape=shape,
            hi_uh_0=hi_uh_0,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul_0: lo_ul_0[0],
            ul,
            ...,
            shape=shape,
            lo_ul_0=lo_ul_0,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, yh, yl, ul: utils.mul_add_float64(
                xp,
                (xp.full(shape, 2.0, dtype=xp.float64, device=device)) * (yh),
                yl,
                ul,
            ),
            ul,
            ...,
            shape=shape,
            yh=yh,
            yl=yl,
            ul=ul,
        )
        zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, p, i_0: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (p)
                + (
                    xp.astype(
                        (xp.full(shape, 20, dtype=xp.int32, device=device)) + (i_0),
                        xp.uint64,
                    )
                ),
            ),
            zh,
            ...,
            shape=shape,
            p=p,
            i_0=i_0,
        )
        zl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
            zl,
            ...,
            shape=shape,
        )
        j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i_0: (
                (xp.full(shape, 27, dtype=xp.int32, device=device))
                + ((xp.full(shape, 2, dtype=xp.int32, device=device)) * (i_0))
            ),
            j,
            ...,
            shape=shape,
            i_0=i_0,
        )
        break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0_1,
            ...,
            shape=shape,
        )
        cond_nobreak_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0_1,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0_1):
                cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, j: utils._cast_bool(
                        xp, (j) < (xp.full(shape, 13, dtype=xp.int32, device=device))
                    ),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                    j=j,
                )
                if xp.any(cond_0_1_2_3):
                    break_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0_1,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0_1):
                        break

                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, break_0_1: ~(break_0_1),
                    cond_nobreak_0_1,
                    ...,
                    shape=shape,
                    break_0_1=break_0_1,
                )
                hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_h = [h]
                lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_l = [l]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, hi_h, lo_l, zh, uh: a_mul(
                        xp, shape, device, hi_h, lo_l, zh, uh
                    ),
                    ...,
                    shape=shape,
                    hi_h=hi_h,
                    lo_l=lo_l,
                    zh=zh,
                    uh=uh,
                )
                h = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, hi_h: hi_h[0],
                    h,
                    ...,
                    shape=shape,
                    hi_h=hi_h,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, lo_l: lo_l[0],
                    l,
                    ...,
                    shape=shape,
                    lo_l=lo_l,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, zh, ul, l: utils.mul_add_float64(xp, zh, ul, l),
                    l,
                    ...,
                    shape=shape,
                    zh=zh,
                    ul=ul,
                    l=l,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, zl, uh, l: utils.mul_add_float64(xp, zl, uh, l),
                    l,
                    ...,
                    shape=shape,
                    zl=zl,
                    uh=uh,
                    l=l,
                )
                hi_zh: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_zh = [zh]
                lo_zl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_zl = [zl]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, hi_zh, lo_zl, p, j, h: two_sum(
                        xp,
                        shape,
                        device,
                        hi_zh,
                        lo_zl,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p)
                            + (
                                xp.astype(
                                    (
                                        (
                                            (j)
                                            - (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        // (
                                            xp.full(
                                                shape, 2, dtype=xp.int32, device=device
                                            )
                                        )
                                    )
                                    + (
                                        xp.full(shape, 6, dtype=xp.int32, device=device)
                                    ),
                                    xp.uint64,
                                )
                            ),
                        ),
                        h,
                    ),
                    ...,
                    shape=shape,
                    hi_zh=hi_zh,
                    lo_zl=lo_zl,
                    p=p,
                    j=j,
                    h=h,
                )
                zh = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, hi_zh: hi_zh[0],
                    zh,
                    ...,
                    shape=shape,
                    hi_zh=hi_zh,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, lo_zl: lo_zl[0],
                    zl,
                    ...,
                    shape=shape,
                    lo_zl=lo_zl,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, zl, l: (zl) + (l),
                    zl,
                    ...,
                    shape=shape,
                    zl=zl,
                    l=l,
                )
                j = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, j: (
                        (j) - (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    j,
                    ...,
                    shape=shape,
                    j=j,
                )

            if xp.all(break_0_1):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        j_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 11, dtype=xp.int32, device=device),
            j_0,
            ...,
            shape=shape,
        )
        break_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0_1_2,
            ...,
            shape=shape,
        )
        cond_nobreak_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0_1_2,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0_1_2):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, j_0: utils._cast_bool(
                        xp, (j_0) < (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                    j_0=j_0,
                )
                if xp.any(cond_0_1_2_3_4):
                    break_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0_1_2,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0_1_2):
                        break

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, break_0_1_2: ~(break_0_1_2),
                    cond_nobreak_0_1_2,
                    ...,
                    shape=shape,
                    break_0_1_2=break_0_1_2,
                )
                hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_h_0 = [h]
                lo_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_l_0 = [l]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, hi_h_0, lo_l_0, zh, uh: a_mul(
                        xp, shape, device, hi_h_0, lo_l_0, zh, uh
                    ),
                    ...,
                    shape=shape,
                    hi_h_0=hi_h_0,
                    lo_l_0=lo_l_0,
                    zh=zh,
                    uh=uh,
                )
                h = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, hi_h_0: hi_h_0[0],
                    h,
                    ...,
                    shape=shape,
                    hi_h_0=hi_h_0,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, lo_l_0: lo_l_0[0],
                    l,
                    ...,
                    shape=shape,
                    lo_l_0=lo_l_0,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, zh, ul, l: utils.mul_add_float64(xp, zh, ul, l),
                    l,
                    ...,
                    shape=shape,
                    zh=zh,
                    ul=ul,
                    l=l,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, zl, uh, l: utils.mul_add_float64(xp, zl, uh, l),
                    l,
                    ...,
                    shape=shape,
                    zl=zl,
                    uh=uh,
                    l=l,
                )
                hi_zh_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_zh_0 = [zh]
                lo_zl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_zl_0 = [zl]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, hi_zh_0, lo_zl_0, p, j_0, h: two_sum(
                        xp,
                        shape,
                        device,
                        hi_zh_0,
                        lo_zl_0,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (p)
                            + (
                                xp.astype(
                                    (j_0)
                                    - (
                                        xp.full(shape, 1, dtype=xp.int32, device=device)
                                    ),
                                    xp.uint64,
                                )
                            ),
                        ),
                        h,
                    ),
                    ...,
                    shape=shape,
                    hi_zh_0=hi_zh_0,
                    lo_zl_0=lo_zl_0,
                    p=p,
                    j_0=j_0,
                    h=h,
                )
                zh = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, hi_zh_0: hi_zh_0[0],
                    zh,
                    ...,
                    shape=shape,
                    hi_zh_0=hi_zh_0,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, lo_zl_0: lo_zl_0[0],
                    zl,
                    ...,
                    shape=shape,
                    lo_zl_0=lo_zl_0,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, zl, l, p, j_0: (
                        (zl)
                        + (
                            (l)
                            + (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (p) + (xp.astype(j_0, xp.uint64)),
                                )
                            )
                        )
                    ),
                    zl,
                    ...,
                    shape=shape,
                    zl=zl,
                    l=l,
                    p=p,
                    j_0=j_0,
                )
                j_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1_2,
                    lambda shape, j_0: (
                        (j_0) - (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    j_0,
                    ...,
                    shape=shape,
                    j_0=j_0,
                )

            if xp.all(break_0_1_2):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        hi_uh_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh_0_1 = [uh]
        lo_ul_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul_0_1 = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0_1, lo_ul_0_1, zh, yh: a_mul(
                xp, shape, device, hi_uh_0_1, lo_ul_0_1, zh, yh
            ),
            ...,
            shape=shape,
            hi_uh_0_1=hi_uh_0_1,
            lo_ul_0_1=lo_ul_0_1,
            zh=zh,
            yh=yh,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0_1: hi_uh_0_1[0],
            uh,
            ...,
            shape=shape,
            hi_uh_0_1=hi_uh_0_1,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul_0_1: lo_ul_0_1[0],
            ul,
            ...,
            shape=shape,
            lo_ul_0_1=lo_ul_0_1,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zh, yl, ul: utils.mul_add_float64(xp, zh, yl, ul),
            ul,
            ...,
            shape=shape,
            zh=zh,
            yl=yl,
            ul=ul,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, zl, yh, ul: utils.mul_add_float64(xp, zl, yh, ul),
            ul,
            ...,
            shape=shape,
            zl=zl,
            yh=yh,
            ul=ul,
        )
        hi_uh_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_uh_0_1_2 = [uh]
        lo_ul_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_ul_0_1_2 = [ul]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0_1_2, lo_ul_0_1_2, uh, ul: fast_two_sum(
                xp, shape, device, hi_uh_0_1_2, lo_ul_0_1_2, uh, ul
            ),
            ...,
            shape=shape,
            hi_uh_0_1_2=hi_uh_0_1_2,
            lo_ul_0_1_2=lo_ul_0_1_2,
            uh=uh,
            ul=ul,
        )
        uh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_uh_0_1_2: hi_uh_0_1_2[0],
            uh,
            ...,
            shape=shape,
            hi_uh_0_1_2=hi_uh_0_1_2,
        )
        ul = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ul_0_1_2: lo_ul_0_1_2[0],
            ul,
            ...,
            shape=shape,
            lo_ul_0_1_2=lo_ul_0_1_2,
        )
        hi_h_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1 = [h]
        lo_l_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1, lo_l_0_1, uh, eh: a_mul(
                xp, shape, device, hi_h_0_1, lo_l_0_1, uh, eh
            ),
            ...,
            shape=shape,
            hi_h_0_1=hi_h_0_1,
            lo_l_0_1=lo_l_0_1,
            uh=uh,
            eh=eh,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1: hi_h_0_1[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1=hi_h_0_1,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1: lo_l_0_1[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1=lo_l_0_1,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, uh, el, l: utils.mul_add_float64(xp, uh, el, l),
            l,
            ...,
            shape=shape,
            uh=uh,
            el=el,
            l=l,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ul, eh, l: utils.mul_add_float64(xp, ul, eh, l),
            l,
            ...,
            shape=shape,
            ul=ul,
            eh=eh,
            l=l,
        )
        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        res = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, e: utils._ldexp_float64(xp, (h) + (l), e),
            res,
            ...,
            shape=shape,
            h=h,
            l=l,
            e=e,
        )
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, res: utils._cast_bool(
                xp,
                (res)
                < (
                    xp.full(
                        shape, 2.2250738585072014e-308, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            res=res,
        )
        if xp.any(cond_0_1_2_3_4_5):
            corr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            corr = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, h, res, e: (h) - (utils._ldexp_float64(xp, res, -(e))),
                corr,
                ...,
                shape=shape,
                h=h,
                res=res,
                e=e,
            )
            corr = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, corr, l: (corr) + (l),
                corr,
                ...,
                shape=shape,
                corr=corr,
                l=l,
            )
            res = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, res, corr, e: (res) + (utils._ldexp_float64(xp, corr, e)),
                res,
                ...,
                shape=shape,
                res=res,
                corr=corr,
                e=e,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, res: res, out, ..., shape=shape, res=res
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in erfc_asympt_accurate\n", end="")
    raise RuntimeError()


def cr_erfc_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp, (x) < (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond,
            ...,
            shape=shape,
            x=x,
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            i = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                i,
                ...,
                shape=shape,
            )
            r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                shape, dtype=xp.bool, device=device
            )
            r_break = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                r_break,
                ...,
                shape=shape,
            )
            cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                cond_nobreak,
                ...,
                shape=shape,
            )
            while True:
                if xp.any(cond_nobreak):
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        shape, dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i: utils._cast_bool(
                            xp,
                            (i) >= (xp.full(shape, 17, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                        i=i,
                    )
                    if xp.any(cond_0_1):
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1,
                            ...,
                            shape=shape,
                        )

                    cond_nobreak = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, r_break: ~(r_break),
                        cond_nobreak,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        shape, dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, x, i: utils._cast_bool(
                            xp,
                            (x)
                            == (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        xp.full(
                                            shape, 3250, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (xp.astype(i, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    ),
                                )
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        x=x,
                        i=i,
                    )
                    if xp.any(cond_0_1_0):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda shape, i: (
                                (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    3250,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (xp.astype(i, xp.uint64))
                                                * (
                                                    xp.full(
                                                        shape,
                                                        3,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                                + (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    3250,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (xp.astype(i, xp.uint64))
                                                * (
                                                    xp.full(
                                                        shape,
                                                        3,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                            ),
                            out,
                            ...,
                            shape=shape,
                            i=i,
                        )
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_0,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                    cond_nobreak = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, r_break: ~(r_break),
                        cond_nobreak,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )
                    i = utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i: (
                            (i) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                        ),
                        i,
                        ...,
                        shape=shape,
                        i=i,
                    )

                if xp.all(r_break):
                    break

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            h_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            h_h = [h]
            l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_l = [l]
            utils._apply_where_unit_with_out(
                xp,
                cond_0,
                lambda shape, h_h, l_l, x: cr_erf_accurate(
                    xp, shape, device, h_h, l_l, -(x)
                ),
                ...,
                shape=shape,
                h_h=h_h,
                l_l=l_l,
                x=x,
            )
            h = utils._apply_where_with_out(
                xp, cond_0, lambda shape, h_h: h_h[0], h, ..., shape=shape, h_h=h_h
            )
            l = utils._apply_where_with_out(
                xp, cond_0, lambda shape, l_l: l_l[0], l, ..., shape=shape, l_l=l_l
            )
            hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h = [h]
            lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_t = [t]
            utils._apply_where_unit_with_out(
                xp,
                cond_0,
                lambda shape, hi_h, lo_t, h: fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h,
                    lo_t,
                    xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    h,
                ),
                ...,
                shape=shape,
                hi_h=hi_h,
                lo_t=lo_t,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp, cond_0, lambda shape, hi_h: hi_h[0], h, ..., shape=shape, hi_h=hi_h
            )
            t = utils._apply_where_with_out(
                xp, cond_0, lambda shape, lo_t: lo_t[0], t, ..., shape=shape, lo_t=lo_t
            )
            l = utils._apply_where_with_out(
                xp, cond_0, lambda shape, t, l: (t) + (l), l, ..., shape=shape, t=t, l=l
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, h, l: (h) + (l),
                out,
                ...,
                shape=shape,
                h=h,
                l=l,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    <= (
                        xp.full(
                            shape, 1.7094723742995113, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_1_0_1):
                i_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                i_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    i_0,
                    ...,
                    shape=shape,
                )
                break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                    shape, dtype=xp.bool, device=device
                )
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                    shape=shape,
                )
                cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_nobreak_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                )
                while True:
                    if xp.any(cond_nobreak_0):
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros(shape, dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_nobreak_0,
                            lambda shape, i_0: utils._cast_bool(
                                xp,
                                (i_0)
                                >= (xp.full(shape, 29, dtype=xp.int32, device=device)),
                            ),
                            cond_0_1_2,
                            ...,
                            shape=shape,
                            i_0=i_0,
                        )
                        if xp.any(cond_0_1_2):
                            break_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                break_0,
                                ...,
                                shape=shape,
                            )
                            if xp.all(break_0):
                                break

                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2,
                                ...,
                                shape=shape,
                            )

                        cond_nobreak_0 = utils._apply_where_with_out(
                            xp,
                            cond_nobreak_0,
                            lambda shape, break_0: ~(break_0),
                            cond_nobreak_0,
                            ...,
                            shape=shape,
                            break_0=break_0,
                        )
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros(shape, dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_nobreak_0,
                            lambda shape, x, i_0: utils._cast_bool(
                                xp,
                                (x)
                                == (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                shape,
                                                3301,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (xp.astype(i_0, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        ),
                                    )
                                ),
                            ),
                            cond_0_1_2_0,
                            ...,
                            shape=shape,
                            x=x,
                            i_0=i_0,
                        )
                        if xp.any(cond_0_1_2_0):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda shape, i_0: (
                                    (
                                        utils._index_array(
                                            xp,
                                            utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        3301,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(i_0, xp.uint64))
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            3,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    + (
                                        utils._index_array(
                                            xp,
                                            utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        3301,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(i_0, xp.uint64))
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            3,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                xp.full(
                                                    shape,
                                                    2,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                ),
                                out,
                                ...,
                                shape=shape,
                                i_0=i_0,
                            )
                            break_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                break_0,
                                ...,
                                shape=shape,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_0,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_0,
                                ...,
                                shape=shape,
                            )
                            if xp.all(break_0):
                                break

                        cond_nobreak_0 = utils._apply_where_with_out(
                            xp,
                            cond_nobreak_0,
                            lambda shape, break_0: ~(break_0),
                            cond_nobreak_0,
                            ...,
                            shape=shape,
                            break_0=break_0,
                        )
                        i_0 = utils._apply_where_with_out(
                            xp,
                            cond_nobreak_0,
                            lambda shape, i_0: (
                                (i_0)
                                + (xp.full(shape, 1, dtype=xp.int32, device=device))
                            ),
                            i_0,
                            ...,
                            shape=shape,
                            i_0=i_0,
                        )

                    if xp.all(break_0):
                        break

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                h_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                h_h_0 = [h]
                l_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_l_0 = [l]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, h_h_0, l_l_0, x: cr_erf_accurate(
                        xp, shape, device, h_h_0, l_l_0, x
                    ),
                    ...,
                    shape=shape,
                    h_h_0=h_h_0,
                    l_l_0=l_l_0,
                    x=x,
                )
                h = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, h_h_0: h_h_0[0],
                    h,
                    ...,
                    shape=shape,
                    h_h_0=h_h_0,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, l_l_0: l_l_0[0],
                    l,
                    ...,
                    shape=shape,
                    l_l_0=l_l_0,
                )
                hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                hi_h_0 = [h]
                lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                lo_t_0 = [t]
                utils._apply_where_unit_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, hi_h_0, lo_t_0, h: fast_two_sum(
                        xp,
                        shape,
                        device,
                        hi_h_0,
                        lo_t_0,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        -(h),
                    ),
                    ...,
                    shape=shape,
                    hi_h_0=hi_h_0,
                    lo_t_0=lo_t_0,
                    h=h,
                )
                h = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, hi_h_0: hi_h_0[0],
                    h,
                    ...,
                    shape=shape,
                    hi_h_0=hi_h_0,
                )
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, lo_t_0: lo_t_0[0],
                    t,
                    ...,
                    shape=shape,
                    lo_t_0=lo_t_0,
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, t, l: (t) - (l),
                    l,
                    ...,
                    shape=shape,
                    t=t,
                    l=l,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, h, l: (h) + (l),
                    out,
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: erfc_asympt_accurate(xp, shape, device, x),
            impure,
            ...,
            shape=shape,
            x=x,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure: impure,
            out,
            ...,
            shape=shape,
            impure=impure,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_erfc_accurate\n", end="")
    raise RuntimeError()


def erfc[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded complementary error function for the binary64 format"""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = erfc_impl(xp, shape, device, x)
    return out


def erfc_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    at: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    at = (utils._view_float64_as_uint64(xp, t)) & (
        xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: utils._cast_bool(
                xp,
                (utils._view_float64_as_uint64(xp, t))
                >= (
                    xp.full(shape, 9223372036854775808, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, t))
                    >= (
                        xp.full(
                            shape, 13841659864804550987, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, t: utils._cast_bool(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        >= (
                            xp.full(
                                shape,
                                18442240474082181120,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1_2):
                    cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, t: utils._cast_bool(
                            xp,
                            (utils._view_float64_as_uint64(xp, t))
                            == (
                                xp.full(
                                    shape,
                                    18442240474082181120,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        t=t,
                    )
                    if xp.any(cond_0_1_2_3):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, 2.0, dtype=xp.float64, device=device
                            ),
                            out,
                            ...,
                            shape=shape,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, 2.0, dtype=xp.float64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (
                        xp.full(
                            shape,
                            -9.83909537680414e-17,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    <= (x),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_1_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: utils.mul_add_float64(
                        xp,
                        -(x),
                        xp.full(
                            shape,
                            5.551115123125783e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, at: utils._cast_bool(
                    xp,
                    (at)
                    >= (
                        xp.full(
                            shape, 4628356660214402045, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                at=at,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, at: utils._cast_bool(
                        xp,
                        (at)
                        >= (
                            xp.full(
                                shape,
                                9218868437227405312,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    at=at,
                )
                if xp.any(cond_0_1_2_0):
                    cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, at: utils._cast_bool(
                            xp,
                            (at)
                            == (
                                xp.full(
                                    shape,
                                    9218868437227405312,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        at=at,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, 0.0, dtype=xp.float64, device=device
                            ),
                            out,
                            ...,
                            shape=shape,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    <= (
                        xp.full(
                            shape, 4.91954768840207e-17, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_1_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, x: utils.mul_add_float64(
                        xp,
                        -(x),
                        xp.full(
                            shape,
                            5.551115123125783e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        h_h = [h]
        l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_l = [l]
        impure = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_h, l_l, x: cr_erfc_fast(xp, shape, device, h_h, l_l, x),
            impure,
            ...,
            shape=shape,
            h_h=h_h,
            l_l=l_l,
            x=x,
        )
        h = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h_h: h_h[0], h, ..., shape=shape, h_h=h_h
        )
        l = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, l_l: l_l[0], l, ..., shape=shape, l_l=l_l
        )
        err = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure: impure,
            err,
            ...,
            shape=shape,
            impure=impure,
        )
        left: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        left = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, err: (h) + ((l) - (err)),
            left,
            ...,
            shape=shape,
            h=h,
            l=l,
            err=err,
        )
        right: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        right = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, err: (h) + ((l) + (err)),
            right,
            ...,
            shape=shape,
            h=h,
            l=l,
            err=err,
        )
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, left, right: utils._cast_bool(xp, (left) == (right)),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            left=left,
            right=right,
        )
        if xp.any(cond_0_1_2_3_4):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, left: left,
                out,
                ...,
                shape=shape,
                left=left,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: cr_erfc_accurate(xp, shape, device, x),
            impure_0,
            ...,
            shape=shape,
            x=x,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0: impure_0,
            out,
            ...,
            shape=shape,
            impure_0=impure_0,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_erfc\n", end="")
    raise RuntimeError()
