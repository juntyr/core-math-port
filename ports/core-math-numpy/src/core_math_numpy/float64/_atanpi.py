# Correctly-rounded atanpi of binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/21307d6af7cd3666b0defcd5812e93d165011bc5/src/binary64/atanpi/atanpi.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atanpi"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[20], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(1.1689184208759033e-11),
                numpy.float64(3.720782895071451e-12),
                numpy.float64(-2.2149953392584697e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.926921236012129e-10),
                numpy.float64(2.8415272826066846e-10),
                numpy.float64(-1.6810626343432532e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4859781196792462e-16),
                numpy.float64(4.7300152614670414e-17),
                numpy.float64(-7.5708815830904515e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.8730630786881445e-12),
                numpy.float64(1.8694540401274465e-12),
                numpy.float64(-2.142600806571775e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.952374883626384e-14),
                numpy.float64(2.849629430281741e-14),
                numpy.float64(-3.155443620884047e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6685471718762544e-14),
                numpy.float64(8.49424946556007e-15),
                numpy.float64(-1.9873923511292062e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.565383680045377e-16),
                numpy.float64(3.044756190499533e-16),
                numpy.float64(-1.1350612558252256e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2716469014431327e-13),
                numpy.float64(7.230876666481243e-14),
                numpy.float64(-2.6049455100942352e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.7608439110499035e-12),
                numpy.float64(1.5154236834650876e-12),
                numpy.float64(-2.2336116981936839e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5414322806921973e-11),
                numpy.float64(4.906531338271542e-12),
                numpy.float64(-3.4939068914619905e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.9191734830542063e-16),
                numpy.float64(9.292017791417242e-17),
                numpy.float64(-5.937977295092492e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.533729722541241e-13),
                numpy.float64(1.1248211057863806e-13),
                numpy.float64(6.310887241768095e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.819086116259929e-15),
                numpy.float64(1.215652866992793e-15),
                numpy.float64(-1.413883415963785e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.156915129784879e-10),
                numpy.float64(2.9147366127564557e-10),
                numpy.float64(-3.5471463479519474e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.511304118367555e-11),
                numpy.float64(4.810630419066706e-12),
                numpy.float64(-4.03896783473158e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.495869043776589e-17),
                numpy.float64(2.3860092221731257e-17),
                numpy.float64(1.5407439555097885e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9869959626290963e-14),
                numpy.float64(6.324804587121192e-15),
                numpy.float64(-1.0021481231773127e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.356867584422933e-11),
                numpy.float64(2.6600735696506734e-11),
                numpy.float64(-3.532817809825381e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.521650428282695e-16),
                numpy.float64(1.7575959193733438e-16),
                numpy.float64(-4.91192238964247e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.84462715076465e-11),
                numpy.float64(9.054729445952164e-12),
                numpy.float64(-6.977985834809487e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        20,
        3,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[56], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(4.34609210855004),
                numpy.float64(0.4280124558427595),
                numpy.float64(2.4900057653617334e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(98.58986744331096),
                numpy.float64(0.4967714839354969),
                numpy.float64(-2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.01723443373318647),
                numpy.float64(0.0054853475866495525),
                numpy.float64(3.0232620942848786e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0092446982473331),
                numpy.float64(0.0029425950197384323),
                numpy.float64(1.5824452550774344e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006760336691985702),
                numpy.float64(0.002151849222009367),
                numpy.float64(3.9903885372530307e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.3330933198734586),
                numpy.float64(0.1023476186079835),
                numpy.float64(-1.0250872960118013e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.17170087922733934),
                numpy.float64(0.05412630294955446),
                numpy.float64(3.852064233508319e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(18.626215356684042),
                numpy.float64(0.48292704243799284),
                numpy.float64(4.575359812471606e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(16.982392465741256),
                numpy.float64(0.4812780944031147),
                numpy.float64(-6.977578845604215e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(13.714190668098334),
                numpy.float64(0.47683074818850746),
                numpy.float64(3.717980933888046e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.680416060023711),
                numpy.float64(0.3863368970269599),
                numpy.float64(-2.192663257175721e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.11735184921280624),
                numpy.float64(0.03718418268553021),
                numpy.float64(-4.154425618389892e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(12.599498051271995),
                numpy.float64(0.47478915259885013),
                numpy.float64(-2.3328469869686934e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.443868939328663),
                numpy.float64(0.4664196791119597),
                numpy.float64(-2.0455216050779774e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.05316112472139383),
                numpy.float64(0.01690579768975447),
                numpy.float64(-1.8909956627339662e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.007216115741462211),
                numpy.float64(0.00229692111223221),
                numpy.float64(-5.102619958473289e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.216238087437331),
                numpy.float64(0.0677870326887081),
                numpy.float64(-6.9388939039072276e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(140.01383426438878),
                numpy.float64(0.4977266212609773),
                numpy.float64(2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(122.18140409152197),
                numpy.float64(0.4973948344978761),
                numpy.float64(-2.7755575615628907e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.029478709449977904),
                numpy.float64(0.009380648035994347),
                numpy.float64(8.6736173798840345e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.007933501649775488),
                numpy.float64(0.0025252590277562823),
                numpy.float64(2.1684043449710084e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.798644779172346e-5),
                numpy.float64(1.5274560723223668e-5),
                numpy.float64(-2.0195510213025996e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3830.8141913555282),
                numpy.float64(0.4999169080349363),
                numpy.float64(-2.7755575615628907e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0007075428590860304),
                numpy.float64(0.00022521784936321287),
                numpy.float64(-1.512071814357508e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.169739742478152e-7),
                numpy.float64(1.9638891552115813e-7),
                numpy.float64(-4.018490238697196e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.002523987327240911),
                numpy.float64(0.0008034084128252969),
                numpy.float64(-1.1728593519130827e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1119512.253991032),
                numpy.float64(0.4999997156709227),
                numpy.float64(-3.6330748629590744e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4715067962019571e-6),
                numpy.float64(4.6839516081738135e-7),
                numpy.float64(-4.746471498828933e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(543.2619961045964),
                numpy.float64(0.49941407731636384),
                numpy.float64(-5.7074548426871174e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(163.3873178688577),
                numpy.float64(0.49805183219948573),
                numpy.float64(2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5545.930837159148),
                numpy.float64(0.4999426047868103),
                numpy.float64(-3.880020854296068e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5803.493097198615),
                numpy.float64(0.4999451520183272),
                numpy.float64(-7.040064140905178e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0001850991105536073),
                numpy.float64(5.891887614015306e-5),
                numpy.float64(-5.821013546311955e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(357552.0267561428),
                numpy.float64(0.4999991097522532),
                numpy.float64(-9.273785136530326e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(211505.91089306335),
                numpy.float64(0.4999984950307779),
                numpy.float64(1.5350805595534288e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1310898.715955386),
                numpy.float64(0.4999997571819376),
                numpy.float64(-4.104492210467744e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1211256.418687563),
                numpy.float64(0.4999997372068529),
                numpy.float64(-4.754587340277564e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6531651081634062e-6),
                numpy.float64(5.262187974220284e-7),
                numpy.float64(5.2939559203393765e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0007069118709656345),
                numpy.float64(0.00022501699970688542),
                numpy.float64(2.2344806564822953e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(12988.338027521424),
                numpy.float64(0.4999754926392522),
                numpy.float64(2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(804544.5182611981),
                numpy.float64(0.499999604360133),
                numpy.float64(4.094893473173505e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.485270742821869e-7),
                numpy.float64(4.7277636109973985e-8),
                numpy.float64(3.3087224502121103e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(379848.3984501077),
                numpy.float64(0.4999991620080867),
                numpy.float64(-2.5878788124341888e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3943981175847077e-8),
                numpy.float64(4.438507061032802e-9),
                numpy.float64(4.1359030627651375e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(858.6836446718),
                numpy.float64(0.49962930498995933),
                numpy.float64(2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3951.0699949946984),
                numpy.float64(0.49991943704368935),
                numpy.float64(-7.100257598153397e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(676849.1031326832),
                numpy.float64(0.4999995297180942),
                numpy.float64(-2.7755575615628904e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3236473677652654e-7),
                numpy.float64(4.213300429808333e-8),
                numpy.float64(6.674589658874046e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(372.13537908427224),
                numpy.float64(0.49914464160651106),
                numpy.float64(-3.237626721629007e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.954313520789209e-5),
                numpy.float64(1.895316856865143e-5),
                numpy.float64(-1.6857688222443574e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1624568.5998880097),
                numpy.float64(0.49999980406497685),
                numpy.float64(2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(660474.558220786),
                numpy.float64(0.49999951805882265),
                numpy.float64(2.7755575615628904e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1751931.2714366624),
                numpy.float64(0.4999998183091475),
                numpy.float64(2.7616955867342573e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00042570773897332296),
                numpy.float64(0.00013550697375431335),
                numpy.float64(-5.661181371587174e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9470.812243676157),
                numpy.float64(0.49996639043444097),
                numpy.float64(2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(639.1383573528398),
                numpy.float64(0.4995019707035541),
                numpy.float64(-1.375397378834693e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        56,
        3,
    ),
    dtype=numpy.float64,
)
A: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[129], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(0.012272462379566276), numpy.float64(3.555765684818314e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.024548622108925444), numpy.float64(5.834854161337051e-20)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.03683218099484564), numpy.float64(2.1067819371007694e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.049126849769467254),
                numpy.float64(-9.075861541377107e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.061436352581593766),
                numpy.float64(1.7816411675633553e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.07376443152244928), numpy.float64(-5.278932630666519e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0861148511976279), numpy.float64(-1.5678193105312258e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.09849140335716425), numpy.float64(-5.259051390942549e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.11089791159591303), numpy.float64(4.337394303627698e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.12333823613673868), numpy.float64(1.8297202500785388e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.13581627870938773), numpy.float64(3.4130533520298278e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.14833598753834742),
                numpy.float64(-3.9912431039375455e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.16090136245348916), numpy.float64(-1.085108372224721e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.17351646013785577), numpy.float64(5.445710695806514e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.18618539952758373),
                numpy.float64(-3.3242042151979862e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.198912367379658), numpy.float64(-8.07240081828309e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.21170162402398335), numpy.float64(-5.036514114884015e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2245575093171293), numpy.float64(-8.524537892459856e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.23748444881607017),
                numpy.float64(-1.2885716860577882e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.25048696019130545), numpy.float64(-8.83555859166591e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.263569659899918), numpy.float64(-9.610855418635516e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2767372701404143), numpy.float64(-1.1577675320243282e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2899946261126061), numpy.float64(-8.101130151610375e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3033466836073424), numpy.float64(1.1691177889169384e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3167985269526038), numpy.float64(1.285806508222281e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3303553773443339), numpy.float64(-2.1827616435782727e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3440226015924263), numpy.float64(-1.0384601646900657e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3578057213145241), numpy.float64(-9.056713942825596e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.37171042261274345), numpy.float64(2.354338854400786e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.38574256627112125), numpy.float64(8.757134942172942e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.3999081985145372), numpy.float64(-1.485057909629851e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.41421356237309503),
                numpy.float64(-1.2247952842778023e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4286651096994995), numpy.float64(9.563183748944196e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.44326951389086433), numpy.float64(-2.895975402054566e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4580336833706724), numpy.float64(-1.0789951953407575e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.4729647758913199), numpy.float64(-1.423462408803522e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.48807021372286286),
                numpy.float64(-1.8748963792094843e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5033576997992942), numpy.float64(-2.3181776247031463e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5188352348999757), numpy.float64(1.7981389592709095e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5345111359507917), numpy.float64(4.0932084625426755e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5503940555372641), numpy.float64(2.781630117382078e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.566493002730344), numpy.float64(-4.42039855975346e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5828173653349761), numpy.float64(-1.4827496899423528e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.5993769336819238), numpy.float64(2.175212986778241e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.6161819260948661), numpy.float64(3.557374281725727e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.6332430161775692), numpy.float64(3.279927931291694e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.6505713620801533), numpy.float64(1.4944554437080147e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.6681786379192989), numpy.float64(-2.837423353933172e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.6860770675448629), numpy.float64(-3.709036277500186e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7042794608650442), numpy.float64(-1.1726428260896895e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7227992529642059), numpy.float64(-3.057415347618549e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7416505462720354), numpy.float64(2.982922573366765e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7608481560702512), numpy.float64(-3.1210538940343614e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.7804076596539437), numpy.float64(1.2693028137126565e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8003454494993201), numpy.float64(-1.8667355083286445e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8206787908286604), numpy.float64(1.3697615920272132e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8414258840072548), numpy.float64(-1.3781600473511285e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8626059322567399), numpy.float64(-1.1431434768209771e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.8842392152253499), numpy.float64(2.3060634500897344e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9063471690191471), numpy.float64(-1.1839022437919416e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9289524733703675), numpy.float64(-4.0486446058344625e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9520791467009253), numpy.float64(-2.2825930096084175e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.9757526499323765), numpy.float64(2.2758940764856317e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(1.0248498941502273), numpy.float64(-5.192502513549596e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0503328462398598), numpy.float64(-3.397402228340294e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.076481336415266), numpy.float64(3.330404344066333e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1033299757334756), numpy.float64(-3.95499878138913e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1309156874988273), numpy.float64(3.997022789196374e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1592779073334347), numpy.float64(-1.1986546386526189e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1884588042829662), numpy.float64(-4.2345963685969836e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2185035255879764), numpy.float64(8.55006801533348e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2494604681335788), numpy.float64(2.439868444909347e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2813815800365544), numpy.float64(-4.140089560728253e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.31432269635108), numpy.float64(-2.720740369445052e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3483439134867201), numpy.float64(-1.392875322075665e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3835100076528737), numpy.float64(-3.258872748382433e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4198909034940925), numpy.float64(2.421912180525479e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4575622000871054), numpy.float64(-1.1018931582399467e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.496605762665489), numpy.float64(-2.1526140115556586e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5371103898618819), numpy.float64(-2.8751398359022675e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5791725679602089), numpy.float64(-2.8596003249434097e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6228973256934547), numpy.float64(2.8067634844374685e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.668399205583507), numpy.float64(6.289659338573465e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7158033707956641), numpy.float64(2.015230798772186e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7652468700941915), numpy.float64(-1.4024935317617867e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8168800878924023), numpy.float64(3.981317068068186e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8708684117893895), numpy.float64(-6.5460218324344e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9273941566300643), numpy.float64(1.6589883917528817e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.986658792343365), numpy.float64(-9.623226887484272e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.04888553303075), numpy.float64(-1.3947227916996688e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.1143223575486405), numpy.float64(-1.5098616889246607e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.183245547884152), numpy.float64(-9.178521891131575e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.2559638519291587), numpy.float64(1.0580493190911606e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.3328234031013504), numpy.float64(3.1332035083654735e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.414213562373095), numpy.float64(-1.836025624937195e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.5005738909942568), numpy.float64(-2.207868765763124e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.5924025177380727), numpy.float64(2.172588189518176e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.690266237279613), numpy.float64(2.3386835224767844e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.7948127724904768), numpy.float64(-2.637365777071167e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.9067857616655353), numpy.float64(-1.850484486824546e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.027043204317774), numpy.float64(-4.6444931832965504e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.1565803339407887), numpy.float64(4.4892674471274045e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.2965582089383205), numpy.float64(8.0329653691558e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.448339762033024), numpy.float64(-2.650011172948169e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.6135356813074284), numpy.float64(-1.4498116294014568e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.794063400088301), numpy.float64(6.2559686487820676e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.9922237837700845), numpy.float64(2.5219389745244403e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.2108020335028), numpy.float64(-2.0627827669039212e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.453202224414411), numpy.float64(1.0293977616949511e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.723629327882301), numpy.float64(2.9204606579431894e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.027339492125848), numpy.float64(-1.1242200673498819e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.370990435003729), numpy.float64(3.684977524078479e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.76314200511881), numpy.float64(6.917964102580692e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.214987771089038), numpy.float64(3.640640587118668e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.7414524054149885), numpy.float64(4.0170380453361145e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.362887641324245), numpy.float64(7.368009079543718e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.107785803676908), numpy.float64(6.09083500396278e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.017302360424734), numpy.float64(4.926430357629524e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(10.15317038760886), numpy.float64(-5.151761162135913e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(11.612398861435247), numpy.float64(5.516144024233879e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(13.556669242352426), numpy.float64(-1.6893253257870288e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(16.27700795993541), numpy.float64(6.325118845392731e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(20.355467624987188), numpy.float64(5.728461403643232e-20)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(27.150170665699697), numpy.float64(-9.090111443989645e-20)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(40.7354838720833), numpy.float64(-1.0077222670348913e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(81.48324020654617), numpy.float64(1.277782632177919e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
    ],
    shape=(
        129,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[3], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(-0.3333333333333333), numpy.float64(-1.850371707708594e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2), numpy.float64(-1.1102230246265417e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.14285714285714285),
                numpy.float64(-7.930161522310759e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        3,
        2,
    ),
    dtype=numpy.float64,
)
c: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[31], typing.Literal[3]], numpy.dtype[numpy.uint16]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.uint16(419), numpy.uint16(81), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(500), numpy.uint16(81), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(582), numpy.uint16(163), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(745), numpy.uint16(163), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(908), numpy.uint16(326), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(1234), numpy.uint16(326), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(1559), numpy.uint16(651), numpy.uint16(0)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(2210), numpy.uint16(650), numpy.uint16(1)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(2860), numpy.uint16(1299), numpy.uint16(3)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(4156), numpy.uint16(1293), numpy.uint16(4)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(5444), numpy.uint16(2569), numpy.uint16(24)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(7989), numpy.uint16(2520), numpy.uint16(32)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(10476), numpy.uint16(4917), numpy.uint16(168)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(15224), numpy.uint16(4576), numpy.uint16(200)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(19601), numpy.uint16(8341), numpy.uint16(838)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(27105), numpy.uint16(6648), numpy.uint16(731)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(33036), numpy.uint16(10210), numpy.uint16(1998)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(41266), numpy.uint16(6292), numpy.uint16(1117)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(46469), numpy.uint16(7926), numpy.uint16(2048)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(52375), numpy.uint16(4038), numpy.uint16(849)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(55587), numpy.uint16(4591), numpy.uint16(1291)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(58906), numpy.uint16(2172), numpy.uint16(479)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(60612), numpy.uint16(2390), numpy.uint16(688)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(62325), numpy.uint16(1107), numpy.uint16(247)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(63192), numpy.uint16(1207), numpy.uint16(349)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(64056), numpy.uint16(556), numpy.uint16(124)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(64491), numpy.uint16(605), numpy.uint16(175)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(64923), numpy.uint16(278), numpy.uint16(62)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(65141), numpy.uint16(303), numpy.uint16(88)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(65358), numpy.uint16(139), numpy.uint16(31)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
        _utils.stack_into(
            [numpy.uint16(65467), numpy.uint16(151), numpy.uint16(44)],
            shape=(3,),
            dtype=numpy.uint16,
        ),
    ],
    shape=(
        31,
        3,
    ),
    dtype=numpy.uint16,
)


def fasttwosum(
    x: _utils.Scalar[numpy.float64],
    y: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x) + (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((s) - (x))
    e[()] = (y) - (z)
    return numpy.array(s)


def adddd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((xh) + (ch))
    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d = numpy.array((s) - (xh))
    l[()] = (((ch) - (d)) + ((xh) + ((d) - (s)))) + ((xl) + (cl))
    return numpy.array(s)


def muldd_acc(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahlh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahlh = numpy.array((ch) * (xl))
    alhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    alhh = numpy.array((cl) * (xh))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhl = numpy.array(
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + ((alhh) + (ahlh)))
    return numpy.array(fasttwosum(ahhh, ahhl, l))


def polydd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c_0: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        (((c_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]) + (l)
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        (
            (
                (((c_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
                - (ch)
            )
            + (l)
        )
        + (((c_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd_acc(xh, xl, ch, cl, cl))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(
            (ch)
            + (((c_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl = numpy.array(
            (
                (((c_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
                - (th)
            )
            + (ch)
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (cl)
            + (
                (tl)
                + (
                    ((c_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
            )
        )

    l[()] = cl
    return numpy.array(ch)


def atanpi_asympt(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array(numpy.copysign(numpy.float64(0.5), x))
    yh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yh = numpy.array((numpy.float64(1.0)) / (x))
    yl = numpy.array(
        (yh)
        * (
            _utils.mul_add_float64(
                numpy.array(yh), numpy.array(-(x)), numpy.array(numpy.float64(1.0))
            )
        )
    )
    m = numpy.array(
        muldd_acc(
            yh,
            yl,
            numpy.array(numpy.float64(0.3183098861837907)),
            numpy.array(numpy.float64(-1.9678676675182486e-17)),
            l,
        )
    )
    m = numpy.array(-(m))
    l = numpy.array(
        _utils.mul_add_float64(
            numpy.array((numpy.float64(0.1061032953945969)) * (yh)),
            numpy.array((yh) * (yh)),
            numpy.array(-(l)),
        )
    )
    h = numpy.array(fasttwosum(h, m, m))
    m = numpy.array(fasttwosum(m, l, l))
    if (numpy.abs(m)) == (numpy.float64(2.7755575615628914e-17)):
        m = numpy.array(
            (numpy.copysign(numpy.float64(2.775557561562892e-17), m))
            if (((m) * (l)) > (numpy.float64(0.0)))
            else (numpy.copysign(numpy.float64(2.775557561562891e-17), m))
        )

    return numpy.array((h) + (m))


def atanpi_tiny(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((x) * (numpy.float64(0.3183098861837907)))
    l = numpy.array(
        _utils.mul_add_float64(
            numpy.array(x),
            numpy.array(numpy.float64(0.3183098861837907)),
            numpy.array(-(h)),
        )
    )
    l = numpy.array(
        _utils.mul_add_float64(
            numpy.array(x),
            numpy.array(numpy.float64(-1.9678676675182486e-17)),
            numpy.array(l),
        )
    )
    l = numpy.array(
        _utils.mul_add_float64(
            numpy.array((numpy.float64(-0.1061032953945969)) * (x)),
            numpy.array((x) * (x)),
            numpy.array(l),
        )
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(0))
    while True:
        if (i) >= (numpy.int32(20)):
            break

        if (numpy.abs(x)) == (
            ((lut)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ):
            h = numpy.array(
                (((lut)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
                * (numpy.copysign(numpy.float64(1.0), x))
            )
            l = numpy.array(
                (((lut)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
                * (numpy.copysign(numpy.float64(1.0), x))
            )
            break

        i = numpy.array((i) + (numpy.int32(1)))

    return numpy.array((h) + (l))


def as_atan_refine2(
    x: _utils.Scalar[numpy.float64], a: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    a = numpy.array(a, copy=True)
    if (numpy.abs(x)) > (numpy.float64(1826816.0)):
        return numpy.array(atanpi_asympt(x))

    if (numpy.abs(x)) < (numpy.float64(1.3242242857813835e-8)):
        return numpy.array(atanpi_tiny(x))

    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(0))
    while True:
        if (i) >= (numpy.int32(56)):
            break

        if (numpy.abs(x)) == (
            ((lut_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ):
            h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            h = numpy.array(
                (
                    ((lut_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
                * (numpy.copysign(numpy.float64(1.0), x))
            )
            l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            l = numpy.array(
                (
                    ((lut_0)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
                * (numpy.copysign(numpy.float64(1.0), x))
            )
            return numpy.array((h) + (l))

        i = numpy.array((i) + (numpy.int32(1)))

    phi: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    phi = numpy.array(
        ((numpy.abs(a)) * (numpy.float64(81.48733086305042))) + (numpy.float64(256.5))
    )
    i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i_0 = numpy.array(
        ((((phi).view(numpy.uint64)) >> (numpy.uint64(44))) & (numpy.uint64(255))).view(
            numpy.int64
        )
    )
    h_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    hl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (i_0) == (numpy.int64(128)):
        h_0 = numpy.array((numpy.float64(-1.0)) / (x))
        hl = numpy.array(
            (
                _utils.mul_add_float64(
                    numpy.array(h_0), numpy.array(x), numpy.array(numpy.float64(1.0))
                )
            )
            * (h_0)
        )
    else:
        ta: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ta = numpy.array(
            numpy.copysign(
                ((A)[(i_0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)], x
            )
        )
        zta: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        zta = numpy.array((x) * (ta))
        ztal: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ztal = numpy.array(
            _utils.mul_add_float64(numpy.array(x), numpy.array(ta), numpy.array(-(zta)))
        )
        zmta: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        zmta = numpy.array((x) - (ta))
        v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        v = numpy.array((numpy.float64(1.0)) + (zta))
        d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        d = numpy.array((numpy.float64(1.0)) - (v))
        ev: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ev = numpy.array(
            (((d) + (zta)) - (((d) + (v)) - (numpy.float64(1.0)))) + (ztal)
        )
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        r = numpy.array((numpy.float64(1.0)) / (v))
        rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rl = numpy.array(
            (
                (
                    _utils.mul_add_float64(
                        numpy.array(r),
                        numpy.array(-(v)),
                        numpy.array(numpy.float64(1.0)),
                    )
                )
                - ((ev) * (r))
            )
            * (r)
        )
        h_0 = numpy.array((r) * (zmta))
        hl = numpy.array(
            (
                _utils.mul_add_float64(
                    numpy.array(r), numpy.array(zmta), numpy.array(-(h_0))
                )
            )
            + ((rl) * (zmta))
        )

    h2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2 = numpy.array(muldd_acc(h_0, hl, h_0, hl, h2l))
    h4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h4 = numpy.array((h2) * (h2))
    h3l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h3 = numpy.array(muldd_acc(h_0, hl, h2, h2l, h3l))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(
        (h2)
        * (
            (
                (numpy.float64(0.1111111111111111))
                + ((h2) * (numpy.float64(-0.09090909090907358)))
            )
            + (
                (h4)
                * (
                    (numpy.float64(0.07692307637971313))
                    + ((h2) * (numpy.float64(-0.06665779689246536)))
                )
            )
        )
    )
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f = numpy.array(polydd(h2, h2l, numpy.array(numpy.int32(3)), lut_0_1, fl))
    f = numpy.array(muldd_acc(h3, h3l, f, fl, fl))
    ah: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    al: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    at: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (i_0) == (numpy.int64(0)):
        ah = numpy.array(h_0)
        al = numpy.array(f)
        at = numpy.array(fl)
    else:
        df: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        df = numpy.array(numpy.float64(0.0))
        if (i_0) < (numpy.int64(128)):
            df = numpy.array(
                (numpy.copysign(numpy.float64(1.0), x))
                * (
                    ((A)[(i_0).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
            )

        id: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        id = numpy.array(
            numpy.copysign((i_0).astype(numpy.float64, casting="unsafe"), x)
        )
        ah = numpy.array((numpy.float64(0.012271846303085088)) * (id))
        al = numpy.array((numpy.float64(4.21117410793604e-17)) * (id))
        at = numpy.array((numpy.float64(-9.794523599166037e-32)) * (id))
        al = numpy.array(adddd(al, at, df, numpy.array(numpy.float64(0.0)), at))
        al = numpy.array(adddd(al, at, h_0, hl, at))
        al = numpy.array(adddd(al, at, f, fl, at))

    v2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v0 = numpy.array(fasttwosum(ah, al, v2))
    v1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v1 = numpy.array(fasttwosum(v2, at, v2))
    v0 = numpy.array(
        muldd_acc(
            v0,
            v1,
            numpy.array(numpy.float64(0.3183098861837907)),
            numpy.array(numpy.float64(-1.9678676675182486e-17)),
            v1,
        )
    )
    return numpy.array((v1) + (v0))


def atanpi_small(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (x) == (numpy.float64(0.0)):
        return numpy.array(x)

    if (numpy.abs(x)) == (numpy.float64(3.0310430961963293e-308)):
        return numpy.array(
            (numpy.float64(9.64810982968418e-309))
            if ((x) > (numpy.float64(0.0)))
            else (numpy.float64(-9.64810982968418e-309))
        )

    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(x)
    if (((v).view(numpy.uint64)) & (numpy.uint64(4503599627370495))) == (
        numpy.uint64(1577771823877886)
    ):
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        e = numpy.array(((v).view(numpy.uint64)) >> (numpy.uint64(52)))
        if ((e) & (numpy.uint64(2047))) > (numpy.uint64(2)):
            v = numpy.array(
                (
                    (((e) - (numpy.uint64(2))) << (numpy.uint64(52)))
                    | (numpy.uint64(3239442990582409))
                ).view(numpy.float64)
            )
            return numpy.array(
                (
                    _utils.mul_add_float64(
                        numpy.array(numpy.float64(2.409919865102884e-181)),
                        numpy.array(numpy.float64(2.409919865102884e-181)),
                        numpy.array(v),
                    )
                )
                if ((x) > (numpy.float64(0.0)))
                else (
                    _utils.mul_add_float64(
                        numpy.array(numpy.float64(-2.409919865102884e-181)),
                        numpy.array(numpy.float64(2.409919865102884e-181)),
                        numpy.array(v),
                    )
                )
            )

    h = numpy.array((x) * (numpy.float64(0.3183098861837907)))
    corr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    corr = numpy.array(
        _utils.mul_add_float64(
            numpy.array((x) * (numpy.float64(8.112963841460668e31))),
            numpy.array(numpy.float64(0.3183098861837907)),
            numpy.array((-(h)) * (numpy.float64(8.112963841460668e31))),
        )
    )
    corr = numpy.array(
        _utils.mul_add_float64(
            numpy.array((x) * (numpy.float64(8.112963841460668e31))),
            numpy.array(numpy.float64(-1.9678676675182486e-17)),
            numpy.array(corr),
        )
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res = numpy.array(
        _utils.mul_add_float64(
            numpy.array(corr),
            numpy.array(numpy.float64(1.232595164407831e-32)),
            numpy.array(h),
        )
    )
    return numpy.array(res)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atanpi(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded atanpi of binary64 value."""
    return atanpi_vectorised(x)  # type: ignore[return-value]


def atanpi_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    at: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    at = numpy.array(((t).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i = numpy.array(
        (((at) >> (numpy.uint64(51))) - (numpy.uint64(2030))).view(numpy.int64)
    )
    if (at) < (numpy.uint64(4574286974200198698)):
        if (at) < (numpy.uint64(4363988038922010624)):
            return numpy.array(atanpi_small(x))

        x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2 = numpy.array((x) * (x))
        x3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x3 = numpy.array((x) * (x2))
        x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x4 = numpy.array((x2) * (x2))
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(
            (x3)
            * (
                (
                    (numpy.float64(-0.3333333333333333))
                    + ((x2) * (numpy.float64(0.199999999999994)))
                )
                + (
                    (x4)
                    * (
                        (numpy.float64(-0.1428571424743179))
                        + ((x2) * (numpy.float64(0.11110113960028833)))
                    )
                )
            )
        )
        h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        h = numpy.array(
            muldd_acc(
                x,
                f,
                numpy.array(numpy.float64(0.3183098861837907)),
                numpy.array(numpy.float64(-1.9678676675182486e-17)),
                l,
            )
        )
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ub = numpy.array(
            (h)
            + (
                _utils.mul_add_float64(
                    numpy.array(numpy.float64(5.254251250936832e-21)),
                    numpy.array(x),
                    numpy.array(l),
                )
            )
        )
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        lb = numpy.array(
            (h)
            + (
                _utils.mul_add_float64(
                    numpy.array(numpy.float64(-5.254251250936832e-21)),
                    numpy.array(x),
                    numpy.array(l),
                )
            )
        )
        if (ub) == (lb):
            return numpy.array(ub)

        ub = numpy.array(((f) + ((f) * (numpy.float64(9.992007221626409e-16)))) + (x))
        return numpy.array(as_atan_refine2(x, ub))

    h_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ah: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    al: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (at) > (numpy.uint64(4639515589252649013)):
        if (at) >= (numpy.uint64(4847103760562505859)):
            if (at) >= (numpy.uint64(9218868437227405312)):
                if (at) == (numpy.uint64(9218868437227405312)):
                    return numpy.array(numpy.copysign(numpy.float64(0.5), x))

                return numpy.array((x) + (x))

            return numpy.array(
                (numpy.copysign(numpy.float64(0.5), x))
                - (numpy.copysign(numpy.float64(1.3877787807814457e-17), x))
            )

        h_0 = numpy.array((numpy.float64(-1.0)) / (x))
        ah = numpy.array(numpy.copysign(numpy.float64(1.5707963267948966), x))
        al = numpy.array(numpy.copysign(numpy.float64(6.123233995736766e-17), x))
    else:
        if (at) == (numpy.uint64(4607182418800017408)):
            return numpy.array(numpy.copysign(numpy.float64(0.25), x))

        u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        u = numpy.array(((t).view(numpy.uint64)) & (numpy.uint64(2251799813685247)))
        ut: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        ut = numpy.array((u) >> (numpy.uint64(35)))
        ut2: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        ut2 = numpy.array(((ut) * (ut)) >> (numpy.uint64(16)))
        i = numpy.array(
            (
                (
                    (
                        (
                            (
                                (
                                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                                        numpy.uintp(0)
                                    ]
                                ).astype(numpy.uint64, casting="safe")
                            )
                            << (numpy.uint64(16))
                        )
                        + (
                            (ut)
                            * (
                                (
                                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                                        numpy.uintp(1)
                                    ]
                                ).astype(numpy.uint64, casting="safe")
                            )
                        )
                    )
                    - (
                        (ut2)
                        * (
                            (
                                ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                                    numpy.uintp(2)
                                ]
                            ).astype(numpy.uint64, casting="safe")
                        )
                    )
                )
                >> (numpy.uint64(25))
            ).view(numpy.int64)
        )
        ta: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ta = numpy.array(
            (numpy.copysign(numpy.float64(1.0), x))
            * (((A)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
        id: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        id = numpy.array(
            (numpy.copysign(numpy.float64(1.0), x))
            * ((i).astype(numpy.float64, casting="unsafe"))
        )
        al = numpy.array(
            (
                (numpy.copysign(numpy.float64(1.0), x))
                * (((A)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            )
            + ((numpy.float64(4.2111741079360304e-17)) * (id))
        )
        h_0 = numpy.array(((x) - (ta)) / ((numpy.float64(1.0)) + ((x) * (ta))))
        ah = numpy.array((numpy.float64(0.012271846303085088)) * (id))

    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h2 = numpy.array((h_0) * (h_0))
    h4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h4 = numpy.array((h2) * (h2))
    f_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f_0 = numpy.array(
        ((numpy.float64(1.0)) + ((h2) * (numpy.float64(-0.333333333333331))))
        + (
            (h4)
            * (
                (numpy.float64(0.1999999997326265))
                + ((h2) * (numpy.float64(-0.1428473928322857)))
            )
        )
    )
    al = numpy.array(
        _utils.mul_add_float64(numpy.array(h_0), numpy.array(f_0), numpy.array(al))
    )
    e0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    e0 = numpy.array((h_0) * (numpy.float64(8.743006318923108e-16)))
    ub0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ub0 = numpy.array(((al) + (e0)) + (ah))
    ah = numpy.array(fasttwosum(ah, al, al))
    ah = numpy.array(
        muldd_acc(
            ah,
            al,
            numpy.array(numpy.float64(0.3183098861837907)),
            numpy.array(numpy.float64(-1.9678676675182486e-17)),
            al,
        )
    )
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    e = numpy.array((h_0) * (numpy.float64(2.7842311789427754e-16)))
    ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ub_0 = numpy.array(((al) + (e)) + (ah))
    lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    lb_0 = numpy.array(((al) - (e)) + (ah))
    if (ub_0) == (lb_0):
        return numpy.array(ub_0)

    return numpy.array(as_atan_refine2(x, ub0))


atanpi_vectorised = numpy.vectorize(
    atanpi_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
