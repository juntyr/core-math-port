# Correctly-rounded atanpi of binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/21307d6af7cd3666b0defcd5812e93d165011bc5/src/binary64/atanpi/atanpi.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

A: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[129], typing.Literal[2]], utils.Device, utils.float64
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0, dtype=xp.float64, device=device),
                    xp.full((), 0, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.012272462379566276, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000003555765684818314,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.024548622108925444, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000005834854161337051,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03683218099484564, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000021067819371007694,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.049126849769467254, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009075861541377107,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.061436352581593766, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000017816411675633553,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.07376443152244928, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005278932630666519,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0861148511976279, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000015678193105312258,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09849140335716425, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005259051390942549,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11089791159591303, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004337394303627698,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.12333823613673868, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000018297202500785388,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13581627870938773, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000034130533520298278,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14833598753834742, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000039912431039375455,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16090136245348916, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001085108372224721,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17351646013785577, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005445710695806514,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.18618539952758373, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000033242042151979862,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.198912367379658, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000000807240081828309,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.21170162402398335, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005036514114884015,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2245575093171293, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000008524537892459856,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.23748444881607017, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012885716860577882,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.25048696019130545, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000883555859166591,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.263569659899918, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009610855418635516,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2767372701404143, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011577675320243282,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.2899946261126061, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000008101130151610375,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3033466836073424, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000011691177889169384,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3167985269526038, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000001285806508222281,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3303553773443339, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000021827616435782727,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3440226015924263, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010384601646900657,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3578057213145241, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009056713942825596,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.37171042261274345, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002354338854400786,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.38574256627112125, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000008757134942172942,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3999081985145372, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001485057909629851,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.41421356237309503, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000012247952842778023,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4286651096994995, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000009563183748944196,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.44326951389086433, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000002895975402054566,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4580336833706724, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000010789951953407575,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.4729647758913199, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001423462408803522,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.48807021372286286, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000018748963792094843,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5033576997992942, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000023181776247031463,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5188352348999757, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000017981389592709095,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5345111359507917, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000040932084625426755,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5503940555372641, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002781630117382078,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.566493002730344, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000442039855975346,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5828173653349761, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014827496899423528,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5993769336819238, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002175212986778241,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6161819260948661, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003557374281725727,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6332430161775692, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003279927931291694,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6505713620801533, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000014944554437080147,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6681786379192989, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002837423353933172,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6860770675448629, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003709036277500186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7042794608650442, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011726428260896895,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7227992529642059, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003057415347618549,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7416505462720354, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002982922573366765,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7608481560702512, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000031210538940343614,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7804076596539437, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000012693028137126565,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8003454494993201, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000018667355083286445,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8206787908286604, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000013697615920272132,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8414258840072548, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000013781600473511285,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8626059322567399, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011431434768209771,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8842392152253499, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000023060634500897344,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9063471690191471, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011839022437919416,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9289524733703675, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000040486446058344625,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9520791467009253, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000022825930096084175,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9757526499323765, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000022758940764856317,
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
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0248498941502273, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000005192502513549596,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0503328462398598, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003397402228340294,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.076481336415266, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003330404344066333,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1033299757334756, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000395499878138913,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1309156874988273, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000003997022789196374,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1592779073334347, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011986546386526189,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1884588042829662, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000042345963685969836,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2185035255879764, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000855006801533348,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2494604681335788, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002439868444909347,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2813815800365544, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000004140089560728253,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.31432269635108, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002720740369445052,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3483439134867201, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001392875322075665,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3835100076528737, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000003258872748382433,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4198909034940925, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002421912180525479,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.4575622000871054, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000011018931582399467,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.496605762665489, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000021526140115556586,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5371103898618819, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000028751398359022675,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5791725679602089, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000028596003249434097,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6228973256934547, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000028067634844374685,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.668399205583507, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006289659338573465,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7158033707956641, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002015230798772186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.7652468700941915, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000014024935317617867,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8168800878924023, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003981317068068186,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8708684117893895, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000065460218324344,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.9273941566300643, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000016589883917528817,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.986658792343365, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009623226887484272,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.04888553303075, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000013947227916996688,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.1143223575486405, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000015098616889246607,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.183245547884152, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000009178521891131575,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.2559638519291587, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010580493190911606,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.3328234031013504, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000031332035083654735,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.414213562373095, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001836025624937195,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.5005738909942568, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000002207868765763124,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.5924025177380727, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000002172588189518176,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.690266237279613, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000023386835224767844,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.7948127724904768, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000002637365777071167,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.9067857616655353, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000001850484486824546,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.027043204317774, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000046444931832965504,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.1565803339407887, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000044892674471274045,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.2965582089383205, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000080329653691558,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.448339762033024, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000002650011172948169,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.6135356813074284, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000014498116294014568,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.794063400088301, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000062559686487820676,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.9922237837700845, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000025219389745244403,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.2108020335028, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000020627827669039212,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.453202224414411, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000010293977616949511,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.723629327882301, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000029204606579431894,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.027339492125848, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000011242200673498819,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.370990435003729, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003684977524078479,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.76314200511881, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006917964102580692,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.214987771089038, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000003640640587118668,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.7414524054149885, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000040170380453361145,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.362887641324245, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000007368009079543718,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.107785803676908, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000609083500396278,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 9.017302360424734, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000004926430357629524,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 10.15317038760886, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.000000000000000005151761162135913,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 11.612398861435247, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000005516144024233879,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 13.556669242352426, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000016893253257870288,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 16.27700795993541, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.000000000000000006325118845392731,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 20.355467624987188, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.00000000000000000005728461403643232,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 27.150170665699697, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.00000000000000000009090111443989645,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 40.7354838720833, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        -0.0000000000000000010077222670348913,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 81.48324020654617, dtype=xp.float64, device=device),
                    xp.full(
                        (),
                        0.0000000000000000001277782632177919,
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
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)
c: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[31], typing.Literal[3]], utils.Device, utils.uint16
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 419, dtype=xp.uint16, device=device),
                    xp.full((), 81, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 500, dtype=xp.uint16, device=device),
                    xp.full((), 81, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 582, dtype=xp.uint16, device=device),
                    xp.full((), 163, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 745, dtype=xp.uint16, device=device),
                    xp.full((), 163, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 908, dtype=xp.uint16, device=device),
                    xp.full((), 326, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1234, dtype=xp.uint16, device=device),
                    xp.full((), 326, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1559, dtype=xp.uint16, device=device),
                    xp.full((), 651, dtype=xp.uint16, device=device),
                    xp.full((), 0, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2210, dtype=xp.uint16, device=device),
                    xp.full((), 650, dtype=xp.uint16, device=device),
                    xp.full((), 1, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2860, dtype=xp.uint16, device=device),
                    xp.full((), 1299, dtype=xp.uint16, device=device),
                    xp.full((), 3, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4156, dtype=xp.uint16, device=device),
                    xp.full((), 1293, dtype=xp.uint16, device=device),
                    xp.full((), 4, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5444, dtype=xp.uint16, device=device),
                    xp.full((), 2569, dtype=xp.uint16, device=device),
                    xp.full((), 24, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7989, dtype=xp.uint16, device=device),
                    xp.full((), 2520, dtype=xp.uint16, device=device),
                    xp.full((), 32, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 10476, dtype=xp.uint16, device=device),
                    xp.full((), 4917, dtype=xp.uint16, device=device),
                    xp.full((), 168, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 15224, dtype=xp.uint16, device=device),
                    xp.full((), 4576, dtype=xp.uint16, device=device),
                    xp.full((), 200, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 19601, dtype=xp.uint16, device=device),
                    xp.full((), 8341, dtype=xp.uint16, device=device),
                    xp.full((), 838, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 27105, dtype=xp.uint16, device=device),
                    xp.full((), 6648, dtype=xp.uint16, device=device),
                    xp.full((), 731, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 33036, dtype=xp.uint16, device=device),
                    xp.full((), 10210, dtype=xp.uint16, device=device),
                    xp.full((), 1998, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 41266, dtype=xp.uint16, device=device),
                    xp.full((), 6292, dtype=xp.uint16, device=device),
                    xp.full((), 1117, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 46469, dtype=xp.uint16, device=device),
                    xp.full((), 7926, dtype=xp.uint16, device=device),
                    xp.full((), 2048, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 52375, dtype=xp.uint16, device=device),
                    xp.full((), 4038, dtype=xp.uint16, device=device),
                    xp.full((), 849, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 55587, dtype=xp.uint16, device=device),
                    xp.full((), 4591, dtype=xp.uint16, device=device),
                    xp.full((), 1291, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 58906, dtype=xp.uint16, device=device),
                    xp.full((), 2172, dtype=xp.uint16, device=device),
                    xp.full((), 479, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 60612, dtype=xp.uint16, device=device),
                    xp.full((), 2390, dtype=xp.uint16, device=device),
                    xp.full((), 688, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 62325, dtype=xp.uint16, device=device),
                    xp.full((), 1107, dtype=xp.uint16, device=device),
                    xp.full((), 247, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 63192, dtype=xp.uint16, device=device),
                    xp.full((), 1207, dtype=xp.uint16, device=device),
                    xp.full((), 349, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 64056, dtype=xp.uint16, device=device),
                    xp.full((), 556, dtype=xp.uint16, device=device),
                    xp.full((), 124, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 64491, dtype=xp.uint16, device=device),
                    xp.full((), 605, dtype=xp.uint16, device=device),
                    xp.full((), 175, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 64923, dtype=xp.uint16, device=device),
                    xp.full((), 278, dtype=xp.uint16, device=device),
                    xp.full((), 62, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 65141, dtype=xp.uint16, device=device),
                    xp.full((), 303, dtype=xp.uint16, device=device),
                    xp.full((), 88, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 65358, dtype=xp.uint16, device=device),
                    xp.full((), 139, dtype=xp.uint16, device=device),
                    xp.full((), 31, dtype=xp.uint16, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 65467, dtype=xp.uint16, device=device),
                    xp.full((), 151, dtype=xp.uint16, device=device),
                    xp.full((), 44, dtype=xp.uint16, device=device),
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


