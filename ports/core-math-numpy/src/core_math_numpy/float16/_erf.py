# Correctly-rounded error function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/erf/erff16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["erf"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[56], typing.Literal[8]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.4926134732179379),
                numpy.float64(0.905793136775116),
                numpy.float64(-0.4245905328608717),
                numpy.float64(-0.16924650407296887),
                numpy.float64(0.18119731439766232),
                numpy.float64(0.016799455750244524),
                numpy.float64(-0.05092353101494468),
                numpy.float64(0.0028189848078158763),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5475284453995446),
                numpy.float64(0.8509139048933373),
                numpy.float64(-0.4520480119724041),
                numpy.float64(-0.12353763072512959),
                numpy.float64(0.18349734265047696),
                numpy.float64(-0.001931893142801651),
                numpy.float64(-0.04857222055475334),
                numpy.float64(0.00782890459292042),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5989173865943507),
                numpy.float64(0.7931389715344578),
                numpy.float64(-0.47092626434679835),
                numpy.float64(-0.07797134420899338),
                numpy.float64(0.1801231551170506),
                numpy.float64(-0.01938784142771208),
                numpy.float64(-0.04418068310751306),
                numpy.float64(0.012105413837424785),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6466327080067081),
                numpy.float64(0.7335336365391646),
                numpy.float64(-0.48138144897751484),
                numpy.float64(-0.03390682825393348),
                numpy.float64(0.1715861542963612),
                numpy.float64(-0.03486931103952922),
                numpy.float64(-0.03811764092997663),
                numpy.float64(0.01544200123525656),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6905924687003268),
                numpy.float64(0.6731283024985062),
                numpy.float64(-0.4838109674200044),
                numpy.float64(0.007449987720410431),
                numpy.float64(0.15859297905578715),
                numpy.float64(-0.04783047088142809),
                numpy.float64(-0.030825391703067067),
                numpy.float64(0.01771005274651081),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7307772924108472),
                numpy.float64(0.6128902939630438),
                numpy.float64(-0.47882054215834935),
                numpy.float64(0.04508893438412494),
                numpy.float64(0.14199398096472582),
                numpy.float64(-0.057899791962494104),
                numpy.float64(-0.022784650917334715),
                numpy.float64(0.018862586408709678),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7672256612323416),
                numpy.float64(0.5537002382507722),
                numpy.float64(-0.4671845760242959),
                numpy.float64(0.07822457792771331),
                numpy.float64(0.12272719925514923),
                numpy.float64(-0.06488779565448986),
                numpy.float64(-0.014479299072080593),
                numpy.float64(0.018931025659311967),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8000278941642333),
                numpy.float64(0.4963336857804947),
                numpy.float64(-0.449802402739206),
                numpy.float64(0.10631105639249756),
                numpy.float64(0.10176194005833371),
                numpy.float64(-0.06878201302498596),
                numpy.float64(-0.0063639259802374245),
                numpy.float64(0.018015881670963955),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8293191505933152),
                numpy.float64(0.44144831841852705),
                numpy.float64(-0.42765305846892365),
                numpy.float64(0.12904316078625924),
                numpy.float64(0.08004574347896558),
                numpy.float64(-0.06973066731435396),
                numpy.float64(0.0011634788440777004),
                numpy.float64(0.016272717737345847),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8552718104429171),
                numpy.float64(0.3895767736555283),
                numpy.float64(-0.40175104783348586),
                numpy.float64(0.14634492083187892),
                numpy.float64(0.05845792239887568),
                numpy.float64(-0.06801736362057527),
                numpy.float64(0.0077819357929112525),
                numpy.float64(0.01389503862883128),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.87808757515181),
                numpy.float64(0.3411248209397411),
                numpy.float64(-0.37310527290420986),
                numpy.float64(0.15834765451127528),
                numpy.float64(0.03777205774476212),
                numpy.float64(-0.0640295670749994),
                numpy.float64(0.013260088620566789),
                numpy.float64(0.011095990722926325),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8979896092070179),
                numpy.float64(0.29637438049741344),
                numpy.float64(-0.34268287745155),
                numpy.float64(0.16535992453533385),
                numpy.float64(0.018628926693587164),
                numpy.float64(-0.058223852582126694),
                numpy.float64(0.017460853750747827),
                numpy.float64(0.008090554623560873),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9152150038717323),
                numpy.float64(0.25549068578278905),
                numpy.float64(-0.31137927329914933),
                numpy.float64(0.16783209762723653),
                numpy.float64(0.0015204136487839254),
                numpy.float64(-0.05109082874887952),
                numpy.float64(0.020338670246721237),
                numpy.float64(0.00507974412321688),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9300077967861196),
                numpy.float64(0.21853276425487753),
                numpy.float64(-0.2799951042028229),
                numpy.float64(0.1663182300879168),
                numpy.float64(-0.013215908292348482),
                numpy.float64(-0.043122314960366406),
                numpy.float64(0.021930485566038334),
                numpy.float64(0.0022379234421607075),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9426127272442785),
                numpy.float64(0.18546634817174804),
                numpy.float64(-0.24922040535687803),
                numpy.float64(0.16143783040824267),
                numpy.float64(-0.025392568264442042),
                numpy.float64(-0.03478284363015723),
                numpy.float64(0.022342010346704643),
                numpy.float64(-0.00029606380825509344),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9532698510280231),
                numpy.float64(0.15617832355458153),
                numpy.float64(-0.21962576749951612),
                numpy.float64(0.15383971584616857),
                numpy.float64(-0.034959956502336915),
                numpy.float64(-0.0264869400348791),
                numpy.float64(0.021730977365108452),
                numpy.float64(-0.002423714217684135),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9622100841994912),
                numpy.float64(0.13049187367280624),
                numpy.float64(-0.191659939457597),
                numpy.float64(0.14416973282841652),
                numpy.float64(-0.04198799766641671),
                numpy.float64(-0.018582972719691608),
                numpy.float64(0.020289153123537188),
                numpy.float64(-0.004087805040330698),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9696516951398423),
                numpy.float64(0.10818156296067474),
                numpy.float64(-0.16565301828397275),
                numpy.float64(0.13304360184528274),
                numpy.float64(-0.04664383265090778),
                numpy.float64(-0.011343735055122334),
                numpy.float64(0.018224699511709484),
                numpy.float64(-0.00526995971729982),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9757977205900914),
                numpy.float64(0.08898772635666947),
                numpy.float64(-0.1418241888811723),
                numpy.float64(0.1210256252347472),
                numpy.float64(-0.049167564302606825),
                numpy.float64(-0.004963367644346534),
                numpy.float64(0.015746207347497786),
                numpy.float64(-0.005985576790581464),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.980834245966551),
                numpy.float64(0.07262966550325474),
                numpy.float64(-0.12029288348981136),
                numpy.float64(0.10861350368635604),
                numpy.float64(-0.04984792967583504),
                numpy.float64(0.00044019984475663525),
                numpy.float64(0.01304936946272983),
                numpy.float64(-0.006276985496513256),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9849294635082112),
                numpy.float64(0.05881729557689575),
                numpy.float64(-0.10109222677268306),
                numpy.float64(0.09622907798551632),
                numpy.float64(-0.048999455515149566),
                numpy.float64(0.004818399805752653),
                numpy.float64(0.010306874047771723),
                numpy.float64(-0.0062056917467217644),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9882334039122952),
                numpy.float64(0.04726102471937749),
                numpy.float64(-0.08418370028116746),
                numpy.float64(0.08421446917817692),
                numpy.float64(-0.04694227933010032),
                numpy.float64(0.008182030920952888),
                numpy.float64(0.007661736915695447),
                numpy.float64(-0.005844578427291459),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9908782275068627),
                numpy.float64(0.03767977408681662),
                numpy.float64(-0.06947208347226315),
                numpy.float64(0.07283284457307204),
                numpy.float64(-0.043985418995012925),
                numpy.float64(0.010589390996004632),
                numpy.float64(0.0052239404602482855),
                numpy.float64(-0.005270641284931981),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9929789587439347),
                numpy.float64(0.029807154664801713),
                numpy.float64(-0.05681988857942559),
                numpy.float64(0.062272890182024226),
                numpy.float64(-0.04041388740060916),
                numpy.float64(0.012133720215707683),
                numpy.float64(0.0030700270046512936),
                numpy.float64(-0.004558840500791748),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9946345516338942),
                numpy.float64(0.023395903761608296),
                numpy.float64(-0.046060685530295575),
                numpy.float64(0.05265601517182094),
                numpy.float64(-0.03647970498958211),
                numpy.float64(0.012930961556340355),
                numpy.float64(0.0012450878786196438),
                numpy.float64(-0.0037773205965664566),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.995929182294753),
                numpy.float64(0.018220748170203777),
                numpy.float64(-0.03701089472036193),
                numpy.float64(0.04404533721083494),
                numpy.float64(-0.03239658256412336),
                numpy.float64(0.013108620909804976),
                numpy.float64(-0.00023348258575818946),
                numpy.float64(-0.0029841309437353475),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9969336766479545),
                numpy.float64(0.014079902896030661),
                numpy.float64(-0.029479796688224556),
                numpy.float64(0.036455581912286546),
                numpy.float64(-0.028337840157266567),
                numpy.float64(0.012796265600024895),
                numpy.float64(-0.0013711206608561846),
                numpy.float64(-0.0022254020682695714),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.997706995124218),
                numpy.float64(0.010795436020481278),
                numpy.float64(-0.023277658918860803),
                numpy.float64(0.029863156022595917),
                numpy.float64(-0.024436996993197537),
                numpy.float64(0.01211796242092659),
                numpy.float64(-0.002190720108715517),
                numpy.float64(-0.0015348170953254647),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9982977108714055),
                numpy.float64(0.008212734636995222),
                numpy.float64(-0.018222004975576418),
                numpy.float64(0.02421580414752295),
                numpy.float64(-0.02079040738204356),
                numpy.float64(0.011186744874436792),
                numpy.float64(-0.0027272679424444036),
                numpy.float64(-0.0009341362483086961),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9987454324070189),
                numpy.float64(0.006199297344630813),
                numpy.float64(-0.014142147067230512),
                numpy.float64(0.0194414162166166),
                numpy.float64(-0.017461317417300278),
                numpy.float64(0.010101027053041023),
                numpy.float64(-0.0030228888430427073),
                numpy.float64(-0.0004344927763390742),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999082135181434),
                numpy.float64(0.004643059175781691),
                numpy.float64(-0.010882169943077325),
                numpy.float64(0.015455704144156798),
                numpy.float64(-0.01448476413726484),
                numpy.float64(0.008942755077485971),
                numpy.float64(-0.0031225730415550134),
                numpy.float64(-3.817543522747409e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9993333785911928),
                numpy.float64(0.0034504285962259303),
                numpy.float64(-0.008302593809551756),
                numpy.float64(0.012168601370730614),
                numpy.float64(-0.011872817852758623),
                numpy.float64(0.007777006842302898),
                numpy.float64(-0.0030707423369344036),
                numpy.float64(0.00025936263705818297),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9995193952912413),
                numpy.float64(0.0025441865040150146),
                numpy.float64(-0.006280960431709117),
                numpy.float64(0.009489351875802042),
                numpy.float64(-0.009619765643548576),
                numpy.float64(0.00665271317263209),
                numpy.float64(-0.002908703855881307),
                numpy.float64(0.0004674865761667974),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9996560480693127),
                numpy.float64(0.0018613666092925042),
                numpy.float64(-0.004711584229726473),
                numpy.float64(0.007330342851164416),
                numpy.float64(-0.007706937325735031),
                numpy.float64(0.005604171409808525),
                numpy.float64(-0.0026729573762086668),
                numpy.float64(0.0005985179132377602),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999755656079938),
                numpy.float64(0.0013512072527286062),
                numpy.float64(-0.003504693811745942),
                numpy.float64(0.005609797298487618),
                numpy.float64(-0.0061069746975710324),
                numpy.float64(0.0046530473160884),
                numpy.float64(-0.002394262167101102),
                numpy.float64(0.0006661379181482972),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999827697014685),
                numpy.float64(0.0009732380744602357),
                numpy.float64(-0.0025851636352860526),
                numpy.float64(0.004253481245918434),
                numpy.float64(-0.004787433562402309),
                numpy.float64(0.0038106040477139265),
                numpy.float64(-0.0020973327307732058),
                numpy.float64(0.0006841185047966412),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9998793950076307),
                numpy.float64(0.0006955418854786037),
                numpy.float64(-0.0018910045011603846),
                numpy.float64(0.0031955983631085285),
                numpy.float64(-0.0037136816121056512),
                numpy.float64(0.003079949511136694),
                numpy.float64(-0.0018010186419316083),
                numpy.float64(0.0006653656152865374),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999162059806266),
                numpy.float64(0.0004932130511370424),
                numpy.float64(-0.0013717487984997085),
                numpy.float64(0.0023790465467580144),
                numpy.float64(-0.0028511118775535536),
                numpy.float64(0.002458148252430024),
                numpy.float64(-0.0015188199114472608),
                numpy.float64(0.0006213464495050986),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999422129760188),
                numpy.float64(0.00034701872224903227),
                numpy.float64(-0.0009868344914258187),
                numpy.float64(0.001755200815837088),
                numpy.float64(-0.002166731175259081),
                numpy.float64(0.0019380966981796372),
                numpy.float64(-0.0012596119625042153),
                numpy.float64(0.0005617107762629116),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999604440533668),
                numpy.float64(0.00024225811122990498),
                numpy.float64(-0.0007040626357942019),
                numpy.float64(0.0012833686530412333),
                numpy.float64(-0.0016302073633598833),
                numpy.float64(0.0015101056693959851),
                numpy.float64(-0.0010284637718540465),
                numpy.float64(0.0004942024239780144),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999731247687527),
                numpy.float64(0.00016780728923366131),
                numpy.float64(-0.0004981778899445417),
                numpy.float64(0.0009300413107125055),
                numpy.float64(-0.0012144706095426547),
                numpy.float64(0.0011631716338346787),
                numpy.float64(-0.0008274657795117954),
                numpy.float64(0.0004247146969207602),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999818763079931),
                numpy.float64(0.00011533215079327046),
                numpy.float64(-0.00034960058212242),
                numpy.float64(0.0006680404593916813),
                numpy.float64(-0.0008959651386624035),
                numpy.float64(0.0008859457441433629),
                numpy.float64(-0.0006565046313891318),
                numpy.float64(0.00035746461922862524),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999878691717033),
                numpy.float64(7.864969354836071e-5),
                numpy.float64(-0.00024332248944276653),
                numpy.float64(0.0004756360699180941),
                numpy.float64(-0.0006546419082469353),
                numpy.float64(0.0006674286665156035),
                numpy.float64(-0.00051394552630094),
                numpy.float64(0.0002952337204821917),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999919410390806),
                numpy.float64(5.321704464506805e-5),
                numpy.float64(-0.00016796629718520607),
                numpy.float64(0.000335690068744768),
                numpy.float64(-0.00047377200005840116),
                numpy.float64(0.0004974302325766282),
                numpy.float64(-0.0003972019337063714),
                numpy.float64(0.00023963641078976976),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999994686164009),
                numpy.float64(3.5728233590487455e-5),
                numpy.float64(-0.00011500025189011397),
                numpy.float64(0.0002348619626231739),
                numpy.float64(-0.0003396474476539814),
                numpy.float64(0.0003668375830754914),
                numpy.float64(-0.0003031874090858513),
                numpy.float64(0.0001913865559115603),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999965224480856),
                numpy.float64(2.380013452802453e-5),
                numpy.float64(-7.809419143742666e-5),
                numpy.float64(0.0001628976655714613),
                numpy.float64(-0.00024122249662388096),
                numpy.float64(0.00026773529294131634),
                numpy.float64(-0.0002286549771307885),
                numpy.float64(0.0001505422894208187),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999977412324873),
                numpy.float64(1.57309283495336e-5),
                numpy.float64(-5.260029168296787e-5),
                numpy.float64(0.00011201117407626997),
                numpy.float64(-0.00016973517832097345),
                numpy.float64(0.0001934175001772904),
                numpy.float64(-0.0001704364415821619),
                numpy.float64(0.00011671731569916309),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999985438768699),
                numpy.float64(1.031659468378863e-5),
                numpy.float64(-3.51409006530862e-5),
                numpy.float64(7.636026365851498e-5),
                numpy.float64(-0.0001183373819677336),
                numpy.float64(0.00013832664342989577),
                numpy.float64(-0.00012559762473224564),
                numpy.float64(8.925352677013104e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999990683566102),
                numpy.float64(6.713136195683939e-6),
                numpy.float64(-2.3286191187812652e-5),
                numpy.float64(5.1611605046464615e-5),
                numpy.float64(-8.17517675216287e-5),
                numpy.float64(9.794712602521396e-5),
                numpy.float64(-9.152666900249411e-5),
                numpy.float64(6.735466331930696e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999994084071948),
                numpy.float64(4.334326492452907e-6),
                numpy.float64(-1.5305590433498795e-5),
                numpy.float64(3.4587135307086044e-5),
                numpy.float64(-5.5966011335462916e-5),
                numpy.float64(6.867587301443768e-5),
                numpy.float64(-6.597187588899757e-5),
                numpy.float64(5.018403856437541e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999996271670344),
                numpy.float64(2.776673790460282e-6),
                numpy.float64(-9.97867143984561e-6),
                numpy.float64(2.298167572213864e-5),
                numpy.float64(-3.796894721119876e-5),
                numpy.float64(4.768587565057889e-5),
                numpy.float64(-4.7043770337430147e-5),
                numpy.float64(3.69312731667477e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999997668041688),
                numpy.float64(1.7649612458156294e-6),
                numpy.float64(-6.4531395590728805e-6),
                numpy.float64(1.5141207255800815e-5),
                numpy.float64(-2.5528952211500767e-5),
                numpy.float64(3.279374270214562e-5),
                numpy.float64(-3.3193703352104246e-5),
                numpy.float64(2.6853795581592947e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999855243107),
                numpy.float64(1.1131471046973298e-6),
                numpy.float64(-4.139515798614595e-6),
                numpy.float64(9.891500546139689e-6),
                numpy.float64(-1.7012154759834782e-5),
                numpy.float64(2.2338138923730696e-5),
                numpy.float64(-2.3178752814561998e-5),
                numpy.float64(1.929891129454339e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999108201417),
                numpy.float64(6.96589658457181e-7),
                numpy.float64(-2.6339796482601615e-6),
                numpy.float64(6.407627141663835e-6),
                numpy.float64(-1.1236415488351412e-5),
                numpy.float64(1.5072796640709194e-5),
                numpy.float64(-1.6020238500711028e-5),
                numpy.float64(1.3711750607540815e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999454743899),
                numpy.float64(4.32522354646929e-7),
                numpy.float64(-1.6625078022828812e-6),
                numpy.float64(4.116002123591578e-6),
                numpy.float64(-7.356264077611018e-6),
                numpy.float64(1.0075459881387709e-5),
                numpy.float64(-1.0961006204555806e-5),
                numpy.float64(9.633629993370587e-6),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999669144919),
                numpy.float64(2.6646929256788535e-7),
                numpy.float64(-1.040895675245179e-6),
                numpy.float64(2.621842722345129e-6),
                numpy.float64(-4.773815444797242e-6),
                numpy.float64(6.672536965258597e-6),
                numpy.float64(-7.424843250365024e-6),
                numpy.float64(6.694478865307504e-6),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        56,
        8,
    ),
    dtype=numpy.float64,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def erf(
    xf16: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded error function for binary16 value."""
    return erf_vectorised(xf16)  # type: ignore[return-value]


def erf_scalar(xf16: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
    xf16 = numpy.array(xf16, copy=True)
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ax = numpy.array(numpy.abs(x))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(ax)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x).astype(numpy.float64, casting="safe"))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((ax).astype(numpy.float64, casting="safe"))
    if (ux) > (numpy.uint32(1081791556)):
        os: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        os = numpy.array(numpy.copysign(numpy.float32(1.0), x))
        if (ux) > (numpy.uint32(2139095040)):
            return numpy.array(((x) + (x)).astype(numpy.float16, casting="unsafe"))

        if (ux) == (numpy.uint32(2139095040)):
            return numpy.array((os).astype(numpy.float16, casting="unsafe"))

        return numpy.array(
            ((os) - ((numpy.float32(2.9802322e-8)) * (os))).astype(
                numpy.float16, casting="unsafe"
            )
        )

    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(numpy.floor((numpy.float64(16.0)) * (z)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    i = numpy.array(
        ((numpy.float32(16.0)) * (ax)).astype(numpy.uint32, casting="unsafe")
    )
    if (ux) < (numpy.uint32(1054867456)):
        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2 = numpy.array((s) * (s))
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z4 = numpy.array((z2) * (z2))
        z8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z8 = numpy.array((z4) * (z4))
        c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c0 = numpy.array(
            (numpy.float64(1.1283791670955126))
            + ((z2) * (numpy.float64(-0.3761263890317818)))
        )
        c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c2 = numpy.array(
            (numpy.float64(0.1128379167034242))
            + ((z2) * (numpy.float64(-0.026866170388309935)))
        )
        c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c4 = numpy.array(
            (numpy.float64(0.0052239723351509325))
            + ((z2) * (numpy.float64(-0.0008547734406051549)))
        )
        c6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c6 = numpy.array(
            (numpy.float64(0.00012018447509482211))
            + ((z2) * (numpy.float64(-1.3721145267025539e-5)))
        )
        c0 = numpy.array((c0) + ((z4) * (c2)))
        c4 = numpy.array((c4) + ((z4) * (c6)))
        c0 = numpy.array((c0) + ((z8) * (c4)))
        return numpy.array(((s) * (c0)).astype(numpy.float16, casting="unsafe"))

    z = numpy.array(((z) - (numpy.float64(0.03125))) - ((numpy.float64(0.0625)) * (v)))
    c_0: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    c_0 = (lut)[((i) - (numpy.uint32(7))).astype(numpy.uintp, casting="safe"), :]
    z2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2_0 = numpy.array((z) * (z))
    z4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4_0 = numpy.array((z2_0) * (z2_0))
    c0_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c0_0 = numpy.array(((c_0)[numpy.uintp(0)]) + ((z) * ((c_0)[numpy.uintp(1)])))
    c2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2_0 = numpy.array(((c_0)[numpy.uintp(2)]) + ((z) * ((c_0)[numpy.uintp(3)])))
    c4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c4_0 = numpy.array(((c_0)[numpy.uintp(4)]) + ((z) * ((c_0)[numpy.uintp(5)])))
    c6_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c6_0 = numpy.array(((c_0)[numpy.uintp(6)]) + ((z) * ((c_0)[numpy.uintp(7)])))
    c0_0 = numpy.array((c0_0) + ((z2_0) * (c2_0)))
    c4_0 = numpy.array((c4_0) + ((z2_0) * (c6_0)))
    c0_0 = numpy.array((c0_0) + ((z4_0) * (c4_0)))
    return numpy.array(
        (numpy.copysign(c0_0, s)).astype(numpy.float16, casting="unsafe")
    )


erf_vectorised = numpy.vectorize(
    erf_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