def adddd[Shape: tuple[int, ...], Device: utils.Device](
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
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = (xh) + (ch)
    d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    d = (s) - (xh)
    l[0] = (((ch) - (d)) + ((xh) + ((d) - (s)))) + ((xl) + (cl))
    if True:  # scope
        out = s
        return out

    return out


def muldd_acc[Shape: tuple[int, ...], Device: utils.Device](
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
    ahlh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    alhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    alhh = (cl) * (xh)
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhl = utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp = fasttwosum(xp, device, ahhh, ahhl, l)
        if True:  # scope
            out = tmp
            return out

    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c_0: utils.ShapedArray[tuple[int, typing.Literal[2]], Device, utils.float64],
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
    ch = (
        utils._index_flat(xp, utils._index_flat(xp, c_0, xp.astype(i, xp.uint64)), 0)
    ) + (l[0])
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = (
        (
            (
                utils._index_flat(
                    xp, utils._index_flat(xp, c_0, xp.astype(i, xp.uint64)), 0
                )
            )
            - (ch)
        )
        + (l[0])
    ) + (utils._index_flat(xp, utils._index_flat(xp, c_0, xp.astype(i, xp.uint64)), 1))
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
                    tmp_0 = muldd_acc(xp, device, xh, xl, ch, cl, l_cl)
                    cl = l_cl[0]

                ch = tmp_0

            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            th = (ch) + (
                utils._index_flat(
                    xp, utils._index_flat(xp, c_0, xp.astype(i, xp.uint64)), 0
                )
            )
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tl = (
                (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c_0, xp.astype(i, xp.uint64)), 0
                    )
                )
                - (th)
            ) + (ch)
            ch = th
            cl = (cl) + (
                (tl)
                + (
                    utils._index_flat(
                        xp, utils._index_flat(xp, c_0, xp.astype(i, xp.uint64)), 1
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


def atanpi_asympt[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    m: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = xp.copysign(xp.full((), 0.5, dtype=xp.float64, device=device), x)
    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    yh = (xp.full((), 1, dtype=xp.float64, device=device)) / (x)
    yl = (yh) * (
        utils.mul_add_float64(
            xp, yh, -(x), xp.full((), 1, dtype=xp.float64, device=device)
        )
    )
    if True:  # scope
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_l = [l]
            tmp = muldd_acc(
                xp,
                device,
                yh,
                yl,
                xp.full((), 0.3183098861837907, dtype=xp.float64, device=device),
                xp.full(
                    (),
                    -0.000000000000000019678676675182486,
                    dtype=xp.float64,
                    device=device,
                ),
                l_l,
            )
            l = l_l[0]

        m = tmp

    m = -(m)
    l = utils.mul_add_float64(
        xp,
        (xp.full((), 0.1061032953945969, dtype=xp.float64, device=device)) * (yh),
        (yh) * (yh),
        -(l),
    )
    if True:  # scope
        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_m: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_m = [m]
            tmp_0 = fasttwosum(xp, device, h, m, e_m)
            m = e_m[0]

        h = tmp_0

    if True:  # scope
        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            e_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_l = [l]
            tmp_0_1 = fasttwosum(xp, device, m, l, e_l)
            l = e_l[0]

        m = tmp_0_1

    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp,
            (xp.abs(m))
            == (
                xp.full(
                    (),
                    0.000000000000000027755575615628914,
                    dtype=xp.float64,
                    device=device,
                )
            ),
        )
        if xp.any(cond):
            m = utils._apply_where_with_out(
                xp,
                cond,
                lambda m, l: xp.where(
                    utils._cast_bool(
                        xp,
                        ((m) * (l)) > (xp.full((), 0, dtype=xp.float64, device=device)),
                    ),
                    xp.copysign(
                        xp.full(
                            (),
                            0.00000000000000002775557561562892,
                            dtype=xp.float64,
                            device=device,
                        ),
                        m,
                    ),
                    xp.copysign(
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                        m,
                    ),
                ),
                m,
                ...,
                m=m,
                l=l,
            )

    if True:  # scope
        out = (h) + (m)
        return out

    return out


def atanpi_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (x) * (xp.full((), 0.3183098861837907, dtype=xp.float64, device=device))
    l = utils.mul_add_float64(
        xp, x, xp.full((), 0.3183098861837907, dtype=xp.float64, device=device), -(h)
    )
    l = utils.mul_add_float64(
        xp,
        x,
        xp.full(
            (), -0.000000000000000019678676675182486, dtype=xp.float64, device=device
        ),
        l,
    )
    l = utils.mul_add_float64(
        xp,
        (xp.full((), -0.1061032953945969, dtype=xp.float64, device=device)) * (x),
        (x) * (x),
        l,
    )
    exceptions: utils.ShapedArray[
        tuple[typing.Literal[20], typing.Literal[3]], Device, utils.float64
    ]
    exceptions = xp.stack(
        [
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000011689184208759033,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000003720782895071451,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000022149953392584697,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000008926921236012129, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000028415272826066846,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000016810626343432532,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000014859781196792462,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000047300152614670414,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000000075708815830904515,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000058730630786881445,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000018694540401274465,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000002142600806571775,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000008952374883626384,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000002849629430281741,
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
                        0.000000000000026685471718762544,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000849424946556007,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000019873923511292062,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000009565383680045377,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000003044756190499533,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000000000011350612558252256,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000022716469014431327,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000007230876666481243,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000026049455100942352,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000047608439110499035,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000015154236834650876,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000022336116981936839,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000015414322806921973,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004906531338271542,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000034939068914619905,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000000000029191734830542063,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000009292017791417242,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000000005937977295092492,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000003533729722541241,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000011248211057863806,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000000000000000006310887241768095,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000003819086116259929,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000001215652866992793,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000000001413883415963785,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000009156915129784879, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.00000000029147366127564557,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.0000000000000000000000000000000000000000035471463479519474,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000001511304118367555,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000004810630419066706,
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
                        0.00000000000000007495869043776589,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000000023860092221731257,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.0000000000000000000000000000000015407439555097885,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.000000000000019869959626290963,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000000006324804587121192,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000010021481231773127,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.00000000008356867584422933,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.000000000026600735696506734,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000003532817809825381,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (),
                        0.0000000000000005521650428282695,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        0.00000000000000017575959193733438,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.000000000000000000000000000000000000000000000000491192238964247,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full(
                        (), 0.0000000000284462715076465, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (),
                        0.000000000009054729445952164,
                        dtype=xp.float64,
                        device=device,
                    ),
                    xp.full(
                        (),
                        -0.00000000000000000000000000000000000000000006977985834809487,
                        dtype=xp.float64,
                        device=device,
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    if True:  # scope
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = xp.full((), 0, dtype=xp.int32, device=device)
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
                        xp, (i) >= (xp.full((), 20, dtype=xp.int32, device=device))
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
                    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0 = utils._cast_bool(
                        xp,
                        (xp.abs(x))
                        == (
                            utils._index_flat(
                                xp,
                                utils._index_flat(
                                    xp, exceptions, xp.astype(i, xp.uint64)
                                ),
                                0,
                            )
                        ),
                    )
                    if xp.any(cond_0):
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda exceptions, i, x: (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp, exceptions, xp.astype(i, xp.uint64)
                                        ),
                                        1,
                                    )
                                )
                                * (
                                    xp.copysign(
                                        xp.full((), 1, dtype=xp.float64, device=device),
                                        x,
                                    )
                                )
                            ),
                            h,
                            ...,
                            exceptions=exceptions,
                            i=i,
                            x=x,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda exceptions, i, x: (
                                (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp, exceptions, xp.astype(i, xp.uint64)
                                        ),
                                        2,
                                    )
                                )
                                * (
                                    xp.copysign(
                                        xp.full((), 1, dtype=xp.float64, device=device),
                                        x,
                                    )
                                )
                            ),
                            l,
                            ...,
                            exceptions=exceptions,
                            i=i,
                            x=x,
                        )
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

                i = (i) + (xp.full((), 1, dtype=xp.int32, device=device))
                if xp.all(r_break):
                    break

    if True:  # scope
        out = (h) + (l)
        return out

    return out


def as_atan_refine2[Shape: tuple[int, ...], Device: utils.Device](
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
                    (xp.abs(x))
                    > (xp.full((), 1826816, dtype=xp.float64, device=device)),
                ),
                cond_0,
                ...,
                x=x,
            )
            if xp.any(cond_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: atanpi_asympt(xp, device, x),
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

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: utils._cast_bool(
                    xp,
                    (xp.abs(x))
                    < (
                        xp.full(
                            (),
                            0.000000013242242857813835,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0,
                ...,
                x=x,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: atanpi_tiny(xp, device, x),
                        tmp_0,
                        ...,
                        x=x,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_0, lambda tmp_0: tmp_0, out, ..., tmp_0=tmp_0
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

        exceptions: utils.ShapedArray[
            tuple[typing.Literal[56], typing.Literal[3]], Device, utils.float64
        ]
        exceptions = xp.stack(
            [
                xp.stack(
                    [
                        xp.full((), 4.34609210855004, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4280124558427595, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000024900057653617334,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 98.58986744331096, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4967714839354969, dtype=xp.float64, device=device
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
                            (), 0.01723443373318647, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0054853475866495525, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000000030232620942848786,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.0092446982473331, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0029425950197384323, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000000015824452550774344,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.006760336691985702, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.002151849222009367, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000000039903885372530307,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.3330933198734586, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1023476186079835, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000010250872960118013,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.17170087922733934, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.05412630294955446, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000003852064233508319,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 18.626215356684042, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.48292704243799284, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000004575359812471606,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 16.982392465741256, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4812780944031147, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000006977578845604215,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 13.714190668098334, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.47683074818850746, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000000000000000000003717980933888046,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 2.680416060023711, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.3863368970269599, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000002192663257175721,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.11735184921280624, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.03718418268553021, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000004154425618389892,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 12.599498051271995, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.47478915259885013, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000023328469869686934,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 9.443868939328663, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4664196791119597, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000020455216050779774,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.05316112472139383, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.01690579768975447, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000000018909956627339662,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.007216115741462211, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00229692111223221, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000000005102619958473289,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 0.216238087437331, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.0677870326887081, dtype=xp.float64, device=device
                        ),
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
                        xp.full(
                            (), 140.01383426438878, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4977266212609773, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 122.18140409152197, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4973948344978761, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000027755575615628907,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.029478709449977904, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.009380648035994347, dtype=xp.float64, device=device
                        ),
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
                        xp.full(
                            (), 0.007933501649775488, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0025252590277562823, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000021684043449710084,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.00004798644779172346, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.000015274560723223668, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000000000020195510213025996,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 3830.8141913555282, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4999169080349363, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000027755575615628907,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.0007075428590860304, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00022521784936321287, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000000001512071814357508,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (),
                            0.0000006169739742478152,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.00000019638891552115813,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000000000004018490238697196,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.002523987327240911, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0008034084128252969, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000000011728593519130827,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1119512.253991032, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999997156709227, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000036330748629590744,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (),
                            0.0000014715067962019571,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.00000046839516081738135,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000000000004746471498828933,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 543.2619961045964, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.49941407731636384, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000057074548426871174,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 163.3873178688577, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.49805183219948573, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 5545.930837159148, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999426047868103, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000003880020854296068,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 5803.493097198615, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999451520183272, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000007040064140905178,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.0001850991105536073, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00005891887614015306, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000000005821013546311955,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 357552.0267561428, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999991097522532, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000009273785136530326,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 211505.91089306335, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4999984950307779, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000015350805595534288,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1310898.715955386, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999997571819376, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000004104492210467744,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 1211256.418687563, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999997372068529, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000004754587340277564,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (),
                            0.0000016531651081634062,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.0000005262187974220284,
                            dtype=xp.float64,
                            device=device,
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
                            (), 0.0007069118709656345, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00022501699970688542, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000000022344806564822953,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 12988.338027521424, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4999754926392522, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 804544.5182611981, dtype=xp.float64, device=device),
                        xp.full((), 0.499999604360133, dtype=xp.float64, device=device),
                        xp.full(
                            (),
                            0.000000000000000000000000000000004094893473173505,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (),
                            0.0000001485270742821869,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.000000047277636109973985,
                            dtype=xp.float64,
                            device=device,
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
                        xp.full((), 379848.3984501077, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999991620080867, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000025878788124341888,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (),
                            0.000000013943981175847077,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.000000004438507061032802,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000041359030627651375,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 858.6836446718, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.49962930498995933, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 3951.0699949946984, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.49991943704368935, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000007100257598153397,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 676849.1031326832, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4999995297180942, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000027755575615628904,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (),
                            0.00000013236473677652654,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.00000004213300429808333,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(
                            (),
                            0.0000000000000000000000000000000000000006674589658874046,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 372.13537908427224, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.49914464160651106, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000003237626721629007,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.00005954313520789209, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00001895316856865143, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000000000000000000000000016857688222443574,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1624568.5998880097, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.49999980406497685, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 660474.558220786, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.49999951805882265, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.000000000000000027755575615628904,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 1751931.2714366624, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.4999998183091475, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000000000000000000000027616955867342573,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), 0.00042570773897332296, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00013550697375431335, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.0000000000000000000000000000000000005661181371587174,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 9470.812243676157, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.49996639043444097, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            0.00000000000000002775557561562891,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full((), 639.1383573528398, dtype=xp.float64, device=device),
                        xp.full(
                            (), 0.4995019707035541, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000000000000000000001375397378834693,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
            ],
            axis=0,
        )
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
                        cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda i: utils._cast_bool(
                                xp,
                                (i) >= (xp.full((), 56, dtype=xp.int32, device=device)),
                            ),
                            cond_0_0_1,
                            ...,
                            i=i,
                        )
                        if xp.any(cond_0_0_1):
                            if True:  # scope
                                r_break = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_break,
                                    ...,
                                )
                                if xp.all(r_break):
                                    break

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
                            lambda cond, r_break: (cond) & (~(r_break)),
                            cond,
                            ...,
                            cond=cond,
                            r_break=r_break,
                        )

                    if True:  # scope
                        cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond,
                            lambda x, exceptions, i: utils._cast_bool(
                                xp,
                                (xp.abs(x))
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
                            cond_0_0_1_2,
                            ...,
                            x=x,
                            exceptions=exceptions,
                            i=i,
                        )
                        if xp.any(cond_0_0_1_2):
                            h: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            h = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda exceptions, i, x: (
                                    (
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp, exceptions, xp.astype(i, xp.uint64)
                                            ),
                                            1,
                                        )
                                    )
                                    * (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                h,
                                ...,
                                exceptions=exceptions,
                                i=i,
                                x=x,
                            )
                            l: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            l = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda exceptions, i, x: (
                                    (
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp, exceptions, xp.astype(i, xp.uint64)
                                            ),
                                            2,
                                        )
                                    )
                                    * (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                ),
                                l,
                                ...,
                                exceptions=exceptions,
                                i=i,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda h, l: (h) + (l),
                                    out,
                                    ...,
                                    h=h,
                                    l=l,
                                )
                                if True:  # scope
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_0_1_2,
                                        lambda: xp.full(
                                            (), True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_0_1_2,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_0_1_2,
                                        ...,
                                    )
                                    r_break = utils._apply_where_with_out(
                                        xp,
                                        cond_0_0_1_2,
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

        ch: utils.ShapedArray[
            tuple[typing.Literal[3], typing.Literal[2]], Device, utils.float64
        ]
        ch = xp.stack(
            [
                xp.stack(
                    [
                        xp.full(
                            (), -0.3333333333333333, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.00000000000000001850371707708594,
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
                            -0.000000000000000011102230246265417,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                ),
                xp.stack(
                    [
                        xp.full(
                            (), -0.14285714285714285, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000007930161522310759,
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
                xp.full((), 0.1111111111111111, dtype=xp.float64, device=device),
                xp.full((), -0.09090909090907358, dtype=xp.float64, device=device),
                xp.full((), 0.07692307637971313, dtype=xp.float64, device=device),
                xp.full((), -0.06665779689246536, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        phi: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        phi = utils._apply_where_with_out(
            xp,
            cond,
            lambda a: (
                (
                    (xp.abs(a))
                    * (xp.full((), 81.48733086305042, dtype=xp.float64, device=device))
                )
                + (xp.full((), 256.5, dtype=xp.float64, device=device))
            ),
            phi,
            ...,
            a=a,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda phi: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, phi))
                    >> (xp.full((), 44, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 255, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            i_0,
            ...,
            phi=phi,
        )
        h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        hl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i_0: utils._cast_bool(
                    xp, (i_0) == (xp.full((), 128, dtype=xp.int64, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                i_0=i_0,
            )
            if True:  # scope
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3: cond_0_0_1_2_3,
                    cond_0_1,
                    ...,
                    cond_0_0_1_2_3=cond_0_0_1_2_3,
                )
                if xp.any(cond_0_1):
                    h_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda x: (
                            (xp.full((), -1, dtype=xp.float64, device=device)) / (x)
                        ),
                        h_0,
                        ...,
                        x=x,
                    )
                    hl = utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda h_0, x: (
                            (
                                utils.mul_add_float64(
                                    xp,
                                    h_0,
                                    x,
                                    xp.full((), 1, dtype=xp.float64, device=device),
                                )
                            )
                            * (h_0)
                        ),
                        hl,
                        ...,
                        h_0=h_0,
                        x=x,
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
                    lambda cond_0_0_1_2_3: ~(cond_0_0_1_2_3),
                    cond_0_1_0,
                    ...,
                    cond_0_0_1_2_3=cond_0_0_1_2_3,
                )
                if xp.any(cond_0_1_0):
                    ta: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ta = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda i_0, x: xp.copysign(
                            utils._index_flat(
                                xp,
                                utils._index_flat(
                                    xp,
                                    utils.Constant.eval(xp, device, A),
                                    xp.astype(i_0, xp.uint64),
                                ),
                                0,
                            ),
                            x,
                        ),
                        ta,
                        ...,
                        i_0=i_0,
                        x=x,
                    )
                    zta: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    zta = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda x, ta: (x) * (ta), zta, ..., x=x, ta=ta
                    )
                    ztal: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ztal = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda x, ta, zta: utils.mul_add_float64(xp, x, ta, -(zta)),
                        ztal,
                        ...,
                        x=x,
                        ta=ta,
                        zta=zta,
                    )
                    zmta: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    zmta = utils._apply_where_with_out(
                        xp, cond_0_1_0, lambda x, ta: (x) - (ta), zmta, ..., x=x, ta=ta
                    )
                    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    v = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda zta: (
                            (xp.full((), 1, dtype=xp.float64, device=device)) + (zta)
                        ),
                        v,
                        ...,
                        zta=zta,
                    )
                    d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    d = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda v: (
                            (xp.full((), 1, dtype=xp.float64, device=device)) - (v)
                        ),
                        d,
                        ...,
                        v=v,
                    )
                    ev: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ev = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda d, zta, v, ztal: (
                            (
                                ((d) + (zta))
                                - (
                                    ((d) + (v))
                                    - (xp.full((), 1, dtype=xp.float64, device=device))
                                )
                            )
                            + (ztal)
                        ),
                        ev,
                        ...,
                        d=d,
                        zta=zta,
                        v=v,
                        ztal=ztal,
                    )
                    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda v: (
                            (xp.full((), 1, dtype=xp.float64, device=device)) / (v)
                        ),
                        r,
                        ...,
                        v=v,
                    )
                    rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    rl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda r, v, ev: (
                            (
                                (
                                    utils.mul_add_float64(
                                        xp,
                                        r,
                                        -(v),
                                        xp.full((), 1, dtype=xp.float64, device=device),
                                    )
                                )
                                - ((ev) * (r))
                            )
                            * (r)
                        ),
                        rl,
                        ...,
                        r=r,
                        v=v,
                        ev=ev,
                    )
                    h_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda r, zmta: (r) * (zmta),
                        h_0,
                        ...,
                        r=r,
                        zmta=zmta,
                    )
                    hl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda r, zmta, h_0, rl: (
                            (utils.mul_add_float64(xp, r, zmta, -(h_0)))
                            + ((rl) * (zmta))
                        ),
                        hl,
                        ...,
                        r=r,
                        zmta=zmta,
                        h_0=h_0,
                        rl=rl,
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

        h2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_h2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_h2l = [h2l]
                tmp_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda h_0, hl, l_h2l: muldd_acc(
                        xp, device, h_0, hl, h_0, hl, l_h2l
                    ),
                    tmp_0_1,
                    ...,
                    h_0=h_0,
                    hl=hl,
                    l_h2l=l_h2l,
                )
                h2l = utils._apply_where_with_out(
                    xp, cond, lambda l_h2l: l_h2l[0], h2l, ..., l_h2l=l_h2l
                )

            h2 = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1: tmp_0_1, h2, ..., tmp_0_1=tmp_0_1
            )

        h4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h4 = utils._apply_where_with_out(
            xp, cond, lambda h2: (h2) * (h2), h4, ..., h2=h2
        )
        h3l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_h3l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_h3l = [h3l]
                tmp_0_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda h_0, hl, h2, h2l, l_h3l: muldd_acc(
                        xp, device, h_0, hl, h2, h2l, l_h3l
                    ),
                    tmp_0_0,
                    ...,
                    h_0=h_0,
                    hl=hl,
                    h2=h2,
                    h2l=h2l,
                    l_h3l=l_h3l,
                )
                h3l = utils._apply_where_with_out(
                    xp, cond, lambda l_h3l: l_h3l[0], h3l, ..., l_h3l=l_h3l
                )

            h3 = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0: tmp_0_0, h3, ..., tmp_0_0=tmp_0_0
            )

        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp,
            cond,
            lambda h2, cl, h4: (
                (h2)
                * (
                    (
                        (utils._index_flat(xp, cl, 0))
                        + ((h2) * (utils._index_flat(xp, cl, 1)))
                    )
                    + (
                        (h4)
                        * (
                            (utils._index_flat(xp, cl, 2))
                            + ((h2) * (utils._index_flat(xp, cl, 3)))
                        )
                    )
                )
            ),
            fl,
            ...,
            h2=h2,
            cl=cl,
            h4=h4,
        )
        f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_fl = [fl]
                tmp_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda h2, h2l, ch, l_fl: polydd(
                        xp,
                        device,
                        h2,
                        h2l,
                        xp.full((), 3, dtype=xp.int32, device=device),
                        ch,
                        l_fl,
                    ),
                    tmp_0_1_2,
                    ...,
                    h2=h2,
                    h2l=h2l,
                    ch=ch,
                    l_fl=l_fl,
                )
                fl = utils._apply_where_with_out(
                    xp, cond, lambda l_fl: l_fl[0], fl, ..., l_fl=l_fl
                )

            f = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1_2: tmp_0_1_2, f, ..., tmp_0_1_2=tmp_0_1_2
            )

        if True:  # scope
            tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_fl_0 = [fl]
                tmp_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda h3, h3l, f, fl, l_fl_0: muldd_acc(
                        xp, device, h3, h3l, f, fl, l_fl_0
                    ),
                    tmp_0_0_1,
                    ...,
                    h3=h3,
                    h3l=h3l,
                    f=f,
                    fl=fl,
                    l_fl_0=l_fl_0,
                )
                fl = utils._apply_where_with_out(
                    xp, cond, lambda l_fl_0: l_fl_0[0], fl, ..., l_fl_0=l_fl_0
                )

            f = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0_1: tmp_0_0_1, f, ..., tmp_0_0_1=tmp_0_0_1
            )

        ah: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        al: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        at: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i_0: utils._cast_bool(
                    xp, (i_0) == (xp.full((), 0, dtype=xp.int64, device=device))
                ),
                cond_0_0_1_2_3_4,
                ...,
                i_0=i_0,
            )
            if True:  # scope
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2_3_4: cond_0_0_1_2_3_4,
                    cond_0_1_0_1,
                    ...,
                    cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                )
                if xp.any(cond_0_1_0_1):
                    ah = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda h_0: h_0, ah, ..., h_0=h_0
                    )
                    al = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda f: f, al, ..., f=f
                    )
                    at = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda fl: fl, at, ..., fl=fl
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
                    lambda cond_0_0_1_2_3_4: ~(cond_0_0_1_2_3_4),
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                )
                if xp.any(cond_0_1_0_1_2):
                    df: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    df = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda: xp.full((), 0, dtype=xp.float64, device=device),
                        df,
                        ...,
                    )
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda i_0: utils._cast_bool(
                                xp,
                                (i_0)
                                < (xp.full((), 128, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2,
                            ...,
                            i_0=i_0,
                        )
                        if xp.any(cond_0_1_2):
                            df = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2,
                                lambda x, i_0: (
                                    (
                                        xp.copysign(
                                            xp.full(
                                                (), 1, dtype=xp.float64, device=device
                                            ),
                                            x,
                                        )
                                    )
                                    * (
                                        utils._index_flat(
                                            xp,
                                            utils._index_flat(
                                                xp,
                                                utils.Constant.eval(xp, device, A),
                                                xp.astype(i_0, xp.uint64),
                                            ),
                                            1,
                                        )
                                    )
                                ),
                                df,
                                ...,
                                x=x,
                                i_0=i_0,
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

                    id: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    id = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda i_0, x: xp.copysign(xp.astype(i_0, xp.float64), x),
                        id,
                        ...,
                        i_0=i_0,
                        x=x,
                    )
                    ah = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda id: (
                            (
                                xp.full(
                                    (),
                                    0.012271846303085088,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (id)
                        ),
                        ah,
                        ...,
                        id=id,
                    )
                    al = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda id: (
                            (
                                xp.full(
                                    (),
                                    0.0000000000000000421117410793604,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (id)
                        ),
                        al,
                        ...,
                        id=id,
                    )
                    at = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda id: (
                            (
                                xp.full(
                                    (),
                                    -0.00000000000000000000000000000009794523599166037,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (id)
                        ),
                        at,
                        ...,
                        id=id,
                    )
                    if True:  # scope
                        tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_at: list[utils.ShapedArray[Shape, Device, utils.float64]]
                            l_at = [at]
                            tmp_0_1_2_3 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda al, at, df, l_at: adddd(
                                    xp,
                                    device,
                                    al,
                                    at,
                                    df,
                                    xp.full((), 0, dtype=xp.float64, device=device),
                                    l_at,
                                ),
                                tmp_0_1_2_3,
                                ...,
                                al=al,
                                at=at,
                                df=df,
                                l_at=l_at,
                            )
                            at = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda l_at: l_at[0],
                                at,
                                ...,
                                l_at=l_at,
                            )

                        al = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda tmp_0_1_2_3: tmp_0_1_2_3,
                            al,
                            ...,
                            tmp_0_1_2_3=tmp_0_1_2_3,
                        )

                    if True:  # scope
                        tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        if True:  # scope
                            l_at_0: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_at_0 = [at]
                            tmp_0_1_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda al, at, h_0, hl, l_at_0: adddd(
                                    xp, device, al, at, h_0, hl, l_at_0
                                ),
                                tmp_0_1_0,
                                ...,
                                al=al,
                                at=at,
                                h_0=h_0,
                                hl=hl,
                                l_at_0=l_at_0,
                            )
                            at = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda l_at_0: l_at_0[0],
                                at,
                                ...,
                                l_at_0=l_at_0,
                            )

                        al = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda tmp_0_1_0: tmp_0_1_0,
                            al,
                            ...,
                            tmp_0_1_0=tmp_0_1_0,
                        )

                    if True:  # scope
                        tmp_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.float64
                        ] = xp.zeros((), dtype=xp.float64, device=device)
                        if True:  # scope
                            l_at_0_1: list[
                                utils.ShapedArray[Shape, Device, utils.float64]
                            ]
                            l_at_0_1 = [at]
                            tmp_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda al, at, f, fl, l_at_0_1: adddd(
                                    xp, device, al, at, f, fl, l_at_0_1
                                ),
                                tmp_0_1_2_3_4,
                                ...,
                                al=al,
                                at=at,
                                f=f,
                                fl=fl,
                                l_at_0_1=l_at_0_1,
                            )
                            at = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda l_at_0_1: l_at_0_1[0],
                                at,
                                ...,
                                l_at_0_1=l_at_0_1,
                            )

                        al = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                            al,
                            ...,
                            tmp_0_1_2_3_4=tmp_0_1_2_3_4,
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

        v2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_v2: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_v2 = [v2]
                tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ah, al, e_v2: fasttwosum(xp, device, ah, al, e_v2),
                    tmp_0_1_2_3_4_5,
                    ...,
                    ah=ah,
                    al=al,
                    e_v2=e_v2,
                )
                v2 = utils._apply_where_with_out(
                    xp, cond, lambda e_v2: e_v2[0], v2, ..., e_v2=e_v2
                )

            v0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                v0,
                ...,
                tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
            )

        v1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_v2_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_v2_0 = [v2]
                tmp_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda v2, at, e_v2_0: fasttwosum(xp, device, v2, at, e_v2_0),
                    tmp_0_0_1_2,
                    ...,
                    v2=v2,
                    at=at,
                    e_v2_0=e_v2_0,
                )
                v2 = utils._apply_where_with_out(
                    xp, cond, lambda e_v2_0: e_v2_0[0], v2, ..., e_v2_0=e_v2_0
                )

            v1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_0_1_2: tmp_0_0_1_2,
                v1,
                ...,
                tmp_0_0_1_2=tmp_0_0_1_2,
            )

        if True:  # scope
            tmp_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros((), dtype=xp.float64, device=device)
            )
            if True:  # scope
                l_v1: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_v1 = [v1]
                tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda v0, v1, l_v1: muldd_acc(
                        xp,
                        device,
                        v0,
                        v1,
                        xp.full(
                            (), 0.3183098861837907, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000019678676675182486,
                            dtype=xp.float64,
                            device=device,
                        ),
                        l_v1,
                    ),
                    tmp_0_1_2_3_4_5_6,
                    ...,
                    v0=v0,
                    v1=v1,
                    l_v1=l_v1,
                )
                v1 = utils._apply_where_with_out(
                    xp, cond, lambda l_v1: l_v1[0], v1, ..., l_v1=l_v1
                )

            v0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                v0,
                ...,
                tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
            )

        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda v1, v0: (v1) + (v0), out, ..., v1=v1, v0=v0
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


def atanpi_small[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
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
                lambda x: utils._cast_bool(
                    xp, (x) == (xp.full((), 0, dtype=xp.float64, device=device))
                ),
                cond_0,
                ...,
                x=x,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda x: x, out, ..., x=x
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
                lambda x: utils._cast_bool(
                    xp,
                    (xp.abs(x))
                    == (
                        xp.full(
                            (),
                            0.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000030310430961963293,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0,
                ...,
                x=x,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: xp.where(
                            utils._cast_bool(
                                xp,
                                (x) > (xp.full((), 0, dtype=xp.float64, device=device)),
                            ),
                            xp.full(
                                (),
                                0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000964810982968418,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                (),
                                -0.00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000964810982968418,
                                dtype=xp.float64,
                                device=device,
                            ),
                        ),
                        out,
                        ...,
                        x=x,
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

        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(xp, cond, lambda x: x, v, ..., x=x)
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda v: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, v))
                        & (
                            xp.full(
                                (), 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    == (xp.full((), 1577771823877886, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                v=v,
            )
            if xp.any(cond_0_0_1):
                e: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda v: (
                        (utils._view_float64_as_uint64(xp, v))
                        >> (xp.full((), 52, dtype=xp.uint64, device=device))
                    ),
                    e,
                    ...,
                    v=v,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda e: utils._cast_bool(
                            xp,
                            ((e) & (xp.full((), 2047, dtype=xp.uint64, device=device)))
                            > (xp.full((), 2, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        e=e,
                    )
                    if xp.any(cond_0_1):
                        v = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda e: utils._view_uint64_as_float64(
                                xp,
                                (
                                    (
                                        (e)
                                        - (
                                            xp.full(
                                                (), 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                                )
                                | (
                                    xp.full(
                                        (),
                                        3239442990582409,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            v,
                            ...,
                            e=e,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x, v: xp.where(
                                    utils._cast_bool(
                                        xp,
                                        (x)
                                        > (
                                            xp.full(
                                                (), 0, dtype=xp.float64, device=device
                                            )
                                        ),
                                    ),
                                    utils.mul_add_float64(
                                        xp,
                                        xp.full(
                                            (),
                                            0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002409919865102884,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002409919865102884,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        v,
                                    ),
                                    utils.mul_add_float64(
                                        xp,
                                        xp.full(
                                            (),
                                            -0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002409919865102884,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002409919865102884,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        v,
                                    ),
                                ),
                                out,
                                ...,
                                x=x,
                                v=v,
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

        h = utils._apply_where_with_out(
            xp,
            cond,
            lambda x: (
                (x) * (xp.full((), 0.3183098861837907, dtype=xp.float64, device=device))
            ),
            h,
            ...,
            x=x,
        )
        corr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        corr = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, h: utils.mul_add_float64(
                xp,
                (x)
                * (
                    xp.full(
                        (),
                        81129638414606680000000000000000,
                        dtype=xp.float64,
                        device=device,
                    )
                ),
                xp.full((), 0.3183098861837907, dtype=xp.float64, device=device),
                (-(h))
                * (
                    xp.full(
                        (),
                        81129638414606680000000000000000,
                        dtype=xp.float64,
                        device=device,
                    )
                ),
            ),
            corr,
            ...,
            x=x,
            h=h,
        )
        corr = utils._apply_where_with_out(
            xp,
            cond,
            lambda x, corr: utils.mul_add_float64(
                xp,
                (x)
                * (
                    xp.full(
                        (),
                        81129638414606680000000000000000,
                        dtype=xp.float64,
                        device=device,
                    )
                ),
                xp.full(
                    (),
                    -0.000000000000000019678676675182486,
                    dtype=xp.float64,
                    device=device,
                ),
                corr,
            ),
            corr,
            ...,
            x=x,
            corr=corr,
        )
        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        res = utils._apply_where_with_out(
            xp,
            cond,
            lambda corr, h: utils.mul_add_float64(
                xp,
                corr,
                xp.full(
                    (),
                    0.00000000000000000000000000000001232595164407831,
                    dtype=xp.float64,
                    device=device,
                ),
                h,
            ),
            res,
            ...,
            corr=corr,
            h=h,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda res: res, out, ..., res=res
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


def atanpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded atanpi of binary64 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = atanpi_impl(xp, device, x)
    return out


def atanpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
    ch = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), -0.333333333333331, dtype=xp.float64, device=device),
            xp.full((), 0.1999999997326265, dtype=xp.float64, device=device),
            xp.full((), -0.1428473928322857, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    at: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    at = (utils._view_float64_as_uint64(xp, t)) & (
        xp.full((), 9223372036854775807, dtype=xp.uint64, device=device)
    )
    i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i = xp.astype(
        ((at) >> (xp.full((), 51, dtype=xp.uint64, device=device)))
        - (xp.full((), 2030, dtype=xp.uint64, device=device)),
        xp.int64,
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
                lambda at: utils._cast_bool(
                    xp,
                    (at)
                    < (
                        xp.full((), 4574286974200198698, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0,
                ...,
                at=at,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda at: utils._cast_bool(
                            xp,
                            (at)
                            < (
                                xp.full(
                                    (),
                                    4363988038922010624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1,
                        ...,
                        at=at,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            tmp: utils.ShapedArray[Shape, Device, utils.float64] = (
                                xp.zeros((), dtype=xp.float64, device=device)
                            )
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: atanpi_small(xp, device, x),
                                tmp,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1, lambda tmp: tmp, out, ..., tmp=tmp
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

                ch2: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
                ch2 = xp.stack(
                    [
                        xp.full(
                            (), -0.3333333333333333, dtype=xp.float64, device=device
                        ),
                        xp.full((), 0.199999999999994, dtype=xp.float64, device=device),
                        xp.full(
                            (), -0.1428571424743179, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.11110113960028833, dtype=xp.float64, device=device
                        ),
                    ],
                    axis=0,
                )
                x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x2 = utils._apply_where_with_out(
                    xp, cond_0, lambda x: (x) * (x), x2, ..., x=x
                )
                x3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x3 = utils._apply_where_with_out(
                    xp, cond_0, lambda x, x2: (x) * (x2), x3, ..., x=x, x2=x2
                )
                x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x4 = utils._apply_where_with_out(
                    xp, cond_0, lambda x2: (x2) * (x2), x4, ..., x2=x2
                )
                f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x3, ch2, x2, x4: (
                        (x3)
                        * (
                            (
                                (utils._index_flat(xp, ch2, 0))
                                + ((x2) * (utils._index_flat(xp, ch2, 1)))
                            )
                            + (
                                (x4)
                                * (
                                    (utils._index_flat(xp, ch2, 2))
                                    + ((x2) * (utils._index_flat(xp, ch2, 3)))
                                )
                            )
                        )
                    ),
                    f,
                    ...,
                    x3=x3,
                    ch2=ch2,
                    x2=x2,
                    x4=x4,
                )
                h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                if True:  # scope
                    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        l_l = [l]
                        tmp_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda x, f, l_l: muldd_acc(
                                xp,
                                device,
                                x,
                                f,
                                xp.full(
                                    (),
                                    0.3183098861837907,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    (),
                                    -0.000000000000000019678676675182486,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                l_l,
                            ),
                            tmp_0,
                            ...,
                            x=x,
                            f=f,
                            l_l=l_l,
                        )
                        l = utils._apply_where_with_out(
                            xp, cond_0, lambda l_l: l_l[0], l, ..., l_l=l_l
                        )

                    h = utils._apply_where_with_out(
                        xp, cond_0, lambda tmp_0: tmp_0, h, ..., tmp_0=tmp_0
                    )

                ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda h, x, l: (
                        (h)
                        + (
                            utils.mul_add_float64(
                                xp,
                                xp.full(
                                    (),
                                    0.000000000000000000005254251250936832,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                                l,
                            )
                        )
                    ),
                    ub,
                    ...,
                    h=h,
                    x=x,
                    l=l,
                )
                lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                lb = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda h, x, l: (
                        (h)
                        + (
                            utils.mul_add_float64(
                                xp,
                                xp.full(
                                    (),
                                    -0.000000000000000000005254251250936832,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                                l,
                            )
                        )
                    ),
                    lb,
                    ...,
                    h=h,
                    x=x,
                    l=l,
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ub, lb: utils._cast_bool(xp, (ub) == (lb)),
                        cond_0_1_0,
                        ...,
                        ub=ub,
                        lb=lb,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda ub: ub, out, ..., ub=ub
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

                ub = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda f, x: (
                        (
                            (f)
                            + (
                                (f)
                                * (
                                    xp.full(
                                        (),
                                        0.0000000000000009992007221626409,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (x)
                    ),
                    ub,
                    ...,
                    f=f,
                    x=x,
                )
                if True:  # scope
                    tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x, ub: as_atan_refine2(xp, device, x, ub),
                        tmp_0_0,
                        ...,
                        x=x,
                        ub=ub,
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda tmp_0_0: tmp_0_0,
                            out,
                            ...,
                            tmp_0_0=tmp_0_0,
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

        h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ah: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        al: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda at: utils._cast_bool(
                    xp,
                    (at)
                    > (
                        xp.full((), 4639515589252649013, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0,
                ...,
                at=at,
            )
            if True:  # scope
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_0_1,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0_1):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda at: utils._cast_bool(
                                xp,
                                (at)
                                >= (
                                    xp.full(
                                        (),
                                        4847103760562505859,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            at=at,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda at: utils._cast_bool(
                                        xp,
                                        (at)
                                        >= (
                                            xp.full(
                                                (),
                                                9218868437227405312,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3,
                                    ...,
                                    at=at,
                                )
                                if xp.any(cond_0_1_2_3):
                                    if True:  # scope
                                        cond_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda at: utils._cast_bool(
                                                xp,
                                                (at)
                                                == (
                                                    xp.full(
                                                        (),
                                                        9218868437227405312,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2_3_4,
                                            ...,
                                            at=at,
                                        )
                                        if xp.any(cond_0_1_2_3_4):
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4,
                                                    lambda x: xp.copysign(
                                                        xp.full(
                                                            (),
                                                            0.5,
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

                                        cond_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3,
                                            lambda cond_0_1_2_3, r_return: (
                                                (cond_0_1_2_3) & (~(r_return))
                                            ),
                                            cond_0_1_2_3,
                                            ...,
                                            cond_0_1_2_3=cond_0_1_2_3,
                                            r_return=r_return,
                                        )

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
                                    lambda x: (
                                        (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.5,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                                x,
                                            )
                                        )
                                        - (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.000000000000000013877787807814457,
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

                    h_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda x: (
                            (xp.full((), -1, dtype=xp.float64, device=device)) / (x)
                        ),
                        h_0,
                        ...,
                        x=x,
                    )
                    ah = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda x: xp.copysign(
                            xp.full(
                                (), 1.5707963267948966, dtype=xp.float64, device=device
                            ),
                            x,
                        ),
                        ah,
                        ...,
                        x=x,
                    )
                    al = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda x: xp.copysign(
                            xp.full(
                                (),
                                0.00000000000000006123233995736766,
                                dtype=xp.float64,
                                device=device,
                            ),
                            x,
                        ),
                        al,
                        ...,
                        x=x,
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
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_0_1_2):
                    if True:  # scope
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda at: utils._cast_bool(
                                xp,
                                (at)
                                == (
                                    xp.full(
                                        (),
                                        4607182418800017408,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_0,
                            ...,
                            at=at,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: xp.copysign(
                                        xp.full(
                                            (), 0.25, dtype=xp.float64, device=device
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

                    u: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    u = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda t: (
                            (utils._view_float64_as_uint64(xp, t))
                            & (
                                xp.full(
                                    (), 2251799813685247, dtype=xp.uint64, device=device
                                )
                            )
                        ),
                        u,
                        ...,
                        t=t,
                    )
                    ut: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    ut = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda u: (
                            (u) >> (xp.full((), 35, dtype=xp.uint64, device=device))
                        ),
                        ut,
                        ...,
                        u=u,
                    )
                    ut2: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    ut2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda ut: (
                            ((ut) * (ut))
                            >> (xp.full((), 16, dtype=xp.uint64, device=device))
                        ),
                        ut2,
                        ...,
                        ut=ut,
                    )
                    i = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda i, ut, ut2: xp.astype(
                            (
                                (
                                    (
                                        (
                                            xp.astype(
                                                utils._index_flat(
                                                    xp,
                                                    utils._index_flat(
                                                        xp,
                                                        utils.Constant.eval(
                                                            xp, device, c
                                                        ),
                                                        xp.astype(i, xp.uint64),
                                                    ),
                                                    0,
                                                ),
                                                xp.uint64,
                                            )
                                        )
                                        << (
                                            xp.full(
                                                (), 16, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    + (
                                        (ut)
                                        * (
                                            xp.astype(
                                                utils._index_flat(
                                                    xp,
                                                    utils._index_flat(
                                                        xp,
                                                        utils.Constant.eval(
                                                            xp, device, c
                                                        ),
                                                        xp.astype(i, xp.uint64),
                                                    ),
                                                    1,
                                                ),
                                                xp.uint64,
                                            )
                                        )
                                    )
                                )
                                - (
                                    (ut2)
                                    * (
                                        xp.astype(
                                            utils._index_flat(
                                                xp,
                                                utils._index_flat(
                                                    xp,
                                                    utils.Constant.eval(xp, device, c),
                                                    xp.astype(i, xp.uint64),
                                                ),
                                                2,
                                            ),
                                            xp.uint64,
                                        )
                                    )
                                )
                            )
                            >> (xp.full((), 25, dtype=xp.uint64, device=device)),
                            xp.int64,
                        ),
                        i,
                        ...,
                        i=i,
                        ut=ut,
                        ut2=ut2,
                    )
                    ta: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ta = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda x, i: (
                            (
                                xp.copysign(
                                    xp.full((), 1, dtype=xp.float64, device=device), x
                                )
                            )
                            * (
                                utils._index_flat(
                                    xp,
                                    utils._index_flat(
                                        xp,
                                        utils.Constant.eval(xp, device, A),
                                        xp.astype(i, xp.uint64),
                                    ),
                                    0,
                                )
                            )
                        ),
                        ta,
                        ...,
                        x=x,
                        i=i,
                    )
                    id: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    id = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda x, i: (
                            (
                                xp.copysign(
                                    xp.full((), 1, dtype=xp.float64, device=device), x
                                )
                            )
                            * (xp.astype(i, xp.float64))
                        ),
                        id,
                        ...,
                        x=x,
                        i=i,
                    )
                    al = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda x, i, id: (
                            (
                                (
                                    xp.copysign(
                                        xp.full((), 1, dtype=xp.float64, device=device),
                                        x,
                                    )
                                )
                                * (
                                    utils._index_flat(
                                        xp,
                                        utils._index_flat(
                                            xp,
                                            utils.Constant.eval(xp, device, A),
                                            xp.astype(i, xp.uint64),
                                        ),
                                        1,
                                    )
                                )
                            )
                            + (
                                (
                                    xp.full(
                                        (),
                                        0.000000000000000042111741079360304,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (id)
                            )
                        ),
                        al,
                        ...,
                        x=x,
                        i=i,
                        id=id,
                    )
                    h_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda x, ta: (
                            ((x) - (ta))
                            / (
                                (xp.full((), 1, dtype=xp.float64, device=device))
                                + ((x) * (ta))
                            )
                        ),
                        h_0,
                        ...,
                        x=x,
                        ta=ta,
                    )
                    ah = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda id: (
                            (
                                xp.full(
                                    (),
                                    0.012271846303085088,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (id)
                        ),
                        ah,
                        ...,
                        id=id,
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

        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(
            xp, cond, lambda h_0: (h_0) * (h_0), h2, ..., h_0=h_0
        )
        h4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h4 = utils._apply_where_with_out(
            xp, cond, lambda h2: (h2) * (h2), h4, ..., h2=h2
        )
        f_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        f_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda ch, h2, h4: (
                (
                    (utils._index_flat(xp, ch, 0))
                    + ((h2) * (utils._index_flat(xp, ch, 1)))
                )
                + (
                    (h4)
                    * (
                        (utils._index_flat(xp, ch, 2))
                        + ((h2) * (utils._index_flat(xp, ch, 3)))
                    )
                )
            ),
            f_0,
            ...,
            ch=ch,
            h2=h2,
            h4=h4,
        )
        al = utils._apply_where_with_out(
            xp,
            cond,
            lambda h_0, f_0, al: utils.mul_add_float64(xp, h_0, f_0, al),
            al,
            ...,
            h_0=h_0,
            f_0=f_0,
            al=al,
        )
        e0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda h_0: (
                (h_0)
                * (
                    xp.full(
                        (),
                        0.0000000000000008743006318923108,
                        dtype=xp.float64,
                        device=device,
                    )
                )
            ),
            e0,
            ...,
            h_0=h_0,
        )
        ub0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ub0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda al, e0, ah: ((al) + (e0)) + (ah),
            ub0,
            ...,
            al=al,
            e0=e0,
            ah=ah,
        )
        if True:  # scope
            tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                e_al: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_al = [al]
                tmp_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ah, al, e_al: fasttwosum(xp, device, ah, al, e_al),
                    tmp_0_1,
                    ...,
                    ah=ah,
                    al=al,
                    e_al=e_al,
                )
                al = utils._apply_where_with_out(
                    xp, cond, lambda e_al: e_al[0], al, ..., e_al=e_al
                )

            ah = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1: tmp_0_1, ah, ..., tmp_0_1=tmp_0_1
            )

        if True:  # scope
            tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            if True:  # scope
                l_al: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_al = [al]
                tmp_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ah, al, l_al: muldd_acc(
                        xp,
                        device,
                        ah,
                        al,
                        xp.full(
                            (), 0.3183098861837907, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000000000000000019678676675182486,
                            dtype=xp.float64,
                            device=device,
                        ),
                        l_al,
                    ),
                    tmp_0_0_1,
                    ...,
                    ah=ah,
                    al=al,
                    l_al=l_al,
                )
                al = utils._apply_where_with_out(
                    xp, cond, lambda l_al: l_al[0], al, ..., l_al=l_al
                )

            ah = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0_1: tmp_0_0_1, ah, ..., tmp_0_0_1=tmp_0_0_1
            )

        e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e = utils._apply_where_with_out(
            xp,
            cond,
            lambda h_0: (
                (h_0)
                * (
                    xp.full(
                        (),
                        0.00000000000000027842311789427754,
                        dtype=xp.float64,
                        device=device,
                    )
                )
            ),
            e,
            ...,
            h_0=h_0,
        )
        ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ub_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda al, e, ah: ((al) + (e)) + (ah),
            ub_0,
            ...,
            al=al,
            e=e,
            ah=ah,
        )
        lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        lb_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda al, e, ah: ((al) - (e)) + (ah),
            lb_0,
            ...,
            al=al,
            e=e,
            ah=ah,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub_0, lb_0: utils._cast_bool(xp, (ub_0) == (lb_0)),
                cond_0_0_1,
                ...,
                ub_0=ub_0,
                lb_0=lb_0,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda ub_0: ub_0, out, ..., ub_0=ub_0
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
            tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x, ub0: as_atan_refine2(xp, device, x, ub0),
                tmp_0_1_2,
                ...,
                x=x,
                ub0=ub0,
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
