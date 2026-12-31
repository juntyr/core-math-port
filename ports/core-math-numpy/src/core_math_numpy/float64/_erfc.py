# Correctly-rounded complementary error function for the binary64 format
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/erfc/erfc.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["erfc"]

import typing

import numpy

from .. import _utils

C: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[94], typing.Literal[13]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.10547644378177959),
                numpy.float64(-8.405304569045673e-19),
                numpy.float64(1.1185052269720943),
                numpy.float64(-7.693826626647731e-17),
                numpy.float64(-0.10485986502863383),
                numpy.float64(-0.36628133409307506),
                numpy.float64(0.052122725878444603),
                numpy.float64(0.10792979800687338),
                numpy.float64(-0.017272199635960862),
                numpy.float64(-0.025234921041589035),
                numpy.float64(0.004292499153893416),
                numpy.float64(0.004815421064699819),
                numpy.float64(-0.000802776451011304),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.17488488460304993),
                numpy.float64(-3.3575266772295672e-18),
                numpy.float64(1.1011644107259524),
                numpy.float64(1.2485781287116105e-17),
                numpy.float64(-0.17205693917593007),
                numpy.float64(-0.3491322057444913),
                numpy.float64(0.08462826663246542),
                numpy.float64(0.09945039505804673),
                numpy.float64(-0.027747245929727434),
                numpy.float64(-0.022439947416086223),
                numpy.float64(0.006822489793442894),
                numpy.float64(0.004124694549881771),
                numpy.float64(-0.0013763101363408357),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2429517099321919),
                numpy.float64(-1.3149622626540246e-17),
                numpy.float64(1.075655964625606),
                numpy.float64(-1.3087604167919902e-17),
                numpy.float64(-0.23529974226185132),
                numpy.float64(-0.3242374424620153),
                numpy.float64(0.11389671768987208),
                numpy.float64(0.087305269940288),
                numpy.float64(-0.03673846724550739),
                numpy.float64(-0.018490813713004407),
                numpy.float64(0.008883667377901755),
                numpy.float64(0.0031624083904720542),
                numpy.float64(-0.0016872630802461299),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.3091837275014605),
                numpy.float64(4.240890444845082e-18),
                numpy.float64(1.0425615097778482),
                numpy.float64(-1.0063320426275927e-16),
                numpy.float64(-0.2932204246250198),
                numpy.float64(-0.29254167364209144),
                numpy.float64(0.13887881439764327),
                numpy.float64(0.07213863547259122),
                numpy.float64(-0.04379734771088172),
                numpy.float64(-0.013656435211525427),
                numpy.float64(0.010345502706893635),
                numpy.float64(0.0020081930243811483),
                numpy.float64(-0.0020050044507537845),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.37312919353217766),
                numpy.float64(-1.1003815692719111e-17),
                numpy.float64(1.0026216055489192),
                numpy.float64(3.7337570334640306e-17),
                numpy.float64(-0.344651176907441),
                numpy.float64(-0.2552246404750178),
                numpy.float64(0.1587504607176062),
                numpy.float64(0.05473920379369878),
                numpy.float64(-0.04860565700484442),
                numpy.float64(-0.008259373726679446),
                numpy.float64(0.011125695198278156),
                numpy.float64(0.0007560675031769501),
                numpy.float64(-0.002186135410785684),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4343869111338239),
                numpy.float64(-1.7735746406230335e-17),
                numpy.float64(0.9567082194595089),
                numpy.float64(-2.2226179407046214e-17),
                numpy.float64(-0.38866271415542547),
                numpy.float64(-0.21363992140274196),
                numpy.float64(0.17294984708666014),
                numpy.float64(0.035987626269559266),
                numpy.float64(-0.050993283409143345),
                numpy.float64(-0.002649619856500184),
                numpy.float64(0.011196013478492329),
                numpy.float64(-0.0004949217416399684),
                numpy.float64(-0.0018647611201069838),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49261347321793797),
                numpy.float64(2.2203857613107762e-17),
                numpy.float64(0.9057931367751159),
                numpy.float64(-2.232981710583175e-17),
                numpy.float64(-0.42459053286333553),
                numpy.float64(-0.16924650407191302),
                numpy.float64(0.18119732701287233),
                numpy.float64(0.01679945240717681),
                numpy.float64(-0.05094420140229822),
                numpy.float64(0.0028230133524550665),
                numpy.float64(0.010585534282901996),
                numpy.float64(-0.0016504514710007903),
                numpy.float64(-0.0016272601042202743),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5475284453995446),
                numpy.float64(4.330430283753022e-17),
                numpy.float64(0.8509139048933372),
                numpy.float64(-2.3086126937264653e-17),
                numpy.float64(-0.4520480119745854),
                numpy.float64(-0.12353763072344683),
                numpy.float64(0.18349735381924148),
                numpy.float64(-0.0019318984689562343),
                numpy.float64(-0.04859052099750256),
                numpy.float64(0.007835321306865033),
                numpy.float64(0.009371984023671507),
                numpy.float64(-0.0026284230448727864),
                numpy.float64(-0.0015243547332191552),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5989173865943508),
                numpy.float64(-1.100826496577237e-17),
                numpy.float64(0.7931389715344576),
                numpy.float64(1.4340261309646308e-17),
                numpy.float64(-0.4709262643485842),
                numpy.float64(-0.07797134420683806),
                numpy.float64(0.18012316426104055),
                numpy.float64(-0.019387848249252077),
                numpy.float64(-0.044195665777131556),
                numpy.float64(0.012113631677466603),
                numpy.float64(0.007672676909643772),
                numpy.float64(-0.0033660318974570603),
                numpy.float64(-0.0010773555039792742),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6466327080067081),
                numpy.float64(1.3261669817010099e-17),
                numpy.float64(0.7335336365391644),
                numpy.float64(-1.2854973739182289e-17),
                numpy.float64(-0.4813814489788266),
                numpy.float64(-0.03390682825148494),
                numpy.float64(0.1715861610130418),
                numpy.float64(-0.03486931878971129),
                numpy.float64(-0.03812864632472198),
                numpy.float64(0.015451338135764749),
                numpy.float64(0.005635661280566494),
                numpy.float64(-0.0038244319400700146),
                numpy.float64(-0.0005853540983133427),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6905924687003268),
                numpy.float64(4.434353995733408e-17),
                numpy.float64(0.673128302498506),
                numpy.float64(2.8723122299022893e-17),
                numpy.float64(-0.4838109674208012),
                numpy.float64(0.0074499877229651235),
                numpy.float64(0.1585929831358028),
                numpy.float64(-0.047830478967704884),
                numpy.float64(-0.030832076947679428),
                numpy.float64(0.017719794769627532),
                numpy.float64(0.003423240074711429),
                numpy.float64(-0.003990480006466756),
                numpy.float64(-0.00018584670136233313),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7307772924108472),
                numpy.float64(2.96576338447097e-17),
                numpy.float64(0.6128902939630436),
                numpy.float64(6.866536922871515e-18),
                numpy.float64(-0.47882054215862785),
                numpy.float64(0.04508893438660402),
                numpy.float64(0.14199398239154737),
                numpy.float64(-0.057899799812685546),
                numpy.float64(-0.022786989371327494),
                numpy.float64(0.018872046633520437),
                numpy.float64(0.0011972684666974227),
                numpy.float64(-0.003875833564094093),
                numpy.float64(0.0002814969272469215),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.7672256612323416),
                numpy.float64(3.9827110088632406e-17),
                numpy.float64(0.553700238250772),
                numpy.float64(2.1964376639250802e-17),
                numpy.float64(-0.46718457602408886),
                numpy.float64(0.07822457792995922),
                numpy.float64(0.12272719819377279),
                numpy.float64(-0.06488780276885638),
                numpy.float64(-0.01447755818229753),
                numpy.float64(0.018939601269700325),
                numpy.float64(-0.0008928894339092019),
                numpy.float64(-0.003514059505772022),
                numpy.float64(0.0008097146600323887),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.800027894164233),
                numpy.float64(-4.949749103535119e-17),
                numpy.float64(0.4963336857804945),
                numpy.float64(-4.010174849515614e-18),
                numpy.float64(-0.44980240273857314),
                numpy.float64(0.1063110563943897),
                numpy.float64(0.10176193681731896),
                numpy.float64(-0.06878201901425998),
                numpy.float64(-0.00635861448933617),
                numpy.float64(0.01802309739033161),
                numpy.float64(-0.0027212475521149293),
                numpy.float64(-0.0029556839549213453),
                numpy.float64(0.0011923366103326891),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8293191505933152),
                numpy.float64(-5.230817347646406e-17),
                numpy.float64(0.44144831841852694),
                numpy.float64(-2.4544001038480764e-17),
                numpy.float64(-0.42765305846794793),
                numpy.float64(0.12904316078770736),
                numpy.float64(0.08004573848264865),
                numpy.float64(-0.06973067189814203),
                numpy.float64(0.0011716661811227705),
                numpy.float64(0.016278240050707268),
                numpy.float64(-0.004193790364437106),
                numpy.float64(-0.002261987497855684),
                numpy.float64(0.0013115869272624994),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.855271810442917),
                numpy.float64(2.408220487416574e-17),
                numpy.float64(0.3895767736555282),
                numpy.float64(2.6589654387919577e-17),
                numpy.float64(-0.40175104783226345),
                numpy.float64(0.1463449208328384),
                numpy.float64(0.058457916139622396),
                numpy.float64(-0.06801736665747256),
                numpy.float64(0.00779219223545537),
                numpy.float64(0.013898697352542287),
                numpy.float64(-0.005253103720461633),
                numpy.float64(-0.0014986911406985116),
                numpy.float64(0.0012774312060832883),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.87808757515181),
                numpy.float64(-9.742641426534761e-18),
                numpy.float64(0.3411248209397411),
                numpy.float64(-1.9825619606459928e-17),
                numpy.float64(-0.37310527290284184),
                numpy.float64(0.15834765451174182),
                numpy.float64(0.03777205073999801),
                numpy.float64(-0.0640295685523336),
                numpy.float64(0.013271566264402908),
                numpy.float64(0.011097771095018054),
                numpy.float64(-0.005878016182988869),
                numpy.float64(-0.0007294291469307249),
                numpy.float64(0.001035797536958629),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8979896092070178),
                numpy.float64(3.060860044145155e-17),
                numpy.float64(0.29637438049741344),
                numpy.float64(2.253685629340513e-17),
                numpy.float64(-0.3426828774501343),
                numpy.float64(0.16535992453534076),
                numpy.float64(0.018628919444740964),
                numpy.float64(-0.058223852604058685),
                numpy.float64(0.017472731279515433),
                numpy.float64(0.008090581065235367),
                numpy.float64(-0.006082775779563283),
                numpy.float64(-1.0835204079020857e-5),
                numpy.float64(0.0010587812899098355),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9152150038717323),
                numpy.float64(-1.8563628698215164e-17),
                numpy.float64(0.2554906857827891),
                numpy.float64(-1.457627040514996e-17),
                numpy.float64(-0.3113792732977742),
                numpy.float64(0.16783209762684523),
                numpy.float64(0.0015204066079021223),
                numpy.float64(-0.05109082750971119),
                numpy.float64(0.02035020690633064),
                numpy.float64(0.005078250724814235),
                numpy.float64(-0.005908029996299262),
                numpy.float64(0.0006118670459092145),
                numpy.float64(0.000897809535437563),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9300077967861194),
                numpy.float64(4.6296542870443025e-17),
                numpy.float64(0.21853276425487758),
                numpy.float64(2.7544650788997773e-20),
                numpy.float64(-0.27999510420156193),
                numpy.float64(0.16631823008720834),
                numpy.float64(-0.01321591474891429),
                numpy.float64(-0.04312231271764647),
                numpy.float64(0.02194106452379336),
                numpy.float64(0.002235221218138711),
                numpy.float64(-0.005417124454081887),
                numpy.float64(0.0011069725720653616),
                numpy.float64(0.0004861926098689329),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9426127272442784),
                numpy.float64(4.8224056333029016e-17),
                numpy.float64(0.18546634817174812),
                numpy.float64(8.905622941256261e-18),
                numpy.float64(-0.24922040535578655),
                numpy.float64(0.16143783040730947),
                numpy.float64(-0.025392573852992806),
                numpy.float64(-0.03478284067658706),
                numpy.float64(0.022351167107478642),
                numpy.float64(-0.00029962202628082483),
                numpy.float64(-0.004688910460322535),
                numpy.float64(0.001457490391999359),
                numpy.float64(0.0004529035103457462),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.953269851028023),
                numpy.float64(3.430426300327081e-17),
                numpy.float64(0.1561783235545816),
                numpy.float64(9.33577008225638e-18),
                numpy.float64(-0.21962576749863041),
                numpy.float64(0.15383971584510553),
                numpy.float64(-0.03495996103730369),
                numpy.float64(-0.02648693667037841),
                numpy.float64(0.021738407647358682),
                numpy.float64(-0.002427767365469422),
                numpy.float64(-0.0038045099058584284),
                numpy.float64(0.0016601625181429539),
                numpy.float64(0.0001292032030203523),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9622100841994912),
                numpy.float64(1.3548986450372004e-17),
                numpy.float64(0.13049187367280632),
                numpy.float64(1.2607587173690501e-17),
                numpy.float64(-0.1916599394569343),
                numpy.float64(0.14416973282731277),
                numpy.float64(-0.041988001059426926),
                numpy.float64(-0.018582969226069095),
                numpy.float64(0.020294712334774027),
                numpy.float64(-0.00409201387751451),
                numpy.float64(-0.0028463686171492156),
                numpy.float64(0.0017239422927793457),
                numpy.float64(1.4250992538435711e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9696516951398422),
                numpy.float64(4.4692030216931144e-17),
                numpy.float64(0.10818156296067483),
                numpy.float64(5.995816476600136e-18),
                numpy.float64(-0.16565301828353335),
                numpy.float64(0.13304360184421538),
                numpy.float64(-0.04664383490072037),
                numpy.float64(-0.011343731676756912),
                numpy.float64(0.018228385481794316),
                numpy.float64(-0.005274029678852971),
                numpy.float64(-0.0018869009775373462),
                numpy.float64(0.001667059017674654),
                numpy.float64(-0.0002586111368798296),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9757977205900914),
                numpy.float64(-5.1573321281900887e-17),
                numpy.float64(0.08898772635666956),
                numpy.float64(5.780535233273067e-18),
                numpy.float64(-0.14182418888094211),
                numpy.float64(0.12102562523377784),
                numpy.float64(-0.04916756548120446),
                numpy.float64(-0.0049633645760527685),
                numpy.float64(0.015748138273018922),
                numpy.float64(-0.005989273343966133),
                numpy.float64(-0.000988300629139287),
                numpy.float64(0.0015141608817521692),
                numpy.float64(-0.000287361509989531),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.980834245966551),
                numpy.float64(-4.7678984155136993e-17),
                numpy.float64(0.07262966550325482),
                numpy.float64(-3.940326385427825e-18),
                numpy.float64(-0.12029288348976579),
                numpy.float64(0.10861350368553148),
                numpy.float64(-0.049847929909705956),
                numpy.float64(0.00044020245937437393),
                numpy.float64(0.013049752988174594),
                numpy.float64(-0.006280139333535114),
                numpy.float64(-0.00019613475362730608),
                numpy.float64(0.0012930229943670848),
                numpy.float64(-0.00034357916209102577),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9849294635082112),
                numpy.float64(-4.710631256532788e-17),
                numpy.float64(0.058817295576895814),
                numpy.float64(-2.5495183341043374e-18),
                numpy.float64(-0.10109222677278967),
                numpy.float64(0.09622907798485623),
                numpy.float64(-0.04899945496899889),
                numpy.float64(0.004818401895694775),
                numpy.float64(0.01030597863931236),
                numpy.float64(-0.006208210106350398),
                numpy.float64(0.00045909407090058294),
                numpy.float64(0.001031699310771528),
                numpy.float64(-0.00040835741667979747),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9882334039122952),
                numpy.float64(5.001880596079522e-17),
                numpy.float64(0.04726102471937753),
                numpy.float64(2.5211450757167975e-18),
                numpy.float64(-0.08418370028139123),
                numpy.float64(0.0842144691776929),
                numpy.float64(-0.046942278184232716),
                numpy.float64(0.008182032452990678),
                numpy.float64(0.007659859030276094),
                numpy.float64(-0.005846424150487993),
                numpy.float64(0.0009621409961894194),
                numpy.float64(0.0007560278389360835),
                numpy.float64(-0.00046089889023732895),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9908782275068627),
                numpy.float64(-4.0938513639932354e-17),
                numpy.float64(0.03767977408681665),
                numpy.float64(1.694855154827125e-19),
                numpy.float64(-0.0694720834725682),
                numpy.float64(0.07283284457275951),
                numpy.float64(-0.04398541743300685),
                numpy.float64(0.010589391985076283),
                numpy.float64(0.00522138086772673),
                numpy.float64(-0.005271832797561252),
                numpy.float64(0.0013110716268969651),
                numpy.float64(0.00048804631937127336),
                numpy.float64(-0.00039505451114046377),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9929789587439347),
                numpy.float64(-2.918167630846621e-17),
                numpy.float64(0.029807154664801726),
                numpy.float64(-1.5568042234373692e-18),
                numpy.float64(-0.05681988857977829),
                numpy.float64(0.06227289018186765),
                numpy.float64(-0.040413885594675104),
                numpy.float64(0.012133720711465937),
                numpy.float64(0.0030670678117593066),
                numpy.float64(-0.0045594379067399465),
                numpy.float64(0.0015156046285621002),
                numpy.float64(0.00024474877128422386),
                numpy.float64(-0.0003535437571674163),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9946345516338942),
                numpy.float64(3.825385811386865e-17),
                numpy.float64(0.0233959037616083),
                numpy.float64(-1.1956973466655806e-18),
                numpy.float64(-0.04606068553066634),
                numpy.float64(0.052656015171796786),
                numpy.float64(-0.03647970309116008),
                numpy.float64(0.012930961632870105),
                numpy.float64(0.001241977196932724),
                numpy.float64(-0.003777412845163376),
                numpy.float64(0.001593117420847628),
                numpy.float64(3.7799100882212694e-5),
                numpy.float64(-0.000321121447944452),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.995929182294753),
                numpy.float64(-1.9340951146803594e-17),
                numpy.float64(0.01822074817020377),
                numpy.float64(1.4360218356600377e-19),
                numpy.float64(-0.037010894720726405),
                numpy.float64(0.04404533721091573),
                numpy.float64(-0.03239658069794573),
                numpy.float64(0.013108620653907724),
                numpy.float64(-0.0002365403351639185),
                numpy.float64(-0.0029838225287697195),
                numpy.float64(0.0015658595165082016),
                numpy.float64(-0.00012636621925991295),
                numpy.float64(-0.00020770736788625245),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9969336766479546),
                numpy.float64(-5.017015444315155e-17),
                numpy.float64(0.014079902896030647),
                numpy.float64(-7.51352614649508e-19),
                numpy.float64(-0.029479796688564167),
                numpy.float64(0.03645558191244391),
                numpy.float64(-0.02833783841839908),
                numpy.float64(0.012796265101792516),
                numpy.float64(-0.001373969780617074),
                numpy.float64(-0.0022248017040025943),
                numpy.float64(0.0014589737667725282),
                numpy.float64(-0.0002459551591898565),
                numpy.float64(-0.00015904373031395158),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.997706995124218),
                numpy.float64(4.0190582789337367e-17),
                numpy.float64(0.01079543602048126),
                numpy.float64(6.77821293574322e-20),
                numpy.float64(-0.023277658919162714),
                numpy.float64(0.029863156022802633),
                numpy.float64(-0.0244369954473712),
                numpy.float64(0.012117961766609377),
                numpy.float64(-0.002193252880033858),
                numpy.float64(-0.0015340287770274224),
                numpy.float64(0.001296898145257135),
                numpy.float64(-0.0003229194526614703),
                numpy.float64(-8.280876868854052e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9982977108714055),
                numpy.float64(-7.046511901490453e-18),
                numpy.float64(0.0082127346369952),
                numpy.float64(-3.5736982226749876e-19),
                numpy.float64(-0.018222004975833102),
                numpy.float64(0.024215804147754715),
                numpy.float64(-0.02079040606779711),
                numpy.float64(0.011186744140927293),
                numpy.float64(-0.002729421254585703),
                numpy.float64(-0.0009332525910657416),
                numpy.float64(0.0011025593679461507),
                numpy.float64(-0.00036195282565282255),
                numpy.float64(-4.3019259305982166e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9987454324070189),
                numpy.float64(-4.147814258111946e-17),
                numpy.float64(0.006199297344630792),
                numpy.float64(-4.2643460122139915e-19),
                numpy.float64(-0.014142147067438994),
                numpy.float64(0.019441416216853195),
                numpy.float64(-0.017461316349862623),
                numpy.float64(0.010101026304261324),
                numpy.float64(-0.0030246377405606993),
                numpy.float64(-0.00043359074943514575),
                numpy.float64(0.0008954350245159138),
                numpy.float64(-0.0003694670166433461),
                numpy.float64(3.166136508973715e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999082135181434),
                numpy.float64(-1.7166296433587042e-17),
                numpy.float64(0.004643059175781671),
                numpy.float64(-9.866174496489198e-20),
                numpy.float64(-0.010882169943238292),
                numpy.float64(0.015455704144382599),
                numpy.float64(-0.01448476331311532),
                numpy.float64(0.008942754362779437),
                numpy.float64(-0.0031239233049476685),
                numpy.float64(-3.73144129513475e-5),
                numpy.float64(0.0006912859544891772),
                numpy.float64(-0.00035267713744464147),
                numpy.float64(3.859937012225796e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9993333785911928),
                numpy.float64(4.372518373929843e-17),
                numpy.float64(0.003450428596225912),
                numpy.float64(-1.1747269200152112e-20),
                numpy.float64(-0.008302593809668602),
                numpy.float64(0.012168601370934739),
                numpy.float64(-0.011872817254511607),
                numpy.float64(0.007777006196218061),
                numpy.float64(-0.003071722464028773),
                numpy.float64(0.00026014098124109214),
                numpy.float64(0.000501748131901233),
                numpy.float64(-0.00031880751790303795),
                numpy.float64(5.9226636213430095e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9995193952912413),
                numpy.float64(5.313457041124094e-17),
                numpy.float64(0.002544186504014999),
                numpy.float64(3.532167737331836e-20),
                numpy.float64(-0.006280960431787028),
                numpy.float64(0.009489351875977816),
                numpy.float64(-0.00961976524465012),
                numpy.float64(0.006652712616308303),
                numpy.float64(-0.002909357352632074),
                numpy.float64(0.0004681567715156792),
                numpy.float64(0.0003344868066011511),
                numpy.float64(-0.0002745082864160398),
                numpy.float64(7.851943525995708e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9996560480693127),
                numpy.float64(-1.0508356077929152e-17),
                numpy.float64(0.0018613666092924912),
                numpy.float64(8.860326760810848e-20),
                numpy.float64(-0.004711584229771619),
                numpy.float64(0.007330342851308776),
                numpy.float64(-0.0077069370945949634),
                numpy.float64(0.005604170952885841),
                numpy.float64(-0.002673336021797425),
                numpy.float64(0.0005990683812915124),
                numpy.float64(0.00019376572506194835),
                numpy.float64(-0.00022547554321977165),
                numpy.float64(7.738307820068775e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999755656079938),
                numpy.float64(-2.1409383859497868e-17),
                numpy.float64(0.0013512072527285962),
                numpy.float64(-2.89281860561762e-20),
                numpy.float64(-0.003504693811764796),
                numpy.float64(0.00560979729860043),
                numpy.float64(-0.006106974601035084),
                numpy.float64(0.004653046958984305),
                numpy.float64(-0.002394420287353476),
                numpy.float64(0.0006665681608999105),
                numpy.float64(8.085978422644995e-5),
                numpy.float64(-0.00017623877018086809),
                numpy.float64(7.798533091925995e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999827697014685),
                numpy.float64(-3.210212232267832e-17),
                numpy.float64(0.000973238074460229),
                numpy.float64(2.560916324173374e-20),
                numpy.float64(-0.002585163635284983),
                numpy.float64(0.004253481245997084),
                numpy.float64(-0.0047874335680788156),
                numpy.float64(0.0038106037922707083),
                numpy.float64(-0.0020973231547328245),
                numpy.float64(0.0006844318814606697),
                numpy.float64(-5.0807753487695714e-6),
                numpy.float64(-0.00013011907387648706),
                numpy.float64(7.06341395290104e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9998793950076307),
                numpy.float64(3.0072178652839734e-17),
                numpy.float64(0.0006955418854785986),
                numpy.float64(-1.0795673242855666e-20),
                numpy.float64(-0.00189100450114494),
                numpy.float64(0.0031955983631656738),
                numpy.float64(-0.003713681691212764),
                numpy.float64(0.003079949330227276),
                numpy.float64(-0.0018008889643798714),
                numpy.float64(0.0006655835908151922),
                numpy.float64(-6.648242090632256e-5),
                numpy.float64(-8.9292732217104e-5),
                numpy.float64(5.972227858175156e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999162059806266),
                numpy.float64(-5.6594327549056655e-18),
                numpy.float64(0.0004932130511370392),
                numpy.float64(-1.5573297248431527e-20),
                numpy.float64(-0.0013717487984748903),
                numpy.float64(0.0023790465467931825),
                numpy.float64(-0.0028511120046425275),
                numpy.float64(0.0024581481411088285),
                numpy.float64(-0.0015186116382049375),
                numpy.float64(0.0006214805662201333),
                numpy.float64(-0.00010670610315337913),
                numpy.float64(-5.4936142381172984e-5),
                numpy.float64(4.939094985242067e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999422129760188),
                numpy.float64(-1.6372867032754558e-17),
                numpy.float64(0.0003470187222490307),
                numpy.float64(4.295332397453764e-21),
                numpy.float64(-0.0009868344913956811),
                numpy.float64(0.0017552008158546381),
                numpy.float64(-0.0021667313295777994),
                numpy.float64(0.0019380966426213778),
                numpy.float64(-0.0012593590886663254),
                numpy.float64(0.0005617777179100752),
                numpy.float64(-0.00012952538372255651),
                numpy.float64(-2.742275106081623e-5),
                numpy.float64(3.830525079336569e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999604440533668),
                numpy.float64(9.99729564404695e-18),
                numpy.float64(0.00024225811122990462),
                numpy.float64(-9.718856555789717e-21),
                numpy.float64(-0.0007040626357619103),
                numpy.float64(0.0012833686530454023),
                numpy.float64(-0.0016302075287023272),
                numpy.float64(0.0015101056561878732),
                numpy.float64(-0.001028192847552423),
                numpy.float64(0.000494218344998882),
                numpy.float64(-0.00013875263729914633),
                numpy.float64(-6.523715745997859e-6),
                numpy.float64(2.8128295964655838e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999731247687527),
                numpy.float64(-2.210143202949384e-17),
                numpy.float64(0.0001678072892336618),
                numpy.float64(-6.915929814651902e-21),
                numpy.float64(-0.0004981778899124335),
                numpy.float64(0.0009300413107071396),
                numpy.float64(-0.0012144707739431594),
                numpy.float64(0.0011631716508322173),
                numpy.float64(-0.0008271964071157614),
                numpy.float64(0.0004246942092645108),
                numpy.float64(-0.00013794560459842132),
                numpy.float64(8.394780292055308e-6),
                numpy.float64(1.9243267097420077e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999818763079931),
                numpy.float64(2.908531764396328e-17),
                numpy.float64(0.00011533215079327149),
                numpy.float64(-2.3581015435846788e-21),
                numpy.float64(-0.0003496005820921042),
                numpy.float64(0.0006680404593800386),
                numpy.float64(-0.0008959652938837555),
                numpy.float64(0.0008859457810093329),
                numpy.float64(-0.0006562503047329105),
                numpy.float64(0.0003574201923793585),
                numpy.float64(-0.00013023219852055637),
                numpy.float64(1.8201713147647287e-5),
                numpy.float64(1.2027591607749e-5),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999878691717033),
                numpy.float64(1.0270469089920072e-18),
                numpy.float64(7.864969354836206e-5),
                numpy.float64(2.464753154727219e-21),
                numpy.float64(-0.00024332248941524515),
                numpy.float64(0.00047563606990282386),
                numpy.float64(-0.0006546420491591504),
                numpy.float64(0.0006674287148553567),
                numpy.float64(-0.0005137146491674222),
                numpy.float64(0.0002951754765356739),
                numpy.float64(-0.0001182179824354535),
                numpy.float64(2.3859780392711563e-5),
                numpy.float64(6.217162375884345e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999919410390806),
                numpy.float64(-5.4621965193900443e-17),
                numpy.float64(5.3217044645069545e-5),
                numpy.float64(-1.6048742571070377e-21),
                numpy.float64(-0.00016796629716100075),
                numpy.float64(0.00033569006872791695),
                numpy.float64(-0.00047377212399090176),
                numpy.float64(0.0004974302859140952),
                numpy.float64(-0.00039699888026326654),
                numpy.float64(0.00023957215056883297),
                numpy.float64(-0.00010396618726800053),
                numpy.float64(2.6322812758488905e-5),
                numpy.float64(1.8568216535628598e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999994686164009),
                numpy.float64(5.18167597373645e-17),
                numpy.float64(3.572823359048896e-5),
                numpy.float64(1.4990733521472071e-21),
                numpy.float64(-0.00011500025186938634),
                numpy.float64(0.00023486196260622924),
                numpy.float64(-0.000339647553779629),
                numpy.float64(0.00036683763670535403),
                numpy.float64(-0.0003030135333120378),
                numpy.float64(0.00019132194657964138),
                numpy.float64(-8.902297431158953e-5),
                numpy.float64(2.6464912173299693e-5),
                numpy.float64(-1.1844442946157754e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999965224480856),
                numpy.float64(-1.4749571628301214e-17),
                numpy.float64(2.3800134528025952e-5),
                numpy.float64(1.3957241298080445e-21),
                numpy.float64(-7.809419142008516e-5),
                numpy.float64(0.00016289766555542805),
                numpy.float64(-0.00024122258541184604),
                numpy.float64(0.0002677353436840041),
                numpy.float64(-0.0002285095093768449),
                numpy.float64(0.00015048116033915775),
                numpy.float64(-7.447525524811031e-5),
                numpy.float64(2.5038779467533053e-5),
                numpy.float64(-3.190121582439501e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999977412324873),
                numpy.float64(4.873468205257551e-17),
                numpy.float64(1.5730928349534887e-5),
                numpy.float64(1.5409839870116668e-21),
                numpy.float64(-5.260029166875728e-5),
                numpy.float64(0.00011201117406176002),
                numpy.float64(-0.0001697352510782734),
                numpy.float64(0.00019341754609742337),
                numpy.float64(-0.00017031723958018115),
                numpy.float64(0.00011666199759415111),
                numpy.float64(-6.102564569048514e-5),
                numpy.float64(2.265819888434816e-5),
                numpy.float64(-4.280078958665337e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999985438768699),
                numpy.float64(-4.700462953739121e-17),
                numpy.float64(1.0316594683789755e-5),
                numpy.float64(8.129982229726273e-22),
                numpy.float64(-3.514090064165885e-5),
                numpy.float64(7.636026364583712e-5),
                numpy.float64(-0.00011833744047461139),
                numpy.float64(0.00013832668355257815),
                numpy.float64(-0.00012550177111921896),
                numpy.float64(8.92051926573931e-5),
                numpy.float64(-4.9070602062687156e-5),
                numpy.float64(1.9797463726960034e-5),
                numpy.float64(-4.746020601359615e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999990683566102),
                numpy.float64(-6.3957813141701844e-18),
                numpy.float64(6.713136195684894e-6),
                numpy.float64(2.0317132170516135e-22),
                numpy.float64(-2.3286191178781976e-5),
                numpy.float64(5.161160503570497e-5),
                numpy.float64(-8.175181375754617e-5),
                numpy.float64(9.794716007816813e-5),
                numpy.float64(-9.145092015586512e-5),
                numpy.float64(6.731364102313918e-5),
                numpy.float64(-3.8776940462033055e-5),
                numpy.float64(1.6802467105602556e-5),
                numpy.float64(-4.754824906299306e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999994084071948),
                numpy.float64(-5.287955197177274e-17),
                numpy.float64(4.334326492453697e-6),
                numpy.float64(-8.805966349279842e-23),
                numpy.float64(-1.530559042647712e-5),
                numpy.float64(3.4587135298180204e-5),
                numpy.float64(-5.596604728535272e-5),
                numpy.float64(6.8675901201763e-5),
                numpy.float64(-6.591297944065697e-5),
                numpy.float64(5.015008159485452e-5),
                numpy.float64(-3.014889874441931e-5),
                numpy.float64(1.3908690700963471e-5),
                numpy.float64(-4.466010989421296e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999996271670344),
                numpy.float64(-1.0116770549509383e-17),
                numpy.float64(2.776673790460922e-6),
                numpy.float64(1.9792002809949018e-22),
                numpy.float64(-9.978671434468939e-6),
                numpy.float64(2.298167571492804e-5),
                numpy.float64(-3.796897473877168e-5),
                numpy.float64(4.7685898473367166e-5),
                numpy.float64(-4.699867261543503e-5),
                numpy.float64(3.6903778271279205e-5),
                numpy.float64(-2.3084595553495247e-5),
                numpy.float64(1.1261933641725842e-5),
                numpy.float64(-3.9890190098314595e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999997668041688),
                numpy.float64(2.823488806204772e-17),
                numpy.float64(1.7649612458161374e-6),
                numpy.float64(8.124320148492641e-23),
                numpy.float64(-6.453139555015252e-6),
                numpy.float64(1.5141207250077471e-5),
                numpy.float64(-2.5528972985712125e-5),
                numpy.float64(3.279376081750053e-5),
                numpy.float64(-3.31596698596316e-5),
                numpy.float64(2.6831971821019523e-5),
                numpy.float64(-1.742046421534925e-5),
                numpy.float64(8.939004324644611e-6),
                numpy.float64(-3.435509103957514e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999855243107),
                numpy.float64(4.462603909116449e-17),
                numpy.float64(1.1131471046977258e-6),
                numpy.float64(-1.5565893834673894e-23),
                numpy.float64(-4.139515795594668e-6),
                numpy.float64(9.891500541679047e-6),
                numpy.float64(-1.7012170221152975e-5),
                numpy.float64(2.233815304236517e-5),
                numpy.float64(-2.3153423482663297e-5),
                numpy.float64(1.9281902470502304e-5),
                numpy.float64(-1.2964696973986705e-5),
                numpy.float64(6.966783979513849e-6),
                numpy.float64(-2.8755194542018915e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999108201417),
                numpy.float64(-5.075128574426339e-17),
                numpy.float64(6.965896584574844e-7),
                numpy.float64(2.1806685008873316e-23),
                numpy.float64(-2.633979646042363e-6),
                numpy.float64(6.407627138245818e-6),
                numpy.float64(-1.1236426842899448e-5),
                numpy.float64(1.5072807459236912e-5),
                numpy.float64(-1.600163724107361e-5),
                numpy.float64(1.3698717477808558e-5),
                numpy.float64(-9.520649904349267e-6),
                numpy.float64(5.338330083287281e-6),
                numpy.float64(-2.34267319819218e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999454743899),
                numpy.float64(-3.1962564982714905e-17),
                numpy.float64(4.3252235464715787e-7),
                numpy.float64(-1.3340600988815114e-23),
                numpy.float64(-1.662507800675013e-6),
                numpy.float64(4.116002121013875e-6),
                numpy.float64(-7.356272309432422e-6),
                numpy.float64(1.0075468040172826e-5),
                numpy.float64(-1.0947520809004364e-5),
                numpy.float64(9.623801088791659e-6),
                numpy.float64(-6.90197621622154e-6),
                numpy.float64(4.025878033135388e-6),
                numpy.float64(-1.8665555278309598e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999669144919),
                numpy.float64(2.6246394968433352e-17),
                numpy.float64(2.6646929256805534e-7),
                numpy.float64(1.5107753372256815e-23),
                numpy.float64(-1.0408956740939663e-6),
                numpy.float64(2.6218427204302453e-6),
                numpy.float64(-4.773821338642149e-6),
                numpy.float64(6.6725430261112096e-6),
                numpy.float64(-7.4151880419146845e-6),
                numpy.float64(6.687177358658533e-6),
                numpy.float64(-4.941477783647922e-6),
                numpy.float64(2.9906587918173344e-6),
                numpy.float64(-1.4575855317411851e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999800760249),
                numpy.float64(-4.556523641830476e-17),
                numpy.float64(1.6288941126971486e-7),
                numpy.float64(-5.980192875234388e-24),
                numpy.float64(-6.464673509766808e-7),
                numpy.float64(1.6561483957024756e-6),
                numpy.float64(-3.0709303557301735e-6),
                numpy.float64(4.378257421511885e-6),
                numpy.float64(-4.973154951453917e-6),
                numpy.float64(4.5967590738662325e-6),
                numpy.float64(-3.4951720526049305e-6),
                numpy.float64(2.18993390678216e-6),
                numpy.float64(-1.1161371959033597e-6),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999880927197),
                numpy.float64(-1.8702299092658855e-17),
                numpy.float64(9.879742207762262e-8),
                numpy.float64(-3.741112553169418e-24),
                numpy.float64(-3.9827710775041617e-7),
                numpy.float64(1.0374372530532995e-6),
                numpy.float64(-1.9583254272687898e-6),
                numpy.float64(2.8465685759550403e-6),
                numpy.float64(-3.302856409806982e-6),
                numpy.float64(3.1264274696414405e-6),
                numpy.float64(-2.4430981431723256e-6),
                numpy.float64(1.5816515779964926e-6),
                numpy.float64(-8.405046870562026e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999929377165),
                numpy.float64(1.0646714865243358e-17),
                numpy.float64(5.9457335925349e-8),
                numpy.float64(-7.656688029168518e-25),
                numpy.float64(-2.4340346894439743e-7),
                numpy.float64(6.444695220189138e-7),
                numpy.float64(-1.2380140632345112e-6),
                numpy.float64(1.833907172253261e-6),
                numpy.float64(-2.172382078079758e-6),
                numpy.float64(2.104265884551999e-6),
                numpy.float64(-1.688074883995102e-6),
                numpy.float64(1.1272651951327977e-6),
                numpy.float64(-6.224103128442866e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999958430827),
                numpy.float64(-5.1105692389235515e-17),
                numpy.float64(3.550359688601742e-8),
                numpy.float64(-1.291107871950293e-24),
                numpy.float64(-1.475618245575099e-7),
                numpy.float64(3.9703468991605286e-7),
                numpy.float64(-7.759004401294025e-7),
                numpy.float64(1.170824074979235e-6),
                numpy.float64(-1.4151724028479614e-6),
                numpy.float64(1.4017490321921978e-6),
                numpy.float64(-1.153254083454893e-6),
                numpy.float64(7.931687404162969e-7),
                numpy.float64(-4.5400418470894667e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999975717743),
                numpy.float64(4.856913215653653e-17),
                numpy.float64(2.103518500446255e-8),
                numpy.float64(-1.2041171177290759e-24),
                numpy.float64(-8.874218673757637e-8),
                numpy.float64(2.425756718645814e-7),
                numpy.float64(-4.821023289268359e-7),
                numpy.float64(7.407749786840834e-7),
                numpy.float64(-9.131541926643002e-7),
                numpy.float64(9.243015137324498e-7),
                numpy.float64(-7.791734979961584e-7),
                numpy.float64(5.511799762635981e-7),
                numpy.float64(-3.263984133959187e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999985923458),
                numpy.float64(6.057766396269648e-18),
                numpy.float64(1.2365947332641483e-8),
                numpy.float64(5.62380342969501e-26),
                numpy.float64(-5.294171201787135e-8),
                numpy.float64(1.4698248727343754e-7),
                numpy.float64(-2.969871494804146e-7),
                numpy.float64(4.644957474356383e-7),
                numpy.float64(-5.836775663409564e-7),
                numpy.float64(6.033682018582975e-7),
                numpy.float64(-5.207188545603283e-7),
                numpy.float64(3.784018885421441e-7),
                numpy.float64(-2.3133963224640524e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999999190177),
                numpy.float64(-2.5596823360304443e-17),
                numpy.float64(7.2129932093973484e-9),
                numpy.float64(2.0081259781955351e-25),
                numpy.float64(-3.133143925331973e-8),
                numpy.float64(8.832629510125586e-8),
                numpy.float64(-1.813898590886245e-7),
                numpy.float64(2.8866699173214414e-7),
                numpy.float64(-3.6959511927445265e-7),
                numpy.float64(3.8996348174399145e-7),
                numpy.float64(-3.4427713888648256e-7),
                numpy.float64(2.567270488282499e-7),
                numpy.float64(-1.6173687888445028e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999995376515),
                numpy.float64(9.946672245108492e-18),
                numpy.float64(4.174560202692546e-9),
                numpy.float64(1.2543421420370858e-25),
                numpy.float64(-1.839415589311403e-8),
                numpy.float64(5.264131286844631e-8),
                numpy.float64(-1.0984400711561227e-7),
                numpy.float64(1.7780766874936516e-7),
                numpy.float64(-2.3186327817793679e-7),
                numpy.float64(2.4956398570085795e-7),
                numpy.float64(-2.2522543779961078e-7),
                numpy.float64(1.7217139951819234e-7),
                numpy.float64(-1.116192759212953e-7),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999997380418),
                numpy.float64(1.7849427279939702e-17),
                numpy.float64(2.3972482380938224e-9),
                numpy.float64(-1.821389838969259e-25),
                numpy.float64(-1.0712703063981768e-8),
                numpy.float64(3.1115845132072645e-8),
                numpy.float64(-6.595356544565215e-8),
                numpy.float64(1.0855724474281958e-7),
                numpy.float64(-1.4411744500876636e-7),
                numpy.float64(1.5816001880545053e-7),
                numpy.float64(-1.4581212622283768e-7),
                numpy.float64(1.1416203873294695e-7),
                numpy.float64(-7.607507127640279e-8),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999999852709),
                numpy.float64(2.6069552226151958e-17),
                numpy.float64(1.3659108726823263e-9),
                numpy.float64(4.867090411288196e-26),
                numpy.float64(-6.189283641841791e-9),
                numpy.float64(1.8241490710497117e-8),
                numpy.float64(-3.926528284369444e-8),
                numpy.float64(6.56958779745936e-8),
                numpy.float64(-8.875740691376364e-8),
                numpy.float64(9.926718865588129e-8),
                numpy.float64(-9.343169989440512e-8),
                numpy.float64(7.48589752861502e-8),
                numpy.float64(-5.120521952032898e-8),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999178136),
                numpy.float64(3.74804937014359e-17),
                numpy.float64(7.722159902913873e-10),
                numpy.float64(-7.404923563015837e-27),
                numpy.float64(-3.54736720540106e-9),
                numpy.float64(1.060640673643961e-8),
                numpy.float64(-2.3179134737628933e-8),
                numpy.float64(3.940973808243467e-8),
                numpy.float64(-5.416505883069016e-8),
                numpy.float64(6.17083149768262e-8),
                numpy.float64(-5.926136481395232e-8),
                numpy.float64(4.8552191182577656e-8),
                numpy.float64(-3.405536865175969e-8),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999544906),
                numpy.float64(-1.947943280939843e-17),
                numpy.float64(4.3317391172146926e-10),
                numpy.float64(-2.2782948134383303e-26),
                numpy.float64(-2.016966026453091e-9),
                numpy.float64(6.1166074032049394e-9),
                numpy.float64(-1.3567904601769714e-8),
                numpy.float64(2.3435240115360257e-8),
                numpy.float64(-3.275533769696853e-8),
                numpy.float64(3.799644206076212e-8),
                numpy.float64(-3.7211242950823e-8),
                numpy.float64(3.1152308960305e-8),
                numpy.float64(-2.2385379059403645e-8),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999999974992),
                numpy.float64(1.1183070185240909e-17),
                numpy.float64(2.4109759042890555e-10),
                numpy.float64(7.165971754354207e-27),
                numpy.float64(-1.137679254836398e-9),
                numpy.float64(3.4985834590280605e-9),
                numpy.float64(-7.875243930366698e-9),
                numpy.float64(1.3814947891215836e-8),
                numpy.float64(-1.9629696734447733e-8),
                numpy.float64(2.317574001364728e-8),
                numpy.float64(-2.313377565073227e-8),
                numpy.float64(1.977676184969275e-8),
                numpy.float64(-1.4544619327658281e-8),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999863626),
                numpy.float64(4.567551376708713e-17),
                numpy.float64(1.3314673504276346e-10),
                numpy.float64(6.535240170756893e-27),
                numpy.float64(-6.366078269232128e-10),
                numpy.float64(1.984805203302296e-9),
                numpy.float64(-4.532722330170868e-9),
                numpy.float64(8.073389902285575e-9),
                numpy.float64(-1.1658239199122582e-8),
                numpy.float64(1.4003735813579876e-8),
                numpy.float64(-1.4240651694587181e-8),
                numpy.float64(1.2424099596222878e-8),
                numpy.float64(-9.344387934569763e-9),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.99999999999262),
                numpy.float64(-1.0466538552704496e-17),
                numpy.float64(7.295839090666561e-11),
                numpy.float64(-5.336928555561432e-27),
                numpy.float64(-3.533922059541615e-10),
                numpy.float64(1.1168428680906498e-9),
                numpy.float64(-2.5870564191729225e-9),
                numpy.float64(4.677368956162913e-9),
                numpy.float64(-6.862120246463073e-9),
                numpy.float64(8.383014596551928e-9),
                numpy.float64(-8.68085618975237e-9),
                numpy.float64(7.724593655125848e-9),
                numpy.float64(-5.936934192430349e-9),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999960367),
                numpy.float64(1.1657490856234954e-17),
                numpy.float64(3.966678910279714e-11),
                numpy.float64(7.267119094359454e-28),
                numpy.float64(-1.9461518403559842e-10),
                numpy.float64(6.233315680816724e-10),
                numpy.float64(-1.4642385249388923e-9),
                numpy.float64(2.6865686376258555e-9),
                numpy.float64(-4.003195517993286e-9),
                numpy.float64(4.971956400399954e-9),
                numpy.float64(-5.240590122471571e-9),
                numpy.float64(4.753778903046029e-9),
                numpy.float64(-3.73106745538556e-9),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999978879),
                numpy.float64(-3.653553710292894e-17),
                numpy.float64(2.1398627641375963e-11),
                numpy.float64(-1.184483117136375e-27),
                numpy.float64(-1.0632443109308679e-10),
                numpy.float64(3.450668021150744e-10),
                numpy.float64(-8.218338594738295e-10),
                numpy.float64(1.5298747568870533e-9),
                numpy.float64(-2.3146993693989898e-9),
                numpy.float64(2.921786278251705e-9),
                numpy.float64(-3.1334008283890845e-9),
                numpy.float64(2.896027048096999e-9),
                numpy.float64(-2.3197188030082912e-9),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999999998883),
                numpy.float64(-9.148196792145288e-18),
                numpy.float64(1.145385999966885e-11),
                numpy.float64(-4.688921042900047e-28),
                numpy.float64(-5.762723312333389e-11),
                numpy.float64(1.8947339110109356e-10),
                numpy.float64(-4.5743492178104087e-10),
                numpy.float64(8.637457638964819e-10),
                numpy.float64(-1.3265909785587057e-9),
                numpy.float64(1.701318104413752e-9),
                numpy.float64(-1.8556705573120467e-9),
                numpy.float64(1.7466689998810825e-9),
                numpy.float64(-1.4269808127280432e-9),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999994138),
                numpy.float64(-1.8065376341639343e-17),
                numpy.float64(6.083099127704228e-12),
                numpy.float64(-3.143940230413482e-28),
                numpy.float64(-3.09857861817434e-11),
                numpy.float64(1.0319486586614502e-10),
                numpy.float64(-2.5249582860901483e-10),
                numpy.float64(4.835017917412402e-10),
                numpy.float64(-7.536135292630648e-10),
                numpy.float64(9.816556962824758e-10),
                numpy.float64(-1.0885891271768286e-9),
                numpy.float64(1.0430470317751503e-9),
                numpy.float64(-8.68633764580037e-10),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999996947),
                numpy.float64(1.1858338113178907e-17),
                numpy.float64(3.20556797853678e-12),
                numpy.float64(1.3410256670952878e-28),
                numpy.float64(-1.6528709889330267e-11),
                numpy.float64(5.574891758498438e-11),
                numpy.float64(-1.3821810818573476e-10),
                numpy.float64(2.6835017329424585e-10),
                numpy.float64(-4.2436869795924824e-10),
                numpy.float64(5.612921078305618e-10),
                numpy.float64(-6.326048045132622e-10),
                numpy.float64(6.167660518532538e-10),
                numpy.float64(-5.233073943737663e-10),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999998422),
                numpy.float64(-1.9944838376115e-17),
                numpy.float64(1.6760700398339795e-12),
                numpy.float64(-3.929218372593188e-29),
                numpy.float64(-8.746990520383577e-12),
                numpy.float64(2.987354783884356e-11),
                numpy.float64(-7.503562538522275e-11),
                numpy.float64(1.4767480390556136e-10),
                numpy.float64(-2.368831273985024e-10),
                numpy.float64(3.1804837402011234e-10),
                numpy.float64(-3.6419327718819073e-10),
                numpy.float64(3.6115676447490904e-10),
                numpy.float64(-3.12050043842646e-10),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999191),
                numpy.float64(1.5280825301114363e-17),
                numpy.float64(8.695336818231108e-13),
                numpy.float64(4.985571391287015e-29),
                numpy.float64(-4.592224757128302e-12),
                numpy.float64(1.5878613438420325e-11),
                numpy.float64(-4.039872202514024e-11),
                numpy.float64(8.05787164063805e-11),
                numpy.float64(-1.3107912272482422e-10),
                numpy.float64(1.786032507258423e-10),
                numpy.float64(-2.0772384577999934e-10),
                numpy.float64(2.0944157108231606e-10),
                numpy.float64(-1.8419798236164073e-10),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999588),
                numpy.float64(6.605527457311441e-18),
                numpy.float64(4.4759758010555483e-13),
                numpy.float64(-5.911871135238578e-30),
                numpy.float64(-2.3918495686890573e-12),
                numpy.float64(8.371764895069656e-12),
                numpy.float64(-2.157102613946313e-11),
                numpy.float64(4.3596538999721275e-11),
                numpy.float64(-7.19040614129905e-11),
                numpy.float64(9.940174275961944e-11),
                numpy.float64(-1.1738657422447427e-10),
                numpy.float64(1.202964482335722e-10),
                numpy.float64(-1.0764250133376075e-10),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999792),
                numpy.float64(-3.743586317064651e-17),
                numpy.float64(2.286104743914014e-13),
                numpy.float64(1.4073315682559187e-31),
                numpy.float64(-1.2359253771785131e-12),
                numpy.float64(4.3782775554406484e-12),
                numpy.float64(-1.142305639133115e-11),
                numpy.float64(2.3388876235675108e-11),
                numpy.float64(-3.910255565381019e-11),
                numpy.float64(5.4830572038744475e-11),
                numpy.float64(-6.57278674545509e-11),
                numpy.float64(6.843756543265486e-11),
                numpy.float64(-6.228095542692432e-11),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999896),
                numpy.float64(1.2589137041175947e-17),
                numpy.float64(1.158541497248798e-13),
                numpy.float64(-3.2583310322604964e-30),
                numpy.float64(-6.335773813079361e-13),
                numpy.float64(2.2712994861045232e-12),
                numpy.float64(-5.9993920718844395e-12),
                numpy.float64(1.2442280344102387e-11),
                numpy.float64(-2.108140231193993e-11),
                numpy.float64(2.997716691007519e-11),
                numpy.float64(-3.6466986755756406e-11),
                numpy.float64(3.856695951498228e-11),
                numpy.float64(-3.5681742578819605e-11),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999948),
                numpy.float64(3.4199697582877584e-17),
                numpy.float64(5.825512492064299e-14),
                numpy.float64(-2.029295142173101e-30),
                numpy.float64(-3.2222365971730627e-13),
                numpy.float64(1.1687813702307294e-12),
                numpy.float64(-3.125003090474249e-12),
                numpy.float64(6.563434945469471e-12),
                numpy.float64(-1.1267999014942138e-11),
                numpy.float64(1.624469597061292e-11),
                numpy.float64(-2.004881113036987e-11),
                numpy.float64(2.1529850363752784e-11),
                numpy.float64(-2.0242620322731056e-11),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999974),
                numpy.float64(-4.769275702781805e-18),
                numpy.float64(2.90645602176912e-14),
                numpy.float64(-2.3305707992840653e-30),
                numpy.float64(-1.6257988371771005e-13),
                numpy.float64(5.965992962895168e-13),
                numpy.float64(-1.6144203622382294e-12),
                numpy.float64(3.4332857824002007e-12),
                numpy.float64(-5.971135347728781e-12),
                numpy.float64(8.725679591159125e-12),
                numpy.float64(-1.0922795689886128e-11),
                numpy.float64(1.1906814109639391e-11),
                numpy.float64(-1.137319799355374e-11),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999988),
                numpy.float64(-3.1611082348152417e-17),
                numpy.float64(1.4388000636130277e-14),
                numpy.float64(1.2903737232991107e-30),
                numpy.float64(-8.138212859811185e-14),
                numpy.float64(3.020824430422733e-13),
                numpy.float64(-8.271995330300625e-13),
                numpy.float64(1.7809142166650914e-12),
                numpy.float64(-3.1371788017658128e-12),
                numpy.float64(4.645863563242169e-12),
                numpy.float64(-5.897292629424102e-12),
                numpy.float64(6.523818859794091e-12),
                numpy.float64(-6.32854811043166e-12),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999994),
                numpy.float64(-5.3737818785805975e-17),
                numpy.float64(7.067148467478637e-15),
                numpy.float64(-3.7131231753496945e-31),
                numpy.float64(-4.04152552983934e-14),
                numpy.float64(1.517274446687032e-13),
                numpy.float64(-4.2037391033392517e-13),
                numpy.float64(9.160870899024988e-13),
                numpy.float64(-1.6341913040695936e-12),
                numpy.float64(2.4520278980129324e-12),
                numpy.float64(-3.1554523602913135e-12),
                numpy.float64(3.5414535287507847e-12),
                numpy.float64(-3.487669558131129e-12),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999997),
                numpy.float64(3.9455392450294486e-17),
                numpy.float64(3.4442530864053937e-15),
                numpy.float64(-1.0131972675268622e-31),
                numpy.float64(-1.991208815578118e-14),
                numpy.float64(7.559642207127454e-14),
                numpy.float64(-2.1188354483127837e-13),
                numpy.float64(4.673017726946787e-13),
                numpy.float64(-8.440271786754262e-13),
                numpy.float64(1.2828852773579093e-12),
                numpy.float64(-1.673308167893441e-12),
                numpy.float64(1.904824388948847e-12),
                numpy.float64(-1.9040873751765747e-12),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999999),
                numpy.float64(-2.948215620587648e-17),
                numpy.float64(1.6655319635739826e-15),
                numpy.float64(1.212480243925439e-32),
                numpy.float64(-9.732952412135426e-15),
                numpy.float64(3.73627831175717e-14),
                numpy.float64(-1.0592506445119051e-13),
                numpy.float64(2.36391004258819e-13),
                numpy.float64(-4.322232924623007e-13),
                numpy.float64(6.653725275398313e-13),
                numpy.float64(-8.794494148692024e-13),
                numpy.float64(1.0151761847270726e-12),
                numpy.float64(-1.029485022646044e-12),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999999),
                numpy.float64(4.4301696481353265e-17),
                numpy.float64(7.991309694390432e-16),
                numpy.float64(6.672970741700104e-33),
                numpy.float64(-4.719867288249296e-15),
                numpy.float64(1.8318100457570162e-14),
                numpy.float64(-5.252235131800736e-14),
                numpy.float64(1.1858862541632534e-13),
                numpy.float64(-2.1946539508733395e-13),
                numpy.float64(3.4211114488702377e-13),
                numpy.float64(-4.581212016237566e-13),
                numpy.float64(5.361167082136372e-13),
                numpy.float64(-5.513181076420298e-13),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        94,
        13,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[15]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.1283791670955126),
        numpy.float64(1.533545961316588e-17),
        numpy.float64(-0.37612638903183754),
        numpy.float64(1.3391897206017919e-17),
        numpy.float64(0.11283791670955126),
        numpy.float64(-4.01756909398479e-18),
        numpy.float64(-0.026866170645131252),
        numpy.float64(4.60810242646118e-19),
        numpy.float64(0.005223977625442188),
        numpy.float64(-0.0008548327023451197),
        numpy.float64(0.00012055332982524353),
        numpy.float64(-1.4925651265067278e-5),
        numpy.float64(1.646275630305491e-6),
        numpy.float64(-1.6607507810046507e-7),
        numpy.float64(5.223262589242022e-8),
    ],
    shape=(15,),
    dtype=numpy.float64,
)
C2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[47], typing.Literal[27]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.20911767705937584),
                numpy.float64(8.912959283486115e-18),
                numpy.float64(1.0893988034775672),
                numpy.float64(8.838477444802629e-17),
                numpy.float64(-0.20426227565204388),
                numpy.float64(1.1183430406634974e-17),
                numpy.float64(-0.33760015003601695),
                numpy.float64(-1.9474623506938685e-18),
                numpy.float64(0.09973743928322455),
                numpy.float64(-4.7017179241508805e-18),
                numpy.float64(0.09379973706456325),
                numpy.float64(-5.655081242106475e-18),
                numpy.float64(-0.03245913404206175),
                numpy.float64(1.665220413103222e-18),
                numpy.float64(-0.02059438854883318),
                numpy.float64(-6.845790589147733e-19),
                numpy.float64(0.007920890686525501),
                numpy.float64(0.003674427328112334),
                numpy.float64(-0.00154594936907527),
                numpy.float64(-0.0005485671070182513),
                numpy.float64(0.00025137747492466546),
                numpy.float64(7.011075462682848e-5),
                numpy.float64(-3.502662994474065e-5),
                numpy.float64(-7.804713558122051e-6),
                numpy.float64(4.267403617645804e-6),
                numpy.float64(7.65993404033365e-7),
                numpy.float64(-3.5283090841450894e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.341468633501595),
                numpy.float64(-2.8675855696803967e-18),
                numpy.float64(1.0233954666001974),
                numpy.float64(-1.0787581806689907e-16),
                numpy.float64(-0.31981108331256164),
                numpy.float64(-2.1799958085314142e-17),
                numpy.float64(-0.27450451317661545),
                numpy.float64(2.4309511514140478e-17),
                numpy.float64(0.1494950246213667),
                numpy.float64(1.7335678503631858e-18),
                numpy.float64(0.06366447587531379),
                numpy.float64(-3.346212568820418e-18),
                numpy.float64(-0.04649705613604298),
                numpy.float64(6.962524895118389e-19),
                numpy.float64(-0.011006685672451827),
                numpy.float64(5.685068951697931e-19),
                numpy.float64(0.010823552204455222),
                numpy.float64(0.0013885533110006877),
                numpy.float64(-0.0020109716405070084),
                numpy.float64(-0.00011295806222620413),
                numpy.float64(0.000310575905067944),
                numpy.float64(9.984493402276593e-7),
                numpy.float64(-4.099960337862615e-5),
                numpy.float64(1.5846821240219481e-6),
                numpy.float64(4.7168398808373456e-6),
                numpy.float64(-3.4676093645344185e-7),
                numpy.float64(-2.3104518765634326e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.463898135749933),
                numpy.float64(-2.0813428544234158e-17),
                numpy.float64(0.9318121761288343),
                numpy.float64(3.523085840385076e-17),
                numpy.float64(-0.407667827056365),
                numpy.float64(-1.5357127439153646e-18),
                numpy.float64(-0.1917009424848383),
                numpy.float64(-1.3608667885509407e-17),
                numpy.float64(0.1778238568540134),
                numpy.float64(-7.786901999861512e-18),
                numpy.float64(0.02639110779599915),
                numpy.float64(1.2819715919662955e-18),
                numpy.float64(-0.051268398381320114),
                numpy.float64(2.7418908912853424e-18),
                numpy.float64(0.00012495270337950195),
                numpy.float64(5.464986688928502e-21),
                numpy.float64(0.010972418665493606),
                numpy.float64(-0.0010910592848023372),
                numpy.float64(-0.001855184519779132),
                numpy.float64(0.00032610846976827645),
                numpy.float64(0.0002573098212107984),
                numpy.float64(-6.330858623903027e-5),
                numpy.float64(-2.9974226161118734e-5),
                numpy.float64(9.586690046236576e-6),
                numpy.float64(2.9789626490634996e-6),
                numpy.float64(-1.2084721236774505e-6),
                numpy.float64(-5.969350030615486e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5736744566155919),
                numpy.float64(4.3932481677630634e-17),
                numpy.float64(0.8223213592243077),
                numpy.float64(2.747621433537287e-17),
                numpy.float64(-0.4625557645636731),
                numpy.float64(-1.5455370563634107e-17),
                numpy.float64(-0.1006487080300585),
                numpy.float64(1.2629551190331816e-18),
                numpy.float64(0.18249270398801165),
                numpy.float64(3.495541473723288e-18),
                numpy.float64(-0.010866245988285072),
                numpy.float64(-4.71494528237921e-19),
                numpy.float64(-0.04662729994066633),
                numpy.float64(3.1893335157359403e-18),
                numpy.float64(0.010080874630532106),
                numpy.float64(-8.5391956254343e-19),
                numpy.float64(0.00857394127808135),
                numpy.float64(-0.0030319127268080785),
                numpy.float64(-0.001183166045448785),
                numpy.float64(0.0006171367917623725),
                numpy.float64(0.00012141100852358147),
                numpy.float64(-9.753883356038345e-5),
                numpy.float64(-8.17232921842211e-6),
                numpy.float64(1.2689154154180821e-5),
                numpy.float64(6.519430721488966e-8),
                numpy.float64(-1.4019473453794282e-6),
                numpy.float64(-1.4808619368430419e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6690846628860813),
                numpy.float64(2.1626326156388984e-17),
                numpy.float64(0.7033687321576001),
                numpy.float64(-6.446253503471607e-18),
                numpy.float64(-0.48356600335835004),
                numpy.float64(-2.3323776331966633e-17),
                numpy.float64(-0.012821825846622918),
                numpy.float64(-4.607313290893072e-19),
                numpy.float64(0.1655961704208933),
                numpy.float64(8.204018979971081e-18),
                numpy.float64(-0.04169239911175879),
                numpy.float64(1.5250332168196682e-18),
                numpy.float64(-0.03460447064912683),
                numpy.float64(-1.958914520751776e-18),
                numpy.float64(0.016724068427925814),
                numpy.float64(-1.844869471747078e-19),
                numpy.float64(0.004540794449477428),
                numpy.float64(-0.003945634679655738),
                numpy.float64(-0.0002647275781211199),
                numpy.float64(0.0006787402584816064),
                numpy.float64(-3.7662082157978574e-5),
                numpy.float64(-9.173629058827225e-5),
                numpy.float64(1.397623679139005e-5),
                numpy.float64(1.00766680709524e-5),
                numpy.float64(-2.4955698459700938e-6),
                numpy.float64(-9.086412795989783e-7),
                numpy.float64(2.694557303698708e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.749464025586362),
                numpy.float64(1.9451069995767674e-17),
                numpy.float64(0.5831131597762814),
                numpy.float64(-2.0137548873885585e-17),
                numpy.float64(-0.47377944231822866),
                numpy.float64(2.3300652363920425e-17),
                numpy.float64(0.06225947799694671),
                numpy.float64(-1.2827411365320867e-18),
                numpy.float64(0.13263356783648328),
                numpy.float64(-1.8970397330638145e-18),
                numpy.float64(-0.06178375294594108),
                numpy.float64(1.0013601638013357e-18),
                numpy.float64(-0.018635851666869832),
                numpy.float64(2.634171306747865e-19),
                numpy.float64(0.01903659721931885),
                numpy.float64(-1.3732969892180109e-18),
                numpy.float64(0.00012658797558368014),
                numpy.float64(-0.003724416732681274),
                numpy.float64(0.0005827131900679309),
                numpy.float64(0.0005233673804515168),
                numpy.float64(-0.000159162543338002),
                numpy.float64(-5.3912902425511327e-5),
                numpy.float64(2.7246203692188784e-5),
                numpy.float64(3.7232630029868068e-6),
                numpy.float64(-3.5554407778375545e-6),
                numpy.float64(-7.123580171611295e-8),
                numpy.float64(3.0121641410247183e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8151024010343998),
                numpy.float64(1.1420613234291202e-17),
                numpy.float64(0.46854458689539813),
                numpy.float64(-1.2950676961661305e-17),
                numpy.float64(-0.4392605502144357),
                numpy.float64(-1.5614315964080858e-17),
                numpy.float64(0.11835631491888964),
                numpy.float64(-6.740841913668833e-18),
                numpy.float64(0.0909406607865824),
                numpy.float64(-4.790444707491474e-18),
                numpy.float64(-0.06960964227063529),
                numpy.float64(3.471724774827517e-18),
                numpy.float64(-0.0024978296668484454),
                numpy.float64(1.9068899179593104e-20),
                numpy.float64(0.01724278586805709),
                numpy.float64(1.0526009491564172e-18),
                numpy.float64(-0.0035060287235012142),
                numpy.float64(-0.0026223412680594594),
                numpy.float64(0.0011149829830502931),
                numpy.float64(0.0002390564717534499),
                numpy.float64(-0.00020628938934601318),
                numpy.float64(-3.959814884836448e-6),
                numpy.float64(2.7733334631332864e-5),
                numpy.float64(-2.9763953530539793e-6),
                numpy.float64(-2.8876189260546865e-6),
                numpy.float64(6.453288401557487e-7),
                numpy.float64(2.857477053371512e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8670582694349528),
                numpy.float64(-3.319524979800146e-17),
                numpy.float64(0.36490289117800395),
                numpy.float64(4.969973813452852e-18),
                numpy.float64(-0.3877093218766292),
                numpy.float64(5.127743679057427e-18),
                numpy.float64(0.15299313926994437),
                numpy.float64(-5.288809710523541e-18),
                numpy.float64(0.04795883538838512),
                numpy.float64(1.9677940020323182e-18),
                numpy.float64(-0.06628044682104699),
                numpy.float64(-2.905035461368836e-19),
                numpy.float64(0.010685302145551441),
                numpy.float64(5.612230803180715e-19),
                numpy.float64(0.012537306329873547),
                numpy.float64(6.938393937706861e-19),
                numpy.float64(-0.005619929596490827),
                numpy.float64(-0.0011108817427484111),
                numpy.float64(0.0012351609652658587),
                numpy.float64(-5.68299922038201e-5),
                numpy.float64(-0.0001770819564012205),
                numpy.float64(3.696057506629523e-5),
                numpy.float64(1.774139443553409e-5),
                numpy.float64(-7.089423502448649e-6),
                numpy.float64(-1.1303717715534261e-6),
                numpy.float64(9.214490394789493e-7),
                numpy.float64(1.3173552006139262e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9069217197816865),
                numpy.float64(3.640648704844757e-17),
                numpy.float64(0.2754431531414426),
                numpy.float64(-1.2428707516403356e-17),
                numpy.float64(-0.32708874435546303),
                numpy.float64(-9.527038487926566e-18),
                numpy.float64(0.16713087156759407),
                numpy.float64(-1.3757469672569993e-17),
                numpy.float64(0.009795626458562044),
                numpy.float64(6.847439226101968e-20),
                numpy.float64(-0.05479218403809519),
                numpy.float64(-2.420931933335403e-19),
                numpy.float64(0.019076405792796132),
                numpy.float64(1.3500195621415343e-18),
                numpy.float64(0.006573406138895404),
                numpy.float64(-2.8524085278543993e-20),
                numpy.float64(-0.006039281188798031),
                numpy.float64(0.00031553689781426265),
                numpy.float64(0.0009987099758890514),
                numpy.float64(-0.0002672638735273531),
                numpy.float64(-9.842371846937663e-5),
                numpy.float64(5.5672315298987126e-5),
                numpy.float64(3.5345713156822624e-6),
                numpy.float64(-7.452392114554713e-6),
                numpy.float64(6.898337600138279e-7),
                numpy.float64(7.241301967214591e-7),
                numpy.float64(5.623521175743042e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9365685747113888),
                numpy.float64(-5.454829038530475e-17),
                numpy.float64(0.20151851572462268),
                numpy.float64(-2.7595923751592413e-18),
                numpy.float64(-0.26449305188856725),
                numpy.float64(-5.0516523874778865e-18),
                numpy.float64(0.16425858182762212),
                numpy.float64(3.027095329464866e-18),
                numpy.float64(-0.019630343694854602),
                numpy.float64(1.142955625595819e-18),
                numpy.float64(-0.038971644108487975),
                numpy.float64(2.741892175812787e-18),
                numpy.float64(0.02228485261609138),
                numpy.float64(1.531654805226843e-18),
                numpy.float64(0.0009221431519390587),
                numpy.float64(-4.482150212083874e-20),
                numpy.float64(-0.005077903782321014),
                numpy.float64(0.00130174965696659),
                numpy.float64(0.0005610291652369256),
                numpy.float64(-0.0003468955401169263),
                numpy.float64(-9.121019683951495e-6),
                numpy.float64(5.076291025335742e-5),
                numpy.float64(-8.315246418656617e-6),
                numpy.float64(-4.829759385821619e-6),
                numpy.float64(1.7587840879095592e-6),
                numpy.float64(2.606237728209554e-7),
                numpy.float64(-1.2796689795199814e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.95794060605646),
                numpy.float64(3.2564962193065506e-17),
                numpy.float64(0.14289802537593801),
                numpy.float64(1.1548062758652168e-17),
                numpy.float64(-0.2054159114779109),
                numpy.float64(-9.87828931808509e-19),
                numpy.float64(0.1492242400410186),
                numpy.float64(2.8797267266712497e-18),
                numpy.float64(-0.03878295203684516),
                numpy.float64(2.0180404470171594e-18),
                numpy.float64(-0.02246707459111962),
                numpy.float64(4.0432164765624955e-19),
                numpy.float64(0.02110759378473686),
                numpy.float64(-1.6851821004203393e-19),
                numpy.float64(-0.0033198868303693963),
                numpy.float64(-4.781939294679268e-20),
                numpy.float64(-0.003329971481351039),
                numpy.float64(0.0017092744402256313),
                numpy.float64(0.00010057852845275635),
                numpy.float64(-0.000305987023791715),
                numpy.float64(5.8070220276359745e-5),
                numpy.float64(3.0309563655422633e-5),
                numpy.float64(-1.3881929855896287e-5),
                numpy.float64(-1.0919196384056116e-6),
                numpy.float64(1.820077859891479e-6),
                numpy.float64(-1.8598838377020814e-7),
                numpy.float64(-3.9708884060470465e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9728746138209335),
                numpy.float64(-5.190525791665283e-18),
                numpy.float64(0.09821228080128248),
                numpy.float64(6.16199678405586e-18),
                numpy.float64(-0.15345668875200388),
                numpy.float64(-7.026034761102116e-18),
                numpy.float64(0.12711329051624323),
                numpy.float64(-9.769482843670272e-18),
                numpy.float64(-0.04815502863181372),
                numpy.float64(1.0116820091594937e-18),
                numpy.float64(-0.008037094259989391),
                numpy.float64(-3.035415855916537e-19),
                numpy.float64(0.017027327562228134),
                numpy.float64(-4.0785043479944754e-19),
                numpy.float64(-0.0056878916474258),
                numpy.float64(2.9557101855860014e-19),
                numpy.float64(-0.001426880374273183),
                numpy.float64(0.0016014235058443163),
                numpy.float64(-0.00024677722348320395),
                numpy.float64(-0.00019194395337594818),
                numpy.float64(8.73758928784392e-5),
                numpy.float64(6.0651986860232575e-6),
                numpy.float64(-1.2875922315455361e-5),
                numpy.float64(1.931549067241092e-6),
                numpy.float64(1.1233414079232247e-6),
                numpy.float64(-4.1886669572077143e-7),
                numpy.float64(4.1179963994431967e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.982989716601978),
                numpy.float64(4.892216560995362e-17),
                numpy.float64(0.06542348334839115),
                numpy.float64(-4.3961179461789815e-18),
                numpy.float64(-0.11040212815041006),
                numpy.float64(-2.9898918216735418e-18),
                numpy.float64(0.10239456638641427),
                numpy.float64(4.8290009481038376e-18),
                numpy.float64(-0.04959470600506702),
                numpy.float64(-2.644158121306252e-18),
                numpy.float64(0.0027580566374959575),
                numpy.float64(-9.757438524957824e-20),
                numpy.float64(0.011673848076093063),
                numpy.float64(-4.763688428394072e-20),
                numpy.float64(-0.006285142617043907),
                numpy.float64(-1.8104335893682434e-19),
                numpy.float64(0.00015000566811688472),
                numpy.float64(0.0011658589388813725),
                numpy.float64(-0.0004201450662042802),
                numpy.float64(-6.186877195886975e-5),
                numpy.float64(8.10589354484692e-5),
                numpy.float64(-1.2319063460158412e-5),
                numpy.float64(-7.719309269329318e-6),
                numpy.float64(3.262058147770815e-6),
                numpy.float64(2.1160882364794107e-7),
                numpy.float64(-4.013501541520475e-7),
                numpy.float64(1.0105887169513732e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9896306257947752),
                numpy.float64(-4.6662088208165306e-17),
                numpy.float64(0.042240575617668474),
                numpy.float64(3.286324031273604e-18),
                numpy.float64(-0.07656104330702411),
                numpy.float64(-5.9564623067035655e-18),
                numpy.float64(0.07843106879009798),
                numpy.float64(8.977801822207313e-19),
                numpy.float64(-0.04555780832201826),
                numpy.float64(1.1718742241276597e-18),
                numpy.float64(0.009500090396433842),
                numpy.float64(9.536362313754382e-20),
                numpy.float64(0.006409110938026089),
                numpy.float64(-5.945376677137861e-20),
                numpy.float64(-0.005580930163485854),
                numpy.float64(1.267536047077312e-19),
                numpy.float64(0.0011554780650382228),
                numpy.float64(0.0006197799778151874),
                numpy.float64(-0.0004300885646315529),
                numpy.float64(4.031518970197249e-5),
                numpy.float64(5.298638717718364e-5),
                numpy.float64(-2.046052573099886e-5),
                numpy.float64(-1.6894080249633399e-6),
                numpy.float64(2.9414794281180718e-6),
                numpy.float64(-4.6850816903346863e-7),
                numpy.float64(-2.2427873636330325e-7),
                numpy.float64(5.211081648156019e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9938568063952132),
                numpy.float64(-3.254802273021928e-17),
                numpy.float64(0.02643347677803051),
                numpy.float64(-8.017209501511224e-19),
                numpy.float64(-0.05121486125743411),
                numpy.float64(-3.982295695071489e-19),
                numpy.float64(0.057341370198175555),
                numpy.float64(4.924995980679862e-19),
                numpy.float64(-0.03847783196033787),
                numpy.float64(2.6191199095440083e-18),
                numpy.float64(0.012617908709809179),
                numpy.float64(5.9798955521382685e-19),
                numpy.float64(0.002111689147671669),
                numpy.float64(3.620368262557004e-20),
                numpy.float64(-0.0041732347567013835),
                numpy.float64(4.956517039421784e-20),
                numpy.float64(0.0015689057679190172),
                numpy.float64(0.00013596121928235853),
                numpy.float64(-0.000331601553434919),
                numpy.float64(9.45659840776163e-5),
                numpy.float64(1.9705727102446582e-5),
                numpy.float64(-1.9210051079427608e-5),
                numpy.float64(2.7185459969368395e-6),
                numpy.float64(1.6761075624526843e-6),
                numpy.float64(-7.277169286994964e-7),
                numpy.float64(-2.0309522585305568e-8),
                numpy.float64(3.3158472578221465e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9964637508747902),
                numpy.float64(-1.068842421162785e-17),
                numpy.float64(0.01603271410867742),
                numpy.float64(-1.3304219921159291e-18),
                numpy.float64(-0.03306747284914718),
                numpy.float64(-1.809653765692749e-18),
                numpy.float64(0.04012353713135156),
                numpy.float64(1.4861450285630003e-18),
                numpy.float64(-0.030354906716990575),
                numpy.float64(1.455875597821553e-18),
                numpy.float64(0.013005736902111754),
                numpy.float64(6.949357719163098e-19),
                numpy.float64(-0.0008468023290043447),
                numpy.float64(-3.467733444874842e-20),
                numpy.float64(-0.0025975955090061908),
                numpy.float64(3.124151490175394e-20),
                numpy.float64(0.0015208428262608194),
                numpy.float64(-0.00019196494639611635),
                numpy.float64(-0.00019118651761343625),
                numpy.float64(0.0001031073898790057),
                numpy.float64(-6.475511124269651e-6),
                numpy.float64(-1.2486056282822075e-5),
                numpy.float64(4.532849963617212e-6),
                numpy.float64(2.9936400276303323e-7),
                numpy.float64(-6.072211496599795e-7),
                numpy.float64(1.1368403769081085e-7),
                numpy.float64(1.0447906616345105e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9980225088163892),
                numpy.float64(-5.888411957796996e-18),
                numpy.float64(0.009425146402332227),
                numpy.float64(5.277070813275877e-19),
                numpy.float64(-0.02061750775510175),
                numpy.float64(6.887844528247329e-19),
                numpy.float64(0.026925483342079306),
                numpy.float64(6.989040781671626e-19),
                numpy.float64(-0.022577244820365324),
                numpy.float64(-1.5361222663391815e-18),
                numpy.float64(0.011677444215195868),
                numpy.float64(-5.135515665257373e-19),
                numpy.float64(-0.0024942044548162336),
                numpy.float64(5.4140053889717245e-20),
                numpy.float64(-0.001221466076500775),
                numpy.float64(-3.2838001743673516e-20),
                numpy.float64(0.0012024616437612684),
                numpy.float64(-0.00034702267306435485),
                numpy.float64(-6.194853942516802e-5),
                numpy.float64(8.142415195467204e-5),
                numpy.float64(-2.0299746425796616e-5),
                numpy.float64(-4.651247808735335e-6),
                numpy.float64(4.130411926553033e-6),
                numpy.float64(-6.288308886643379e-7),
                numpy.float64(-3.109241208874671e-7),
                numpy.float64(1.4888121814398043e-7),
                numpy.float64(5.178376220027119e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9989259267092776),
                numpy.float64(1.44485056626703e-17),
                numpy.float64(0.0053702865406233535),
                numpy.float64(-2.9738890802775398e-19),
                numpy.float64(-0.012418787625191505),
                numpy.float64(6.87711849772228e-19),
                numpy.float64(0.01735553540862912),
                numpy.float64(-3.1057149562823413e-19),
                numpy.float64(-0.015927741941163583),
                numpy.float64(2.3828141196520885e-19),
                numpy.float64(0.009526500672987579),
                numpy.float64(-2.1397486477489272e-19),
                numpy.float64(-0.0030959464177843033),
                numpy.float64(2.8740148649390474e-20),
                numpy.float64(-0.00022267841991336604),
                numpy.float64(-4.420496407889336e-21),
                numpy.float64(0.000792153051037623),
                numpy.float64(-0.000363780069577846),
                numpy.float64(2.742107310613032e-5),
                numpy.float64(4.7998332920283115e-5),
                numpy.float64(-2.265406542102718e-5),
                numpy.float64(1.2906237947717483e-6),
                numpy.float64(2.560958028117427e-6),
                numpy.float64(-9.494270959788154e-7),
                numpy.float64(-2.1216098429023817e-8),
                numpy.float64(1.1124918970256132e-7),
                numpy.float64(-1.9368229134140708e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9994334567454198),
                numpy.float64(2.8334248938079584e-19),
                numpy.float64(0.0029657539001367375),
                numpy.float64(-8.485652112637832e-20),
                numpy.float64(-0.007229025131583297),
                numpy.float64(-2.268430987493522e-19),
                numpy.float64(0.010758581205443946),
                numpy.float64(-3.6203597822810243e-19),
                numpy.float64(-0.01070234580027371),
                numpy.float64(4.807056454719074e-19),
                numpy.float64(0.007207212793633683),
                numpy.float64(1.6033982527993237e-19),
                numpy.float64(-0.0030019015147543784),
                numpy.float64(-4.524439853243974e-20),
                numpy.float64(0.00037460693738639847),
                numpy.float64(1.086781876401801e-21),
                numpy.float64(0.0004149885078346731),
                numpy.float64(-0.0002976256795689143),
                numpy.float64(7.131678406367684e-5),
                numpy.float64(1.709608190123969e-5),
                numpy.float64(-1.7750856613471567e-5),
                numpy.float64(4.245585321146214e-6),
                numpy.float64(8.623983978283523e-7),
                numpy.float64(-8.059235920405876e-7),
                numpy.float64(1.4499835487522694e-7),
                numpy.float64(4.735334637140381e-8),
                numpy.float64(-3.101799767013176e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9997098311383266),
                numpy.float64(2.828981513568499e-17),
                numpy.float64(0.0015874536692229567),
                numpy.float64(6.703415465223938e-20),
                numpy.float64(-0.004067850027383827),
                numpy.float64(-2.3953765706777317e-19),
                numpy.float64(0.006420092573706385),
                numpy.float64(2.0616508387012822e-19),
                numpy.float64(-0.006869793600933364),
                numpy.float64(-2.167284294114656e-20),
                numpy.float64(0.005115510668844783),
                numpy.float64(-4.08263625733463e-19),
                numpy.float64(-0.0025375537360560214),
                numpy.float64(1.6304658262594706e-19),
                numpy.float64(0.0006398731117922579),
                numpy.float64(-1.6970524266382113e-20),
                numpy.float64(0.00013384280262723213),
                numpy.float64(-0.00020063581212233513),
                numpy.float64(7.90315776901395e-5),
                numpy.float64(-3.990215803782263e-6),
                numpy.float64(-1.027032682645226e-5),
                numpy.float64(4.611601581924312e-6),
                numpy.float64(-3.3384102303412297e-7),
                numpy.float64(-4.5689689460528506e-7),
                numpy.float64(1.8456046156179448e-7),
                numpy.float64(-5.355819755164073e-9),
                numpy.float64(2.20556574926082e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9998557114825746),
                numpy.float64(-5.179809999505048e-17),
                numpy.float64(0.0008235601143850599),
                numpy.float64(1.7129077228030837e-20),
                numpy.float64(-0.0022133178074098484),
                numpy.float64(-8.669197656133661e-20),
                numpy.float64(0.0036910077001476253),
                numpy.float64(5.053142520206048e-21),
                numpy.float64(-0.004222018994603422),
                numpy.float64(3.6543804602901523e-19),
                numpy.float64(0.003431368109154391),
                numpy.float64(1.7635196679395413e-20),
                numpy.float64(-0.0019480621992232295),
                numpy.float64(3.0917075773736307e-20),
                numpy.float64(0.0006788410674620295),
                numpy.float64(3.3700542521704284e-20),
                numpy.float64(-3.865444236750147e-5),
                numpy.float64(-0.00010891158225924764),
                numpy.float64(6.541187632939379e-5),
                numpy.float64(-1.4140726109588021e-5),
                numpy.float64(-3.577023337289291e-6),
                numpy.float64(3.473166585870731e-6),
                numpy.float64(-8.617788030443542e-7),
                numpy.float64(-1.2121715994550025e-7),
                numpy.float64(1.4462779462305458e-7),
                numpy.float64(-3.120556031668923e-8),
                numpy.float64(-1.8700021465087523e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999303492456073),
                numpy.float64(4.7859074825595774e-17),
                numpy.float64(0.0004141120318701683),
                numpy.float64(9.806619601262272e-21),
                numpy.float64(-0.0011646900896348483),
                numpy.float64(-8.179122622960157e-20),
                numpy.float64(0.002045756574108618),
                numpy.float64(-7.5785776578028e-20),
                numpy.float64(-0.002488615152461961),
                numpy.float64(-1.1462561151882857e-19),
                numpy.float64(0.002185965074287121),
                numpy.float64(-2.1782916389371365e-20),
                numpy.float64(-0.0013857115498209862),
                numpy.float64(1.6867453514529462e-20),
                numpy.float64(0.0005930503348473114),
                numpy.float64(-3.01443124371654e-20),
                numpy.float64(-0.00012005032744216182),
                numpy.float64(-4.0283888235626205e-5),
                numpy.float64(4.400196756685437e-5),
                numpy.float64(-1.5909097158055486e-5),
                numpy.float64(7.904244500351494e-7),
                numpy.float64(1.901580021006396e-6),
                numpy.float64(-8.682454772037458e-7),
                numpy.float64(9.016325136076867e-8),
                numpy.float64(6.78076975840447e-8),
                numpy.float64(-3.292960118971144e-8),
                numpy.float64(9.943391482784688e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999673647128524),
                numpy.float64(2.530387052943458e-17),
                numpy.float64(0.00020182208573230978),
                numpy.float64(-2.5288151520683048e-21),
                numpy.float64(-0.0005928523768386599),
                numpy.float64(-3.8311384616667796e-20),
                numpy.float64(0.001093728542731606),
                numpy.float64(-8.676092589726504e-20),
                numpy.float64(-0.0014087963381908262),
                numpy.float64(6.566155659001635e-20),
                numpy.float64(0.001327217134554739),
                numpy.float64(-6.738721916543549e-20),
                numpy.float64(-0.0009238877540672949),
                numpy.float64(8.050997578235096e-21),
                numpy.float64(0.0004594017139363037),
                numpy.float64(1.3356173591614666e-20),
                numpy.float64(-0.00013939718637183868),
                numpy.float64(1.6672745051132463e-6),
                numpy.float64(2.3802198250074533e-5),
                numpy.float64(-1.298536443885526e-5),
                numpy.float64(2.751024266181356e-6),
                numpy.float64(5.88017963193255e-7),
                numpy.float64(-6.09514544081271e-7),
                numpy.float64(1.659303061232654e-7),
                numpy.float64(8.21321943840103e-9),
                numpy.float64(-2.1815113562734256e-8),
                numpy.float64(1.1207930792120734e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999851585892071),
                numpy.float64(-9.829334083526712e-18),
                numpy.float64(9.53340029043727e-5),
                numpy.float64(6.093281045312093e-22),
                numpy.float64(-0.0002919603838946414),
                numpy.float64(1.7615690452942103e-20),
                numpy.float64(0.0005643077828167686),
                numpy.float64(5.4181703636115916e-20),
                numpy.float64(-0.0007667761644732965),
                numpy.float64(2.6419896563160215e-21),
                numpy.float64(0.0007700084666347576),
                numpy.float64(-2.762238933913627e-20),
                numpy.float64(-0.0005815766658301026),
                numpy.float64(-1.374236859208932e-20),
                numpy.float64(0.000325544233402588),
                numpy.float64(2.1718624438411193e-20),
                numpy.float64(-0.0001246212324495486),
                numpy.float64(2.1511404477661886e-5),
                numpy.float64(8.979150526149725e-6),
                numpy.float64(-8.519802275727711e-6),
                numpy.float64(2.9881717615837882e-6),
                numpy.float64(-2.063780246568901e-7),
                numpy.float64(-3.037626100048036e-7),
                numpy.float64(1.4958465396614003e-7),
                numpy.float64(-2.0754093134957635e-8),
                numpy.float64(-8.649583259291588e-9),
                numpy.float64(-5.24464677135115e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999993449849224),
                numpy.float64(-3.361347945844607e-17),
                numpy.float64(4.364708704085379e-5),
                numpy.float64(1.9580662999445574e-22),
                numpy.float64(-0.00013912508994272146),
                numpy.float64(6.575646384344205e-21),
                numpy.float64(0.0002810917871146652),
                numpy.float64(-2.420291288303009e-20),
                numpy.float64(-0.00040161500573309046),
                numpy.float64(1.9356583485770227e-21),
                numpy.float64(0.00042773159617529076),
                numpy.float64(1.834563309252098e-20),
                numpy.float64(-0.000347367486074089),
                numpy.float64(-2.574670238559162e-20),
                numpy.float64(0.00021451167572811896),
                numpy.float64(2.6584831743029053e-21),
                numpy.float64(-9.650310172282537e-5),
                numpy.float64(2.664576010653398e-5),
                numpy.float64(1.6943490480131223e-7),
                numpy.float64(-4.45841051921104e-6),
                numpy.float64(2.3428587237324386e-6),
                numpy.float64(-5.201516287906606e-7),
                numpy.float64(-7.211488142461032e-8),
                numpy.float64(9.503965692111817e-8),
                numpy.float64(-2.673445545620225e-8),
                numpy.float64(5.45484235829976e-10),
                numpy.float64(-1.4390771610737487e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999971946873958),
                numpy.float64(4.197440018386497e-17),
                numpy.float64(1.936827746725363e-5),
                numpy.float64(8.258933746231307e-22),
                numpy.float64(-6.415741911027765e-5),
                numpy.float64(5.3110411650507515e-21),
                numpy.float64(0.0001352248747127786),
                numpy.float64(1.1148386793875972e-20),
                numpy.float64(-0.00020258039237294702),
                numpy.float64(1.195252690215343e-20),
                numpy.float64(0.0002278515574803212),
                numpy.float64(-8.339411951268481e-21),
                numpy.float64(-0.00019756465675173547),
                numpy.float64(1.0594551448955795e-20),
                numpy.float64(0.00013273046502567315),
                numpy.float64(7.828300112125447e-21),
                numpy.float64(-6.758213275972767e-5),
                numpy.float64(2.3939257304252204e-5),
                numpy.float64(-3.845156584764905e-6),
                numpy.float64(-1.6015000704477618e-6),
                numpy.float64(1.4667610605860533e-6),
                numpy.float64(-5.216313874025607e-7),
                numpy.float64(5.340545002910403e-8),
                numpy.float64(4.098728774803029e-8),
                numpy.float64(-2.077710904672465e-8),
                numpy.float64(4.50741273483424e-9),
                numpy.float64(-1.3013806920496602e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999988341746511),
                numpy.float64(-4.8685282324006045e-17),
                numpy.float64(8.330192337095466e-6),
                numpy.float64(-6.33787384038171e-22),
                numpy.float64(-2.863503615876566e-5),
                numpy.float64(4.845782728362508e-22),
                numpy.float64(6.284522708480614e-5),
                numpy.float64(6.582895033168724e-21),
                numpy.float64(-9.847022199908869e-5),
                numpy.float64(6.735175324735595e-21),
                numpy.float64(0.0001165429871233051),
                numpy.float64(-6.153752013573861e-21),
                numpy.float64(-0.00010728011354569677),
                numpy.float64(-5.242317736170251e-22),
                numpy.float64(7.761606696492717e-5),
                numpy.float64(-5.2077715325144054e-21),
                numpy.float64(-4.371271178819247e-5),
                numpy.float64(1.829964181724425e-5),
                numpy.float64(-4.8098549867797416e-6),
                numpy.float64(1.1672524060117034e-8),
                numpy.float64(7.220784328564323e-7),
                numpy.float64(-3.835145753502768e-7),
                numpy.float64(9.313511991544813e-8),
                numpy.float64(4.80559808733018e-9),
                numpy.float64(-1.5642574182699395e-8),
                numpy.float64(4.692417504144012e-9),
                numpy.float64(1.4579572719129035e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999529912161),
                numpy.float64(-4.4789324442289504e-17),
                numpy.float64(3.4725408019520497e-6),
                numpy.float64(-3.750650535079162e-23),
                numpy.float64(-1.2370926606954177e-5),
                numpy.float64(4.777240728602702e-22),
                numpy.float64(2.8223437090865486e-5),
                numpy.float64(7.837316567633812e-22),
                numpy.float64(-4.614935511578609e-5),
                numpy.float64(2.7991734278701144e-22),
                numpy.float64(5.729579991273553e-5),
                numpy.float64(1.5682028820279313e-21),
                numpy.float64(-5.5732267698830484e-5),
                numpy.float64(-2.0170979699413646e-21),
                numpy.float64(4.308562964280114e-5),
                numpy.float64(2.927670795728415e-21),
                numpy.float64(-2.6430510108013365e-5),
                numpy.float64(1.2546392516076923e-5),
                numpy.float64(-4.240547315084217e-6),
                numpy.float64(6.936720992397698e-7),
                numpy.float64(2.3063932660141208e-7),
                numpy.float64(-2.2423366315290487e-7),
                numpy.float64(8.371276335126353e-8),
                numpy.float64(-1.1997594435202303e-8),
                numpy.float64(-5.424779425580018e-9),
                numpy.float64(3.1775546607034507e-9),
                numpy.float64(5.320246691135476e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999998160959875),
                numpy.float64(-1.2008251562550133e-17),
                numpy.float64(1.4030333138998202e-6),
                numpy.float64(-9.38423595624857e-25),
                numpy.float64(-5.173685345005587e-6),
                numpy.float64(-3.00941992811674e-22),
                numpy.float64(1.225096536850546e-5),
                numpy.float64(7.754216671767946e-22),
                numpy.float64(-2.0863155616513416e-5),
                numpy.float64(4.6898514901872317e-23),
                numpy.float64(2.709786492380565e-5),
                numpy.float64(-6.408514542978806e-22),
                numpy.float64(-2.77442841377742e-5),
                numpy.float64(-8.588518991894453e-22),
                numpy.float64(2.277871247282028e-5),
                numpy.float64(9.595236064533003e-22),
                numpy.float64(-1.5053921817072805e-5),
                numpy.float64(7.90665850816375e-6),
                numpy.float64(-3.1549078820540035e-6),
                numpy.float64(8.214054833819739e-7),
                numpy.float64(-2.680586760848788e-8),
                numpy.float64(-1.0063211288499622e-7),
                numpy.float64(5.656824892517797e-8),
                numpy.float64(-1.5342773155603603e-8),
                numpy.float64(-2.3231159859586857e-9),
                numpy.float64(1.4880404795462096e-9),
                numpy.float64(1.5013232834409785e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999302015868),
                numpy.float64(-2.5272105766689426e-17),
                numpy.float64(5.494357401381652e-7),
                numpy.float64(-4.996426476458742e-23),
                numpy.float64(-2.0947237592767544e-6),
                numpy.float64(-1.9994044322614925e-22),
                numpy.float64(5.140944308115696e-6),
                numpy.float64(4.18957714491545e-22),
                numpy.float64(-9.101683834253295e-6),
                numpy.float64(7.148138382038683e-22),
                numpy.float64(1.2337784554801565e-5),
                numpy.float64(4.779681940595178e-22),
                numpy.float64(-1.3252152182592777e-5),
                numpy.float64(1.9562856563927773e-22),
                numpy.float64(1.1497812304895332e-5),
                numpy.float64(-6.363078433144846e-22),
                numpy.float64(-8.119105456833958e-6),
                numpy.float64(4.643000841643163e-6),
                numpy.float64(-2.0968916157834457e-6),
                numpy.float64(6.937633688867253e-7),
                numpy.float64(-1.231180785595651e-7),
                numpy.float64(-2.5625007010768517e-8),
                numpy.float64(3.022040770551789e-8),
                numpy.float64(-1.2174902276787653e-8),
                numpy.float64(-1.3806579742444001e-9),
                numpy.float64(3.225302069465647e-10),
                numpy.float64(1.969062353144137e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999743008093),
                numpy.float64(5.150733041349465e-17),
                numpy.float64(2.0854228461413665e-7),
                numpy.float64(6.651554887714882e-24),
                numpy.float64(-8.211352456681631e-7),
                numpy.float64(3.998392449119438e-23),
                numpy.float64(2.085965925007549e-6),
                numpy.float64(2.0762210016015212e-23),
                numpy.float64(-3.833033666302558e-6),
                numpy.float64(-1.1143246249721339e-22),
                numpy.float64(5.4112382469242646e-6),
                numpy.float64(-3.3874944618578987e-22),
                numpy.float64(-6.080107888074082e-6),
                numpy.float64(2.1324860475624498e-22),
                numpy.float64(5.55173131529185e-6),
                numpy.float64(-2.1457785110724764e-22),
                numpy.float64(-4.162105251759977e-6),
                numpy.float64(2.5623387839834745e-6),
                numpy.float64(-1.277911970032952e-6),
                numpy.float64(4.955769955827872e-7),
                numpy.float64(-1.3159930627817834e-7),
                numpy.float64(9.829790339142534e-9),
                numpy.float64(1.1807809173959167e-8),
                numpy.float64(-7.424902424868279e-9),
                numpy.float64(4.412316396087622e-9),
                numpy.float64(-2.3324368310513424e-10),
                numpy.float64(-1.1533367322804092e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999908210709),
                numpy.float64(3.646274373650921e-17),
                numpy.float64(7.671841912446446e-8),
                numpy.float64(4.9597438631700676e-24),
                numpy.float64(-3.116685776931369e-7),
                numpy.float64(2.5345931901711696e-23),
                numpy.float64(8.185295915440909e-7),
                numpy.float64(-6.329960831018677e-24),
                numpy.float64(-1.5587487069262223e-6),
                numpy.float64(-5.716294671938073e-23),
                numpy.float64(2.287407771291884e-6),
                numpy.float64(1.3745046934570182e-22),
                numpy.float64(-2.6818650351107674e-6),
                numpy.float64(-1.4867578272400344e-22),
                numpy.float64(2.5682581606840726e-6),
                numpy.float64(1.6019054526201731e-22),
                numpy.float64(-2.033701829777735e-6),
                numpy.float64(1.3365972873056102e-6),
                numpy.float64(-7.244383042577383e-7),
                numpy.float64(3.1638055478621786e-7),
                numpy.float64(-1.044525099854131e-7),
                numpy.float64(2.066511774837802e-8),
                numpy.float64(1.754781545487185e-9),
                numpy.float64(-3.523155398127494e-9),
                numpy.float64(4.914730565705293e-9),
                numpy.float64(-3.665823738005618e-10),
                numpy.float64(-1.7965401924119215e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999996819877),
                numpy.float64(2.1183250933961244e-18),
                numpy.float64(2.7354794758006753e-8),
                numpy.float64(1.6350720733890876e-24),
                numpy.float64(-1.1454820304915329e-7),
                numpy.float64(5.354075319350005e-24),
                numpy.float64(3.1066213525955066e-7),
                numpy.float64(1.2080940902998423e-23),
                numpy.float64(-6.122661113499664e-7),
                numpy.float64(-3.6569171607008696e-23),
                numpy.float64(9.323470959333287e-7),
                numpy.float64(-5.10901470387761e-23),
                numpy.float64(-1.1381301917136133e-6),
                numpy.float64(4.983312276607147e-23),
                numpy.float64(1.139704075577995e-6),
                numpy.float64(-7.37539827252978e-23),
                numpy.float64(-9.492426630394869e-7),
                numpy.float64(6.617139078546686e-7),
                numpy.float64(-3.8543114645060835e-7),
                numpy.float64(1.8517280171045183e-7),
                numpy.float64(-7.083659317885185e-8),
                numpy.float64(1.9520956543725228e-8),
                numpy.float64(-2.320898910468932e-9),
                numpy.float64(-1.1122603328392671e-9),
                numpy.float64(-1.159376688481685e-9),
                numpy.float64(-2.9830068432645293e-10),
                numpy.float64(1.0860312116856664e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999989312964),
                numpy.float64(-3.8689675291216215e-17),
                numpy.float64(9.453564107008231e-9),
                numpy.float64(6.058207448166842e-25),
                numpy.float64(-4.0768495211473e-8),
                numpy.float64(-1.2684358112672886e-24),
                numpy.float64(1.1405823569731546e-7),
                numpy.float64(4.8234403275930614e-24),
                numpy.float64(-2.3234857231851215e-7),
                numpy.float64(1.126380153582753e-23),
                numpy.float64(3.665838165402388e-7),
                numpy.float64(3.625661652902727e-24),
                numpy.float64(-4.6500461699165674e-7),
                numpy.float64(1.5369531144878309e-23),
                numpy.float64(4.856702562837107e-7),
                numpy.float64(-4.958036443562756e-23),
                numpy.float64(-4.2396939855763937e-7),
                numpy.float64(3.1186812378481697e-7),
                numpy.float64(-1.9361391925868397e-7),
                numpy.float64(1.0077794824170382e-7),
                numpy.float64(-4.309870182863455e-8),
                numpy.float64(1.4382060350969389e-8),
                numpy.float64(-3.1784722978809945e-9),
                numpy.float64(4.615743251539343e-11),
                numpy.float64(5.303427103467398e-10),
                numpy.float64(-1.806285428006064e-10),
                numpy.float64(-9.897163929835521e-9),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999996516503),
                numpy.float64(-1.680023973865754e-17),
                numpy.float64(3.166547331952291e-9),
                numpy.float64(1.2362958353396321e-25),
                numpy.float64(-1.4051553785538291e-8),
                numpy.float64(-1.0918872758534294e-25),
                numpy.float64(4.051366417156668e-8),
                numpy.float64(-8.211662196050072e-25),
                numpy.float64(-8.520584111881747e-8),
                numpy.float64(-2.591337288377456e-24),
                numpy.float64(1.39086268734431e-7),
                numpy.float64(1.2302304758372587e-23),
                numpy.float64(-1.8301021487132808e-7),
                numpy.float64(-1.1666525713535719e-23),
                numpy.float64(1.9891502987033094e-7),
                numpy.float64(1.1285693556881632e-23),
                numpy.float64(-1.814548866468871e-7),
                numpy.float64(1.4025675741333956e-7),
                numpy.float64(-9.22192258370555e-8),
                numpy.float64(5.1453042240786186e-8),
                numpy.float64(-2.408114434313335e-8),
                numpy.float64(9.18385346246615e-9),
                numpy.float64(-2.6599847910480984e-9),
                numpy.float64(4.2871796958262e-10),
                numpy.float64(1.8144139118029375e-9),
                numpy.float64(-8.446418336935521e-11),
                numpy.float64(-9.393014442613698e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999998898706),
                numpy.float64(2.9269750388241815e-17),
                numpy.float64(1.0280274043253105e-9),
                numpy.float64(1.0258127718643947e-25),
                numpy.float64(-4.69037503223423e-9),
                numpy.float64(2.6868263357192776e-25),
                numpy.float64(1.3923881588270678e-8),
                numpy.float64(1.0215719583347293e-26),
                numpy.float64(-3.0200396529164405e-8),
                numpy.float64(-3.0341404427383643e-24),
                numpy.float64(5.093855918924384e-8),
                numpy.float64(-1.26491032253105e-24),
                numpy.float64(-6.941561969253115e-8),
                numpy.float64(-1.906238391945843e-24),
                numpy.float64(7.835999014937245e-8),
                numpy.float64(4.612417273921599e-24),
                numpy.float64(-7.450458811574866e-8),
                numpy.float64(6.030270931051332e-8),
                numpy.float64(-4.1780962123189093e-8),
                numpy.float64(2.4791491157788154e-8),
                numpy.float64(-1.2521419454751683e-8),
                numpy.float64(5.292833687735786e-9),
                numpy.float64(-1.7974018642994245e-9),
                numpy.float64(4.388569115026798e-10),
                numpy.float64(-1.9609621485792536e-10),
                numpy.float64(-2.6806097976373242e-11),
                numpy.float64(8.406465661863257e-9),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999999966232),
                numpy.float64(-2.0091072344248352e-17),
                numpy.float64(3.2348317508052715e-10),
                numpy.float64(-5.709458130156454e-27),
                numpy.float64(-1.516327383189971e-9),
                numpy.float64(-5.724196939268177e-26),
                numpy.float64(4.630695347441817e-9),
                numpy.float64(-3.1895353117280617e-25),
                numpy.float64(-1.0347749759503435e-8),
                numpy.float64(9.5551086975915e-27),
                numpy.float64(1.8012822194836395e-8),
                numpy.float64(6.932449162267059e-25),
                numpy.float64(-2.5385634743564235e-8),
                numpy.float64(8.730888535249113e-25),
                numpy.float64(2.970985077088398e-8),
                numpy.float64(-2.5406646076718254e-25),
                numpy.float64(-2.9376452498564803e-8),
                numpy.float64(2.482355592494138e-8),
                numpy.float64(-1.8049603198922722e-8),
                numpy.float64(1.1321148151594448e-8),
                numpy.float64(-6.1098730118000125e-9),
                numpy.float64(2.8095758691191773e-9),
                numpy.float64(-1.0723493053854654e-9),
                numpy.float64(3.24471222909305e-10),
                numpy.float64(-4.95654563872958e-10),
                numpy.float64(-2.1419293251775755e-13),
                numpy.float64(2.3237362586541578e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999899583),
                numpy.float64(-6.6451054161579446e-18),
                numpy.float64(9.865679436750351e-11),
                numpy.float64(1.503844304548703e-27),
                numpy.float64(-4.747858228936106e-10),
                numpy.float64(-2.909474470625014e-26),
                numpy.float64(1.4903855836611663e-9),
                numpy.float64(-4.517008605186782e-26),
                numpy.float64(-3.4279783697201445e-9),
                numpy.float64(1.8396133131921812e-25),
                numpy.float64(6.151742686612928e-9),
                numpy.float64(1.9173214708773629e-25),
                numpy.float64(-8.954292994516636e-9),
                numpy.float64(7.191642219308645e-25),
                numpy.float64(1.084745222779003e-8),
                numpy.float64(3.6817902524769484e-25),
                numpy.float64(-1.1132063890824609e-8),
                numpy.float64(9.795897061687956e-9),
                numpy.float64(-7.44951765515685e-9),
                numpy.float64(4.9153626998197916e-9),
                numpy.float64(-2.8136920986472643e-9),
                numpy.float64(1.3901137154059322e-9),
                numpy.float64(-6.135920698166508e-10),
                numpy.float64(2.0304166773597606e-10),
                numpy.float64(3.650581144832584e-9),
                numpy.float64(8.114058153745852e-12),
                numpy.float64(-1.9965251617265346e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.999999999997104),
                numpy.float64(-9.826339493232492e-18),
                numpy.float64(2.916289271117541e-11),
                numpy.float64(-1.2458839809526398e-27),
                numpy.float64(-1.439917827614286e-10),
                numpy.float64(1.136081942872994e-26),
                numpy.float64(4.642519873526439e-10),
                numpy.float64(1.458180729223178e-26),
                numpy.float64(-1.0981248328563634e-9),
                numpy.float64(4.760201513874023e-26),
                numpy.float64(2.029520948685525e-9),
                numpy.float64(-2.005281926351588e-25),
                numpy.float64(-3.047419939283611e-9),
                numpy.float64(-5.692965891013187e-26),
                numpy.float64(3.815819569420859e-9),
                numpy.float64(4.101960638265388e-25),
                numpy.float64(-4.0571337221623465e-9),
                numpy.float64(3.7096123626722907e-9),
                numpy.float64(-2.9419742668831344e-9),
                numpy.float64(2.034062809659076e-9),
                numpy.float64(-1.2280018140217574e-9),
                numpy.float64(6.460366575690942e-10),
                numpy.float64(-3.1918886316037634e-10),
                numpy.float64(1.1339203389309166e-10),
                numpy.float64(3.2220053017594424e-9),
                numpy.float64(8.232123170432238e-12),
                numpy.float64(-1.7557475143102289e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.99999999999919),
                numpy.float64(4.1294737322387633e-17),
                numpy.float64(8.355308652070829e-12),
                numpy.float64(-4.406543999681489e-28),
                numpy.float64(-4.229875005110857e-11),
                numpy.float64(-6.011567129257003e-28),
                numpy.float64(1.3997317853846782e-10),
                numpy.float64(-3.763866713866672e-27),
                numpy.float64(-3.4020752482512714e-10),
                numpy.float64(2.1442715830611524e-26),
                numpy.float64(6.469282842093421e-10),
                numpy.float64(3.6707055834688105e-26),
                numpy.float64(-1.0009694729832743e-9),
                numpy.float64(6.457321362004817e-26),
                numpy.float64(1.2938003009913775e-9),
                numpy.float64(-8.168505286293334e-28),
                numpy.float64(-1.4229725473977753e-9),
                numpy.float64(1.3492718351282079e-9),
                numpy.float64(-1.1131648670418914e-9),
                numpy.float64(8.038276962430053e-10),
                numpy.float64(-5.095559532467125e-10),
                numpy.float64(2.835149788401815e-10),
                numpy.float64(-1.4073142054539327e-10),
                numpy.float64(5.794437167118883e-11),
                numpy.float64(3.487139925998161e-10),
                numpy.float64(5.870244900843723e-12),
                numpy.float64(-1.990446853148911e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999997803),
                numpy.float64(2.346911712718253e-17),
                numpy.float64(2.3201854169034982e-12),
                numpy.float64(1.669555100751534e-28),
                numpy.float64(-1.2035961850186897e-11),
                numpy.float64(-4.874032817501779e-28),
                numpy.float64(4.0850972926261856e-11),
                numpy.float64(-2.3482892023864046e-28),
                numpy.float64(-1.0194522374409617e-10),
                numpy.float64(1.5011931940262901e-27),
                numpy.float64(1.9928104739112077e-10),
                numpy.float64(-1.245640166582456e-26),
                numpy.float64(-3.174047514484875e-10),
                numpy.float64(-6.178245064947623e-27),
                numpy.float64(4.22991316756468e-10),
                numpy.float64(-1.1318907050654834e-26),
                numpy.float64(-4.805515602953351e-10),
                numpy.float64(4.717208478951883e-10),
                numpy.float64(-4.03978822688431e-10),
                numpy.float64(3.0383495526400123e-10),
                numpy.float64(-2.0154808384113582e-10),
                numpy.float64(1.179493762245256e-10),
                numpy.float64(-4.53023644037272e-11),
                numpy.float64(2.7477651288363966e-11),
                numpy.float64(-1.9995237638378988e-9),
                numpy.float64(3.5141718894942436e-12),
                numpy.float64(1.0718517581165633e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999423),
                numpy.float64(-5.171334842093867e-17),
                numpy.float64(6.244694333342759e-13),
                numpy.float64(4.408954172132678e-30),
                numpy.float64(-3.3174938645883407e-12),
                numpy.float64(1.2791582233401553e-28),
                numpy.float64(1.1541300959305615e-11),
                numpy.float64(-7.186826592793183e-28),
                numpy.float64(-2.955074938495945e-11),
                numpy.float64(-2.5356592366518112e-27),
                numpy.float64(5.93329521552471e-11),
                numpy.float64(-1.9434430326101943e-27),
                numpy.float64(-9.718856960553711e-11),
                numpy.float64(-1.04434892146743e-27),
                numpy.float64(1.3339147120962286e-10),
                numpy.float64(-3.7600195926620076e-27),
                numpy.float64(-1.5633442570528105e-10),
                numpy.float64(1.5862424420319577e-10),
                numpy.float64(-1.407454314089536e-10),
                numpy.float64(1.0999063706466391e-10),
                numpy.float64(-7.607872806948788e-11),
                numpy.float64(4.665494312770172e-11),
                numpy.float64(-2.157261407615398e-11),
                numpy.float64(1.2199421927545447e-11),
                numpy.float64(-4.921726894446402e-10),
                numpy.float64(1.8696738560924807e-12),
                numpy.float64(2.6247908184118332e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999852),
                numpy.float64(2.7861467917110073e-17),
                numpy.float64(1.629025847446949e-13),
                numpy.float64(3.6947762587336005e-30),
                numpy.float64(-8.857828045492785e-13),
                numpy.float64(-3.739620197384028e-29),
                numpy.float64(3.1566618049095696e-12),
                numpy.float64(1.2859109138346983e-28),
                numpy.float64(-8.286913347248204e-12),
                numpy.float64(-3.5107017144745846e-28),
                numpy.float64(1.707703798879182e-11),
                numpy.float64(-4.0214767367077843e-28),
                numpy.float64(-2.8742287795272965e-11),
                numpy.float64(-1.2250736785434612e-27),
                numpy.float64(4.058723568483742e-11),
                numpy.float64(2.0571538449008263e-27),
                numpy.float64(-4.901421200063233e-11),
                numpy.float64(5.1333543477402905e-11),
                numpy.float64(-4.7111485304175834e-11),
                numpy.float64(3.8176197496951325e-11),
                numpy.float64(-2.750063642738872e-11),
                numpy.float64(1.7586736428461324e-11),
                numpy.float64(-3.086926258500746e-13),
                numpy.float64(5.101691341280964e-12),
                numpy.float64(-1.2479228520238045e-9),
                numpy.float64(9.078090332975379e-13),
                numpy.float64(6.713241235818896e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999963),
                numpy.float64(1.85622823809438e-17),
                numpy.float64(4.118822368239712e-14),
                numpy.float64(8.76168588705423e-31),
                numpy.float64(-2.29109494233334e-13),
                numpy.float64(2.7538879702620627e-30),
                numpy.float64(8.358849665544811e-13),
                numpy.float64(5.619586023132011e-30),
                numpy.float64(-2.2484352318183393e-12),
                numpy.float64(1.8570715160597738e-28),
                numpy.float64(4.752002900829905e-12),
                numpy.float64(2.6532861822093285e-28),
                numpy.float64(-8.211422650547216e-12),
                numpy.float64(-5.141632088406669e-29),
                numpy.float64(1.1918867449722791e-11),
                numpy.float64(8.844826490224837e-29),
                numpy.float64(-1.481508402450954e-11),
                numpy.float64(1.5995532977348398e-11),
                numpy.float64(-1.5161534053847748e-11),
                numpy.float64(1.2716073581425988e-11),
                numpy.float64(-9.374961590723108e-12),
                numpy.float64(6.329414689292152e-12),
                numpy.float64(-3.1102053234870126e-11),
                numpy.float64(2.018346449240015e-12),
                numpy.float64(3.4965198966774965e-9),
                numpy.float64(4.0822830171533484e-13),
                numpy.float64(-1.8849605120444098e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999991),
                numpy.float64(1.395252447367525e-17),
                numpy.float64(1.009360830617358e-14),
                numpy.float64(-7.76712115876026e-31),
                numpy.float64(-5.740739724136226e-14),
                numpy.float64(-2.390787072282813e-30),
                numpy.float64(2.1430517843810727e-13),
                numpy.float64(-5.3565363058944055e-30),
                numpy.float64(-5.902945521027841e-13),
                numpy.float64(-3.792430221814909e-29),
                numpy.float64(1.2786285525026959e-12),
                numpy.float64(2.812036853452612e-29),
                numpy.float64(-2.266654750490405e-12),
                numpy.float64(-1.2546478914963295e-28),
                numpy.float64(3.378878599473075e-12),
                numpy.float64(1.556977096732069e-28),
                numpy.float64(-4.3186309826595696e-12),
                numpy.float64(4.801265913374001e-12),
                numpy.float64(-4.693874739577593e-12),
                numpy.float64(4.068033540998928e-12),
                numpy.float64(-3.0695969229508697e-12),
                numpy.float64(2.178171551828261e-12),
                numpy.float64(-1.9001950159272878e-11),
                numpy.float64(7.578902024633271e-13),
                numpy.float64(2.258423765369555e-9),
                numpy.float64(1.7160377823868072e-13),
                numpy.float64(-1.2173774212844132e-7),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9999999999999998),
                numpy.float64(1.8738728654048252e-17),
                numpy.float64(2.3974421125110683e-15),
                numpy.float64(-1.0976858906076976e-31),
                numpy.float64(-1.39351322789706e-14),
                numpy.float64(-3.0221994468751073e-31),
                numpy.float64(5.319949021017399e-14),
                numpy.float64(-2.951720758493802e-31),
                numpy.float64(-1.499659743302513e-13),
                numpy.float64(-6.464770655281349e-30),
                numpy.float64(3.327110432549603e-13),
                numpy.float64(-7.131392605203523e-30),
                numpy.float64(-6.046367199753878e-13),
                numpy.float64(-1.2734213572762082e-30),
                numpy.float64(9.249119232091348e-13),
                numpy.float64(9.760262374250483e-29),
                numpy.float64(-1.21444745286981e-12),
                numpy.float64(1.3888175331704227e-12),
                numpy.float64(-1.3987120669047127e-12),
                numpy.float64(1.2508033595711718e-12),
                numpy.float64(-9.551112659396687e-13),
                numpy.float64(7.176627352598861e-13),
                numpy.float64(-1.0925401093866823e-11),
                numpy.float64(2.708020620365338e-13),
                numpy.float64(1.3389072918696555e-9),
                numpy.float64(6.785683314544166e-14),
                numpy.float64(-7.21677711056978e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0),
                numpy.float64(-4.5844734362343966e-17),
                numpy.float64(5.519225130576564e-16),
                numpy.float64(3.4744751490836405e-32),
                numpy.float64(-3.2770399212798267e-15),
                numpy.float64(1.9600974178793977e-31),
                numpy.float64(1.2787642184046795e-14),
                numpy.float64(-6.517639424349667e-31),
                numpy.float64(-3.6870966093499917e-14),
                numpy.float64(2.2013133240336773e-30),
                numpy.float64(8.373225181675894e-14),
                numpy.float64(9.35810851480511e-31),
                numpy.float64(-1.5588782401872947e-13),
                numpy.float64(-1.0179241154197424e-29),
                numpy.float64(2.4451630830129224e-13),
                numpy.float64(5.0653408683670785e-30),
                numpy.float64(-3.2954944683632686e-13),
                numpy.float64(3.872772363441094e-13),
                numpy.float64(-4.0124949155664023e-13),
                numpy.float64(3.698545281021447e-13),
                numpy.float64(-3.2712484364306393e-13),
                numpy.float64(2.2662772391666276e-13),
                numpy.float64(4.980136447962663e-12),
                numpy.float64(9.22605157823058e-14),
                numpy.float64(-6.569620294004132e-10),
                numpy.float64(2.5355436145020103e-14),
                numpy.float64(3.5404049486391726e-8),
            ],
            shape=(27,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        47,
        27,
    ),
    dtype=numpy.float64,
)
T1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(1.0108892860517005), numpy.float64(-1.5234778603368577e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0218971486541166), numpy.float64(5.109225028973444e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0330248790212284), numpy.float64(7.600838874027088e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0442737824274138), numpy.float64(8.551889705537965e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0556451783605572), numpy.float64(1.759325738772092e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0671404006768237), numpy.float64(-7.899853966841582e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0787607977571199), numpy.float64(-6.656660436056593e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0905077326652577), numpy.float64(-3.046782079812471e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.102382583307841), numpy.float64(5.2660368715706944e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1143867425958924), numpy.float64(1.0410278456845571e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1265216186082418), numpy.float64(5.165856758795457e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1387886347566916), numpy.float64(8.912812676025408e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1511892299529827), numpy.float64(3.250710218863827e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1637248587775775), numpy.float64(3.8292048369240935e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1763969916502812), numpy.float64(5.554203254218079e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.189207115002721), numpy.float64(3.982015231465646e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.202156731452703), numpy.float64(6.644981499252301e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.215247359980469), numpy.float64(-7.712630692681488e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.22848053610687), numpy.float64(-1.89878163130253e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.241857812073484), numpy.float64(4.658027591836937e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.255380757024691), numpy.float64(-6.7113898212968784e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2690509571917332), numpy.float64(2.667932131342186e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2828700160787783), numpy.float64(1.713594918243561e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2968395546510096), numpy.float64(2.5382502794888315e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3109612115247644), numpy.float64(-7.181536135519454e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3252366431597413), numpy.float64(-2.8587312100388614e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.339667524053303), numpy.float64(8.927282594831732e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3542555469368927), numpy.float64(7.70094837980299e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3690024229745905), numpy.float64(9.593797919118849e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.383909881963832), numpy.float64(-6.770511658794786e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3989796725383112), numpy.float64(-9.614213209051323e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4142135623730951), numpy.float64(-9.667293313452913e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.42961333839197), numpy.float64(-1.2031642489053655e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4451808069770467), numpy.float64(-3.0237581349939873e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.460917794180647), numpy.float64(-5.600377186075216e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4768261459394993), numpy.float64(-3.483994556892796e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4929077282912648), numpy.float64(1.4192920154284036e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5091644275934228), numpy.float64(-1.016455327754295e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5255981507445384), numpy.float64(-1.1024941712342561e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5422108254079407), numpy.float64(7.949834809697621e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.559004400237837), numpy.float64(3.7812070533575275e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5759808451078865), numpy.float64(-1.0136916471278304e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.593142151342267), numpy.float64(-1.0094406542311964e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6104903319492543), numpy.float64(2.4707192569797888e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6280274218573478), numpy.float64(-6.712955084707084e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.645755478153965), numpy.float64(-1.0125679913674773e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6636765803267364), numpy.float64(5.8909926967131e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.681792830507429), numpy.float64(8.199010020581497e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7001063537185235), numpy.float64(-8.0237193703977e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.718619298122478), numpy.float64(-1.851380418263111e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7373338352737062), numpy.float64(3.164389299292957e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7562521603732995), numpy.float64(2.960140695448873e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7753764925265212), numpy.float64(6.429731796556572e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7947090750031072), numpy.float64(1.8227458427912087e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8142521755003989), numpy.float64(-9.969531538920349e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8340080864093424), numpy.float64(3.283107224245627e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8539791250833855), numpy.float64(9.761887490727594e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8741676341103), numpy.float64(-6.122763413004143e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8945759815869656), numpy.float64(3.4034035352165297e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9152065613971474), numpy.float64(-1.0619946056195963e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9360617934922943), numpy.float64(1.0332385960676326e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9571441241754002), numpy.float64(8.960767791036668e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.978456026387951), numpy.float64(4.0388753109278167e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        64,
        2,
    ),
    dtype=numpy.float64,
)
T2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(1.0001692397053021), numpy.float64(9.336185335478462e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0003385080526823), numpy.float64(-5.141333931318957e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0005078050469876), numpy.float64(6.962424022020573e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0006771306930664), numpy.float64(-5.1151232976856676e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0008464849957674), numpy.float64(8.422990024586487e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.001015867959941), numpy.float64(-2.824522074776168e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0011852795904375), numpy.float64(-7.180424565592132e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0013547198921082), numpy.float64(-1.8973728416792993e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0015241888698057), numpy.float64(9.060441067269122e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0016936865283832), numpy.float64(-7.17327634990032e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0018632128726943), numpy.float64(-1.330719624672266e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.002032767907594), numpy.float64(2.5726925943221118e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.002202351637938), numpy.float64(-3.929937785484517e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0023719640685822), numpy.float64(8.461377247994717e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0025416052043845), numpy.float64(-4.19488324163994e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0027112750502025), numpy.float64(-3.636615928692264e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0028809736108952), numpy.float64(-2.6109440632439383e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0030507008913223), numpy.float64(1.753078477982332e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0032204568963443), numpy.float64(5.753923525628267e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0033902416308227), numpy.float64(-8.684922005117956e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0035600550996193), numpy.float64(9.490035430981778e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0037298973075977), numpy.float64(-8.710380605818422e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.003899768259621), numpy.float64(3.4958916958571545e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.004069667960554), numpy.float64(9.753787549840241e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0042395964152628), numpy.float64(-1.0576221196292857e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0044095536286128), numpy.float64(4.209188738127126e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0045795396054717), numpy.float64(-1.6700166857554788e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0047495543507072), numpy.float64(-1.6231463554124514e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.004919597869188), numpy.float64(2.3028539278028117e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0050896701657839), numpy.float64(1.6418046976773032e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.005259771245365), numpy.float64(3.7266984318284137e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0054299011128027), numpy.float64(9.499186535455032e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0056000597729693), numpy.float64(-8.680931314444582e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.005770247230737), numpy.float64(4.000547491030117e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.00594046349098), numpy.float64(7.190499111509974e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.006110708558573), numpy.float64(-1.3908068671065783e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.006280982438391), numpy.float64(-8.14020864257305e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.00645128513531), numpy.float64(-5.762151043749534e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0066216166542072), numpy.float64(6.745278477310457e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0067919769999607), numpy.float64(1.8998557240346296e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.006962366177449), numpy.float64(-9.637430032316407e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0071327841915512), numpy.float64(-1.2528654462453979e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.007303231047148), numpy.float64(3.020578887843694e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0074737067491204), numpy.float64(-4.869394258608565e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0076442113023503), numpy.float64(5.224029937687453e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0078147447117207), numpy.float64(-9.361543551478456e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.007985306982115), numpy.float64(-8.65251323306195e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0081558981184175), numpy.float64(-3.252058756084308e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0083265181255139), numpy.float64(-9.917232268060914e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0084971670082898), numpy.float64(-7.136047404162523e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0086678447716324), numpy.float64(-1.726868371224322e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0088385514204294), numpy.float64(-6.61995469367394e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0090092869595693), numpy.float64(3.5654569015130204e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0091800513939415), numpy.float64(3.717310013708818e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0093508447284363), numpy.float64(7.062572406825528e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0095216669679448), numpy.float64(-1.432141230342882e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0096925181173586), numpy.float64(1.566818801313411e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0098633981815708), numpy.float64(-1.1043695780393688e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0100343071654745), numpy.float64(-5.767317427160398e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0102052450739643), numpy.float64(4.835484978440383e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0103762119119353), numpy.float64(7.015121289715442e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0105472076842836), numpy.float64(7.161802873619574e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.010718232395906), numpy.float64(1.050465913408405e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        64,
        2,
    ),
    dtype=numpy.float64,
)
E2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[28]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0),
        numpy.float64(-2.465190328815662e-32),
        numpy.float64(1.0),
        numpy.float64(-1.4852771731114363e-30),
        numpy.float64(0.5),
        numpy.float64(3.1160005756229966e-29),
        numpy.float64(0.16666666666666666),
        numpy.float64(9.251858539263798e-18),
        numpy.float64(0.041666666666666664),
        numpy.float64(2.3129646281924797e-18),
        numpy.float64(0.008333333333333333),
        numpy.float64(1.1564812876129254e-19),
        numpy.float64(0.001388888888888889),
        numpy.float64(-5.3004917668737603e-20),
        numpy.float64(0.0001984126984126984),
        numpy.float64(1.7880653187687483e-22),
        numpy.float64(2.48015873015873e-5),
        numpy.float64(2.755731922398589e-6),
        numpy.float64(2.755731922398594e-7),
        numpy.float64(2.5052108385446677e-8),
        numpy.float64(2.0876756987797107e-9),
        numpy.float64(1.6059043830556912e-10),
        numpy.float64(1.1470745657226231e-11),
        numpy.float64(7.64716844511659e-13),
        numpy.float64(4.779449159869906e-14),
        numpy.float64(2.8095145140663194e-15),
        numpy.float64(1.5683432239737448e-16),
        numpy.float64(1.1600760589882384e-17),
    ],
    shape=(28,),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.114501953125),
        numpy.float64(0.16887364264604549),
        numpy.float64(0.216796875),
        numpy.float64(0.26171875),
        numpy.float64(0.3046875),
        numpy.float64(0.3466796875),
    ],
    shape=(6,),
    dtype=numpy.float64,
)
T: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[6], typing.Literal[13]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.5641895835477563),
                numpy.float64(7.647004952477486e-18),
                numpy.float64(-0.2820947917738781),
                numpy.float64(0.42314218766074435),
                numpy.float64(-1.0578554691012052),
                numpy.float64(3.7024941194957735),
                numpy.float64(-16.6612169178168),
                numpy.float64(91.63533875620472),
                numpy.float64(-595.4359370412257),
                numpy.float64(4446.443092570289),
                numpy.float64(-36478.90573642061),
                numpy.float64(288283.1949764638),
                numpy.float64(-1515381.251358662),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895835477414),
                numpy.float64(3.858173186128904e-17),
                numpy.float64(-0.2820947917645012),
                numpy.float64(0.4231421849555239),
                numpy.float64(-1.0578549971769506),
                numpy.float64(3.702438586482678),
                numpy.float64(-16.656562976092594),
                numpy.float64(91.34974719060226),
                numpy.float64(-582.4733581503226),
                numpy.float64(4014.6914180887647),
                numpy.float64(-26297.342366520606),
                numpy.float64(133714.0146805139),
                numpy.float64(-366873.4678479126),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895835425426),
                numpy.float64(-2.4812256700262752e-17),
                numpy.float64(-0.2820947900148262),
                numpy.float64(0.42314191474816987),
                numpy.float64(-1.0578296675944567),
                numpy.float64(3.700833316494298),
                numpy.float64(-16.58415774465104),
                numpy.float64(88.9717697495384),
                numpy.float64(-525.467340132716),
                numpy.float64(3035.2162385530473),
                numpy.float64(-14795.286672552795),
                numpy.float64(50606.20879338539),
                numpy.float64(-87157.52348559917),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895833382452),
                numpy.float64(4.696952985334286e-18),
                numpy.float64(-0.2820947456414857),
                numpy.float64(0.42313749729457806),
                numpy.float64(-1.057563342659014),
                numpy.float64(3.6900186094921534),
                numpy.float64(-16.273305052376703),
                numpy.float64(82.51321360342821),
                numpy.float64(-428.4142075669796),
                numpy.float64(2001.127133704334),
                numpy.float64(-7354.215544168671),
                numpy.float64(18066.525349867195),
                numpy.float64(-21673.375264627368),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895806410706),
                numpy.float64(-2.1261591242025352e-18),
                numpy.float64(-0.2820943311657056),
                numpy.float64(0.42310836013936554),
                numpy.float64(-1.0563259237811309),
                numpy.float64(3.6547299331296594),
                numpy.float64(-15.563506246167252),
                numpy.float64(72.2354272694362),
                numpy.float64(-321.26267609231724),
                numpy.float64(1212.8392722805124),
                numpy.float64(-3457.0200430098025),
                numpy.float64(6415.03090176916),
                numpy.float64(-5718.367637061924),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.564189562016096),
                numpy.float64(-1.3646833342401087e-17),
                numpy.float64(-0.2820921865504735),
                numpy.float64(0.42299556202270244),
                numpy.float64(-1.052748103511103),
                numpy.float64(3.5786738170542884),
                numpy.float64(-14.42562102439255),
                numpy.float64(60.008230707633),
                numpy.float64(-226.8912530224089),
                numpy.float64(700.137134089562),
                numpy.float64(-1589.8241014069172),
                numpy.float64(2312.84706657153),
                numpy.float64(-1600.1859955754123),
            ],
            shape=(13,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        6,
        13,
    ),
    dtype=numpy.float64,
)
lut_0_1_2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[22], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(1.7210087498462123),
                numpy.float64(0.01493819759435233),
                numpy.float64(7.523482431670088e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7309411500703078),
                numpy.float64(0.014368337483585238),
                numpy.float64(5.877232323774505e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.8198487128873029),
                numpy.float64(0.010063063920083127),
                numpy.float64(3.3832294968564035e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.0987392521837647),
                numpy.float64(0.00299680448555772),
                numpy.float64(1.0809639350164327e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2243252960512105),
                numpy.float64(0.0016570629364367816),
                numpy.float64(9.48044438846709e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.4343658019975942),
                numpy.float64(0.000575909858936877),
                numpy.float64(8.809961886149042e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.9264363241126365),
                numpy.float64(3.4942251851025195e-5),
                numpy.float64(-1.6301164381411856e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.9972309555481),
                numpy.float64(2.247931491829965e-5),
                numpy.float64(-5.4801800784617034e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.0734546620407888),
                numpy.float64(1.3831364682395208e-5),
                numpy.float64(6.7180987054323274e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.359365252943638),
                numpy.float64(7.045042494010229e-10),
                numpy.float64(-3.939940884805368e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.579862787185666),
                numpy.float64(2.994921939469736e-15),
                numpy.float64(-1.7455546717558111e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.488908391743213),
                numpy.float64(4.44495227198847e-20),
                numpy.float64(6.662895953862475e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.640330194444573),
                numpy.float64(5.9520792340377164e-21),
                numpy.float64(4.80008432397717e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.7413566645257585),
                numpy.float64(6.798226027108267e-28),
                numpy.float64(-3.9950227285290395e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.697207207029628),
                numpy.float64(9.090172112447829e-35),
                numpy.float64(1.4220455586907824e-66),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(10.320641227005803),
                numpy.float64(2.9960597181104564e-48),
                numpy.float64(-3.0385816786431353e-64),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(11.744255300736704),
                numpy.float64(6.009978864193481e-62),
                numpy.float64(5.512979099327836e-93),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(13.193582885893838),
                numpy.float64(1.076241874870638e-77),
                numpy.float64(-9.588073174409622e-94),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(17.69666381869245),
                numpy.float64(3.118964941245991e-138),
                numpy.float64(-2.9833362924800817e-154),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(17.82856312063343),
                numpy.float64(2.856269481809144e-140),
                numpy.float64(-2.3307314785000643e-156),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(19.57013253617069),
                numpy.float64(1.3451928153499513e-168),
                numpy.float64(-5.667943613231103e-200),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(20.554265199951335),
                numpy.float64(9.082922114388047e-186),
                numpy.float64(8.165126103939126e-202),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        22,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[10]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.079345703125),
        numpy.float64(0.1171875),
        numpy.float64(0.15576171875),
        numpy.float64(0.19775390625),
        numpy.float64(0.24462890625),
        numpy.float64(0.2978515625),
        numpy.float64(0.3603515625),
        numpy.float64(0.43359375),
        numpy.float64(0.521484375),
        numpy.float64(0.59375),
    ],
    shape=(10,),
    dtype=numpy.float64,
)
Tacc: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[10], typing.Literal[30]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.5641895835477563),
                numpy.float64(7.667729802857718e-18),
                numpy.float64(-0.28209479177387814),
                numpy.float64(-3.83384565925055e-18),
                numpy.float64(0.42314218766081724),
                numpy.float64(-2.205016416214948e-17),
                numpy.float64(-1.057855469152043),
                numpy.float64(8.831942536270353e-18),
                numpy.float64(3.702494142032088),
                numpy.float64(-1.9692866104249124e-16),
                numpy.float64(-16.661223639101003),
                numpy.float64(3.4687813486274074e-16),
                numpy.float64(91.63672999273122),
                numpy.float64(-595.6387362732748),
                numpy.float64(4467.287949317636),
                numpy.float64(-37971.36577242894),
                numpy.float64(360628.3497510521),
                numpy.float64(-3773902.7684403737),
                numpy.float64(42233760.788784124),
                numpy.float64(-454972518.7899503),
                numpy.float64(3361145680.4820256),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895835477563),
                numpy.float64(7.6667756783267e-18),
                numpy.float64(-0.28209479177387814),
                numpy.float64(-2.177334705815657e-18),
                numpy.float64(0.42314218766081585),
                numpy.float64(2.28337782166817e-17),
                numpy.float64(-1.057855469151368),
                numpy.float64(-5.738044006774438e-17),
                numpy.float64(3.702494141796606),
                numpy.float64(-1.9281047977297242e-16),
                numpy.float64(-16.661223578607068),
                numpy.float64(-5.978233793579504e-16),
                numpy.float64(91.63671815218297),
                numpy.float64(-595.6369350587158),
                numpy.float64(4467.0729351943155),
                numpy.float64(-37951.225289583876),
                numpy.float64(359165.8059472107),
                numpy.float64(-3694121.6595779625),
                numpy.float64(39184292.679484114),
                numpy.float64(-386143833.9212595),
                numpy.float64(2954682649.443291),
                numpy.float64(-12374518667.253805),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895835477563),
                numpy.float64(6.339372289586882e-18),
                numpy.float64(-0.28209479177387686),
                numpy.float64(-2.4294653068256625e-17),
                numpy.float64(0.4231421876602583),
                numpy.float64(3.844728537246741e-18),
                numpy.float64(-1.0578554689966146),
                numpy.float64(2.9436261486456877e-17),
                numpy.float64(3.7024941117530807),
                numpy.float64(1.2524718348813878e-16),
                numpy.float64(-16.661219250124283),
                numpy.float64(-1.7447115213535035e-15),
                numpy.float64(91.63623924809386),
                numpy.float64(-595.5954335243641),
                numpy.float64(4464.22891031675),
                numpy.float64(-37796.987567180346),
                numpy.float64(352602.52261007257),
                numpy.float64(-3479446.5911089475),
                numpy.float64(33995673.81648493),
                numpy.float64(-300275909.90185946),
                numpy.float64(2140066765.5815692),
                numpy.float64(-10521394661.449703),
                numpy.float64(26047493437.228584),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.564189583547756),
                numpy.float64(4.666226993377061e-17),
                numpy.float64(-0.28209479177370234),
                numpy.float64(1.4082510451563728e-17),
                numpy.float64(0.42314218761109934),
                numpy.float64(1.0148558101880838e-17),
                numpy.float64(-1.0578554603105932),
                numpy.float64(5.78872327132918e-17),
                numpy.float64(3.7024930329215513),
                numpy.float64(1.5441277693621195e-16),
                numpy.float64(-16.661119282667528),
                numpy.float64(-6.259901930645307e-16),
                numpy.float64(91.62908410778834),
                numpy.float64(-595.1916178612591),
                numpy.float64(4446.058614896989),
                numpy.float64(-37142.86800398835),
                numpy.float64(333833.63837402867),
                numpy.float64(-3055271.6095695137),
                numpy.float64(26614952.3330006),
                numpy.float64(-205275594.90862727),
                numpy.float64(1299766985.4540102),
                numpy.float64(-6182106199.785002),
                numpy.float64(19325340540.437634),
                numpy.float64(-29485185813.721485),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895835477316),
                numpy.float64(-1.9453142008667952e-17),
                numpy.float64(-0.28209479176387714),
                numpy.float64(9.987775756469876e-18),
                numpy.float64(0.4231421857343796),
                numpy.float64(-6.499173474679922e-19),
                numpy.float64(-1.057855234503067),
                numpy.float64(-8.077837544491385e-17),
                numpy.float64(3.7024738523517144),
                numpy.float64(1.6388473269105723e-16),
                numpy.float64(-16.65989792252481),
                numpy.float64(3.797119187755615e-16),
                numpy.float64(91.56867933677019),
                numpy.float64(-592.8205953307569),
                numpy.float64(4371.258985960886),
                numpy.float64(-35235.42256091324),
                numpy.float64(294525.7022803388),
                numpy.float64(-2404813.778906805),
                numpy.float64(18088606.80185507),
                numpy.float64(-118801277.30027173),
                numpy.float64(647465335.6001956),
                numpy.float64(-2770068115.1277504),
                numpy.float64(8643284893.52024),
                numpy.float64(-17389559003.657627),
                numpy.float64(16867786875.78021),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.564189583546676),
                numpy.float64(3.5870613717558605e-17),
                numpy.float64(-0.2820947914648557),
                numpy.float64(-2.0884820752603522e-17),
                numpy.float64(0.4231421454551935),
                numpy.float64(-1.440267909453363e-17),
                numpy.float64(-1.0578518046837668),
                numpy.float64(8.266762884069868e-17),
                numpy.float64(3.7022668668590026),
                numpy.float64(1.9414562875687878e-17),
                numpy.float64(-16.650492629026555),
                numpy.float64(4.583681218351e-16),
                numpy.float64(91.23507213820685),
                numpy.float64(-583.373395117111),
                numpy.float64(4154.704358693613),
                numpy.float64(-31187.214320133164),
                numpy.float64(232675.42231374935),
                numpy.float64(-1634615.4265487725),
                numpy.float64(10334739.69180606),
                numpy.float64(-56615324.154469594),
                numpy.float64(259588387.57249853),
                numpy.float64(-960408773.9307239),
                numpy.float64(2739126983.0475926),
                numpy.float64(-5631182782.028261),
                numpy.float64(7408894814.893261),
                numpy.float64(-4677392478.890542),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895835175049),
                numpy.float64(3.6247203396235625e-17),
                numpy.float64(-0.28209478553490464),
                numpy.float64(5.974023098419595e-19),
                numpy.float64(0.42314157051865275),
                numpy.float64(1.0995437374742217e-17),
                numpy.float64(-1.057816449953662),
                numpy.float64(-6.963870429228678e-17),
                numpy.float64(3.7007203420568295),
                numpy.float64(2.2119358115864857e-16),
                numpy.float64(-16.599344561465774),
                numpy.float64(-1.7447450704234888e-16),
                numpy.float64(89.90834920605516),
                numpy.float64(-555.7481318020351),
                numpy.float64(3686.080287067207),
                numpy.float64(-24653.83835183495),
                numpy.float64(157517.88541486234),
                numpy.float64(-921422.8772077579),
                numpy.float64(4777466.5598296765),
                numpy.float64(-21389797.698887892),
                numpy.float64(80759001.94762142),
                numpy.float64(-250787278.74847233),
                numpy.float64(621427502.2662483),
                numpy.float64(-1178640107.7619624),
                numpy.float64(1604248282.677287),
                numpy.float64(-1393630037.6669393),
                numpy.float64(580010784.5001532),
                numpy.float64(0.0),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895829542227),
                numpy.float64(4.544804060822149e-17),
                numpy.float64(-0.2820947025185363),
                numpy.float64(1.999028037948073e-17),
                numpy.float64(0.4231357182433909),
                numpy.float64(1.775923084764696e-17),
                numpy.float64(-1.0575539601357133),
                numpy.float64(-1.874152037419873e-17),
                numpy.float64(3.692316328102489),
                numpy.float64(-3.5927271461431483e-17),
                numpy.float64(-16.39512605787702),
                numpy.float64(-3.4782691520945375e-17),
                numpy.float64(85.99941060334751),
                numpy.float64(-495.3902748358405),
                numpy.float64(2922.4751915526404),
                numpy.float64(-16661.04259572395),
                numpy.float64(87931.94361254282),
                numpy.float64(-416779.97313099244),
                numpy.float64(1735393.1692656144),
                numpy.float64(-6236412.241962352),
                numpy.float64(19029400.224179026),
                numpy.float64(-48451029.547454104),
                numpy.float64(100800713.03356215),
                numpy.float64(-166671411.5204398),
                numpy.float64(210451055.15194634),
                numpy.float64(-190457440.67864043),
                numpy.float64(109950648.23735619),
                numpy.float64(-30407703.280917987),
                numpy.float64(0.0),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895749791672),
                numpy.float64(-5.608328916416345e-18),
                numpy.float64(-0.28209384643727353),
                numpy.float64(2.6674443920028875e-17),
                numpy.float64(0.4230916429443067),
                numpy.float64(-1.8198892930244498e-17),
                numpy.float64(-1.056105921526934),
                numpy.float64(-3.6640707159867717e-17),
                numpy.float64(3.6582481901634574),
                numpy.float64(6.156403328338436e-17),
                numpy.float64(-15.784621918399699),
                numpy.float64(-7.941348351924912e-16),
                numpy.float64(77.34787732896534),
                numpy.float64(-396.0493340552098),
                numpy.float64(1983.1691238492751),
                numpy.float64(-9270.085662372514),
                numpy.float64(39230.565177054676),
                numpy.float64(-147287.7077053166),
                numpy.float64(483513.0539367402),
                numpy.float64(-1371550.1873408502),
                numpy.float64(3324171.725369776),
                numpy.float64(-6799451.759999791),
                numpy.float64(11564110.78426811),
                numpy.float64(-16039409.005459972),
                numpy.float64(17664520.086326193),
                numpy.float64(-14852373.65588207),
                numpy.float64(8952020.93050328),
                numpy.float64(-3443451.2328741956),
                numpy.float64(634927.2969859696),
                numpy.float64(0.0),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5641895264656439),
                numpy.float64(3.241874539337608e-17),
                numpy.float64(-0.2820898555934705),
                numpy.float64(-2.5562919746079237e-17),
                numpy.float64(0.4229341370143384),
                numpy.float64(-1.1561605058307385e-17),
                numpy.float64(-1.0521381058488168),
                numpy.float64(-5.547165962362225e-18),
                numpy.float64(3.5866473774257357),
                numpy.float64(-1.6653392429049838e-16),
                numpy.float64(-14.8000940670869),
                numpy.float64(-3.7423585181790176e-16),
                numpy.float64(66.6361733311029),
                numpy.float64(-301.5318697480832),
                numpy.float64(1295.4679111027424),
                numpy.float64(-5097.874077524315),
                numpy.float64(17973.21835200849),
                numpy.float64(-55976.49294175712),
                numpy.float64(152470.89016996932),
                numpy.float64(-360231.1922925247),
                numpy.float64(732298.9941818622),
                numpy.float64(-1269429.9868300215),
                numpy.float64(1856097.9248175344),
                numpy.float64(-2257190.3575719576),
                numpy.float64(2240425.8366998197),
                numpy.float64(-1767777.390188145),
                numpy.float64(1066314.2280850052),
                numpy.float64(-461743.02854043676),
                numpy.float64(127794.46327024109),
                numpy.float64(-16979.98023939059),
            ],
            shape=(30,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        10,
        30,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[17], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-9.839095376804142e-17),
                numpy.float64(1.0000000000000002),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.855185839123727e-16),
                numpy.float64(1.000000000000001),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.2469014743453666e-15),
                numpy.float64(1.0000000000000038),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.0662100291288697e-15),
                numpy.float64(1.0000000000000024),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.7889758099948575e-15),
                numpy.float64(1.0000000000000078),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.6082843647783605e-15),
                numpy.float64(1.0000000000000064),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.4275929195618636e-15),
                numpy.float64(1.000000000000005),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.3543809959032205e-11),
                numpy.float64(1.0000000000152827),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.2480597312614749e-11),
                numpy.float64(1.0000000000140827),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.207877064611988e-10),
                numpy.float64(1.000000000474808),
                numpy.float64(1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.978902847907562e-8),
                numpy.float64(1.0000000561809024),
                numpy.float64(1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.4925048122861422e-6),
                numpy.float64(1.0000039408696713),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.201913520939e-5),
                numpy.float64(1.0000474135167619),
                numpy.float64(-1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0003152647487636044),
                numpy.float64(1.0003557381628385),
                numpy.float64(1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0020784191828696354),
                numpy.float64(1.0023452415294292),
                numpy.float64(1.1102230246251564e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.11442522279049103),
                numpy.float64(1.1285537373980785),
                numpy.float64(1.1102230246251563e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.975168349637948),
                numpy.float64(1.9947828311053846),
                numpy.float64(1.1102230246251563e-16),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        17,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[29], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(4.919547688402071e-17),
                numpy.float64(0.9999999999999999),
                numpy.float64(5.5511151231257815e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.4275929195618636e-16),
                numpy.float64(0.9999999999999994),
                numpy.float64(5.5511151231257815e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0331050145644348e-15),
                numpy.float64(0.9999999999999988),
                numpy.float64(5.5511151231257815e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6234507371726833e-15),
                numpy.float64(0.9999999999999981),
                numpy.float64(5.5511151231257815e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2137964597809318e-15),
                numpy.float64(0.9999999999999974),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.8041421823891803e-15),
                numpy.float64(0.9999999999999968),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.3944879049974288e-15),
                numpy.float64(0.9999999999999961),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.2402986563073746e-12),
                numpy.float64(0.9999999999929586),
                numpy.float64(-5.5511151231257815e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.771904979516102e-12),
                numpy.float64(0.9999999999923587),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.925250229213085e-11),
                numpy.float64(0.9999999999782759),
                numpy.float64(-5.5511151231257815e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.738379983861333e-9),
                numpy.float64(0.9999999923965525),
                numpy.float64(-5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0563735748533497e-8),
                numpy.float64(0.9999999880801006),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.778147317001403e-8),
                numpy.float64(0.9999999686519644),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.46126706323139e-8),
                numpy.float64(0.9999999158086169),
                numpy.float64(-5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.003019464906865681),
                numpy.float64(0.9965929090576605),
                numpy.float64(-5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.11442522279049103),
                numpy.float64(0.8714462626019214),
                numpy.float64(2.3616646519579948e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.29898478160472164),
                numpy.float64(0.6724205141579572),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8304470082213338),
                numpy.float64(0.24022306623565587),
                numpy.float64(9.863311572998458e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.8677245158042577),
                numpy.float64(0.2197670528304438),
                numpy.float64(-6.369083707149132e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9667319185877572),
                numpy.float64(0.1715734707941544),
                numpy.float64(-1.3877787807814452e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9948548540264539),
                numpy.float64(0.1594460034615386),
                numpy.float64(-2.5034997691081706e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1397476179341788),
                numpy.float64(0.10699533809350785),
                numpy.float64(-1.0632338784928077e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.2265812299318992),
                numpy.float64(0.08280320553126813),
                numpy.float64(2.2593687729512042e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3461263912952595),
                numpy.float64(0.05694793738101517),
                numpy.float64(8.27441384567298e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4589825465013624),
                numpy.float64(0.039082908794555137),
                numpy.float64(5.6279289287778806e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4659619104000299),
                numpy.float64(0.038155231821242606),
                numpy.float64(4.760852732476088e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.602453194363033),
                numpy.float64(0.023438464987446006),
                numpy.float64(-5.108623330639295e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6417299330484112),
                numpy.float64(0.020246037984261434),
                numpy.float64(-2.4165073500220545e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.683726202879563),
                numpy.float64(0.017258756161161053),
                numpy.float64(-1.7347234759767998e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        29,
        3,
    ),
    dtype=numpy.float64,
)


def fast_two_sum(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    hi[()] = (a) + (b)
    e = numpy.array((hi) - (a))
    lo[()] = (b) - (e)


def two_sum(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    hi[()] = (a) + (b)
    aa: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    aa = numpy.array((hi) - (b))
    bb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    bb = numpy.array((hi) - (aa))
    da: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    da = numpy.array((a) - (aa))
    db: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    db = numpy.array((b) - (bb))
    lo[()] = (da) + (db)


def a_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    hi[()] = (a) * (b)
    lo[()] = _utils.mul_add_float64(numpy.array(a), numpy.array(b), numpy.array(-(hi)))


def cr_erf_fast(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    z: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    z = numpy.array(z, copy=True)
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (z) < (numpy.float64(0.0625)):
        z2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        a_mul(z2h, z2l, z, z)
        z4 = numpy.array((z2h) * (z2h))
        c9: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c9 = numpy.array(
            _utils.mul_add_float64(
                numpy.array(numpy.float64(-0.0008537735898387047)),
                numpy.array(z2h),
                numpy.array(numpy.float64(0.005223974478269176)),
            )
        )
        c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c5 = numpy.array(
            _utils.mul_add_float64(
                numpy.array(numpy.float64(-0.02686617064150544)),
                numpy.array(z2h),
                numpy.array(numpy.float64(0.11283791670954989)),
            )
        )
        c5 = numpy.array(
            _utils.mul_add_float64(numpy.array(c9), numpy.array(z4), numpy.array(c5))
        )
        a_mul(th, tl, z2h, c5)
        fast_two_sum(h, l, numpy.array(numpy.float64(-0.37612638903183754)), th)
        l[()] = (l) + ((tl) + (numpy.float64(1.3488819958138915e-17)))
        h_copy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        h_copy = numpy.array(h)
        a_mul(th, tl, z2h, numpy.array(h))
        tl = numpy.array(
            (tl)
            + (
                _utils.mul_add_float64(
                    numpy.array(z2h),
                    numpy.array(l),
                    numpy.array(numpy.float64(1.5335458324517626e-17)),
                )
            )
        )
        fast_two_sum(h, l, numpy.array(numpy.float64(1.1283791670955126)), th)
        l[()] = (l) + (
            _utils.mul_add_float64(
                numpy.array(z2l), numpy.array(h_copy), numpy.array(tl)
            )
        )
        a_mul(h, tl, numpy.array(h), z)
        l[()] = _utils.mul_add_float64(numpy.array(l), numpy.array(z), numpy.array(tl))
        return numpy.array(numpy.float64(2.4881592825595072e-21))

    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(numpy.floor((numpy.float64(16.0)) * (z)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    i = numpy.array(
        ((numpy.float64(16.0)) * (z)).astype(numpy.uint32, casting="unsafe")
    )
    z = numpy.array(((z) - (numpy.float64(0.03125))) - ((numpy.float64(0.0625)) * (v)))
    c: numpy.ndarray[tuple[typing.Literal[13]], numpy.dtype[numpy.float64]]
    c = (C)[((i) - (numpy.uint32(1))).astype(numpy.uintp, casting="safe"), :]
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4_0 = numpy.array((z2) * (z2))
    c9_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c9_0 = numpy.array(
        _utils.mul_add_float64(
            numpy.array((c)[numpy.uintp(12)]),
            numpy.array(z),
            numpy.array((c)[numpy.uintp(11)]),
        )
    )
    c7: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c7 = numpy.array(
        _utils.mul_add_float64(
            numpy.array((c)[numpy.uintp(10)]),
            numpy.array(z),
            numpy.array((c)[numpy.uintp(9)]),
        )
    )
    c5_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c5_0 = numpy.array(
        _utils.mul_add_float64(
            numpy.array((c)[numpy.uintp(8)]),
            numpy.array(z),
            numpy.array((c)[numpy.uintp(7)]),
        )
    )
    c3h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c3l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fast_two_sum(
        c3h,
        c3l,
        numpy.array((c)[numpy.uintp(5)]),
        numpy.array((z) * ((c)[numpy.uintp(6)])),
    )
    c7 = numpy.array(
        _utils.mul_add_float64(numpy.array(c9_0), numpy.array(z2), numpy.array(c7))
    )
    fast_two_sum(c3h, tl, c3h, numpy.array((c5_0) * (z2)))
    c3l = numpy.array((c3l) + (tl))
    fast_two_sum(c3h, tl, c3h, numpy.array((c7) * (z4_0)))
    c3l = numpy.array((c3l) + (tl))
    c2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a_mul(th, tl, z, c3h)
    fast_two_sum(c2h, c2l, numpy.array((c)[numpy.uintp(4)]), th)
    c2l = numpy.array(
        (c2l)
        + (_utils.mul_add_float64(numpy.array(z), numpy.array(c3l), numpy.array(tl)))
    )
    a_mul(th, tl, z, c2h)
    fast_two_sum(h, l, numpy.array((c)[numpy.uintp(2)]), th)
    l[()] = (l) + (
        (tl)
        + (
            _utils.mul_add_float64(
                numpy.array(z), numpy.array(c2l), numpy.array((c)[numpy.uintp(3)])
            )
        )
    )
    a_mul(th, tl, z, numpy.array(h))
    tl = numpy.array(
        _utils.mul_add_float64(numpy.array(z), numpy.array(l), numpy.array(tl))
    )
    fast_two_sum(h, l, numpy.array((c)[numpy.uintp(0)]), th)
    l[()] = (l) + ((tl) + ((c)[numpy.uintp(1)]))
    return numpy.array(numpy.float64(1.8065624578158124e-21))


def cr_erf_accurate_tiny(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    z: _utils.Scalar[numpy.float64],
) -> None:
    z = numpy.array(z, copy=True)
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h[()] = numpy.float64(5.223262589242022e-8)
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j = numpy.array(numpy.int32(19))
    while True:
        if (j) <= (numpy.int32(11)):
            break

        h[()] = _utils.mul_add_float64(
            numpy.array(h),
            numpy.array(z2),
            numpy.array(
                (lut_0)[
                    (((j) // (numpy.int32(2))) + (numpy.int32(4))).astype(
                        numpy.uintp, casting="unsafe"
                    )
                ]
            ),
        )
        j = numpy.array((j) - (numpy.int32(2)))

    l[()] = numpy.float64(0.0)
    j_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j_0 = numpy.array(numpy.int32(11))
    while True:
        if (j_0) <= (numpy.int32(7)):
            break

        a_mul(th, tl, numpy.array(h), z)
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(l), numpy.array(z), numpy.array(tl))
        )
        a_mul(h, l, th, z)
        l[()] = _utils.mul_add_float64(numpy.array(tl), numpy.array(z), numpy.array(l))
        fast_two_sum(
            h,
            tl,
            numpy.array(
                (lut_0)[
                    (((j_0) // (numpy.int32(2))) + (numpy.int32(4))).astype(
                        numpy.uintp, casting="unsafe"
                    )
                ]
            ),
            numpy.array(h),
        )
        l[()] = (l) + (tl)
        j_0 = numpy.array((j_0) - (numpy.int32(2)))

    j_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j_0_1 = numpy.array(numpy.int32(7))
    while True:
        if (j_0_1) < (numpy.int32(1)):
            break

        a_mul(th, tl, numpy.array(h), z)
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(l), numpy.array(z), numpy.array(tl))
        )
        a_mul(h, l, th, z)
        l[()] = _utils.mul_add_float64(numpy.array(tl), numpy.array(z), numpy.array(l))
        fast_two_sum(
            h,
            tl,
            numpy.array(
                (lut_0)[
                    ((j_0_1) - (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")
                ]
            ),
            numpy.array(h),
        )
        l[()] = (l) + (((lut_0)[(j_0_1).astype(numpy.uintp, casting="unsafe")]) + (tl))
        j_0_1 = numpy.array((j_0_1) - (numpy.int32(2)))

    a_mul(h, tl, numpy.array(h), z)
    l[()] = _utils.mul_add_float64(numpy.array(l), numpy.array(z), numpy.array(tl))


def cr_erf_accurate(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    z: _utils.Scalar[numpy.float64],
) -> None:
    z = numpy.array(z, copy=True)
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (z) < (numpy.float64(0.125)):
        return cr_erf_accurate_tiny(h, l, z)

    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(numpy.floor((numpy.float64(8.0)) * (z)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    i = numpy.array(((numpy.float64(8.0)) * (z)).astype(numpy.uint32, casting="unsafe"))
    z = numpy.array(((z) - (numpy.float64(0.0625))) - ((numpy.float64(0.125)) * (v)))
    p: numpy.ndarray[tuple[typing.Literal[27]], numpy.dtype[numpy.float64]]
    p = (C2)[((i) - (numpy.uint32(1))).astype(numpy.uintp, casting="safe"), :]
    h[()] = (p)[numpy.uintp(26)]
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j = numpy.array(numpy.int32(17))
    while True:
        if (j) <= (numpy.int32(10)):
            break

        h[()] = _utils.mul_add_float64(
            numpy.array(h),
            numpy.array(z),
            numpy.array(
                (p)[((numpy.int32(8)) + (j)).astype(numpy.uintp, casting="unsafe")]
            ),
        )
        j = numpy.array((j) - (numpy.int32(1)))

    l[()] = numpy.float64(0.0)
    j_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j_0 = numpy.array(numpy.int32(10))
    while True:
        if (j_0) <= (numpy.int32(7)):
            break

        a_mul(th, tl, numpy.array(h), z)
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(l), numpy.array(z), numpy.array(tl))
        )
        two_sum(
            h,
            l,
            numpy.array(
                (p)[((numpy.int32(8)) + (j_0)).astype(numpy.uintp, casting="unsafe")]
            ),
            th,
        )
        l[()] = (l) + (tl)
        j_0 = numpy.array((j_0) - (numpy.int32(1)))

    j_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j_0_1 = numpy.array(numpy.int32(7))
    while True:
        if (j_0_1) < (numpy.int32(0)):
            break

        a_mul(th, tl, numpy.array(h), z)
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(l), numpy.array(z), numpy.array(tl))
        )
        two_sum(
            h,
            l,
            numpy.array(
                (p)[((numpy.int32(2)) * (j_0_1)).astype(numpy.uintp, casting="unsafe")]
            ),
            th,
        )
        l[()] = (l) + (
            (
                (p)[
                    (((numpy.int32(2)) * (j_0_1)) + (numpy.int32(1))).astype(
                        numpy.uintp, casting="unsafe"
                    )
                ]
            )
            + (tl)
        )
        j_0_1 = numpy.array((j_0_1) - (numpy.int32(1)))


def s_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    a_mul(hi, lo, a, bh)
    lo[()] = _utils.mul_add_float64(numpy.array(a), numpy.array(bl), numpy.array(lo))


def d_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    ah: _utils.Scalar[numpy.float64],
    al: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    ah = numpy.array(ah, copy=True)
    al = numpy.array(al, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    a_mul(hi, lo, ah, bh)
    lo[()] = _utils.mul_add_float64(numpy.array(ah), numpy.array(bl), numpy.array(lo))
    lo[()] = _utils.mul_add_float64(numpy.array(al), numpy.array(bh), numpy.array(lo))


def fast_sum(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    fast_two_sum(hi, lo, a, bh)
    lo[()] = (lo) + (bl)


def q_1(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    zh: _utils.Scalar[numpy.float64],
    zl: _utils.Scalar[numpy.float64],
) -> None:
    zh = numpy.array(zh, copy=True)
    zl = numpy.array(zl, copy=True)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((zh) + (zl))
    q: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.0416666666881331)),
            numpy.array(zh),
            numpy.array(numpy.float64(0.16666666679041395)),
        )
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(q), numpy.array(z), numpy.array(numpy.float64(0.5))
        )
    )
    fast_two_sum(hi, lo, numpy.array(numpy.float64(1.0)), numpy.array((q) * (z)))
    d_mul(hi, lo, zh, zl, numpy.array(hi), numpy.array(lo))
    fast_sum(hi, lo, numpy.array(numpy.float64(1.0)), numpy.array(hi), numpy.array(lo))


def exp_1(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
) -> None:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint((xh) * (numpy.float64(5909.278887481194))))
    kh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    kl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s_mul(
        kh,
        kl,
        k,
        numpy.array(numpy.float64(0.0001692253858788929)),
        numpy.array(numpy.float64(5.661735385366942e-21)),
    )
    yh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fast_two_sum(yh, yl, numpy.array((xh) - (kh)), xl)
    yl = numpy.array((yl) - (kl))
    K: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    K = numpy.array((k).astype(numpy.int64, casting="unsafe"))
    M: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    M = numpy.array(((K) >> (numpy.int64(12))) + (numpy.int64(1023)))
    i2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i2 = numpy.array(((K) >> (numpy.int64(6))) & (numpy.int64(63)))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array((K) & (numpy.int64(63)))
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((T1)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1l = numpy.array(
        ((T1)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2h = numpy.array(
        ((T2)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2l = numpy.array(
        ((T2)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    d_mul(hi, lo, t2h, t2l, t1h, t1l)
    qh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q_1(qh, ql, yh, yl)
    d_mul(hi, lo, numpy.array(hi), numpy.array(lo), qh, ql)
    _d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    _d = numpy.array(
        (((M) << (numpy.int64(52))).view(numpy.uint64)).view(numpy.float64)
    )
    hi[()] = (hi) * (_d)
    lo[()] = (lo) * (_d)


def exp_accurate(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.int32],
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
) -> None:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    k = numpy.array(
        (numpy.rint((xh) * (numpy.float64(1.4426950408889634)))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    yh = numpy.array(
        _utils.mul_add_float64(
            numpy.array((-(k)).astype(numpy.float64, casting="safe")),
            numpy.array(numpy.float64(0.6931471805599453)),
            numpy.array(xh),
        )
    )
    two_sum(
        th,
        tl,
        numpy.array(
            (-((k).astype(numpy.float64, casting="safe")))
            * (numpy.float64(2.31904681384628e-17))
        ),
        xl,
    )
    fast_two_sum(yh, yl, yh, th)
    yl = numpy.array(
        _utils.mul_add_float64(
            numpy.array((-(k)).astype(numpy.float64, casting="safe")),
            numpy.array(numpy.float64(1.94704509238075e-31)),
            numpy.array((yl) + (tl)),
        )
    )
    h[()] = numpy.float64(1.1600760589882384e-17)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(18))
    while True:
        if (i) < (numpy.int32(16)):
            break

        h[()] = _utils.mul_add_float64(
            numpy.array(h),
            numpy.array(yh),
            numpy.array(
                (E2)[((i) + (numpy.int32(8))).astype(numpy.uintp, casting="unsafe")]
            ),
        )
        i = numpy.array((i) - (numpy.int32(1)))

    a_mul(th, tl, numpy.array(h), yh)
    tl = numpy.array(
        _utils.mul_add_float64(numpy.array(h), numpy.array(yl), numpy.array(tl))
    )
    fast_two_sum(h, l, numpy.array(numpy.float64(7.64716844511659e-13)), th)
    l[()] = (l) + (tl)
    i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i_0 = numpy.array(numpy.int32(14))
    while True:
        if (i_0) < (numpy.int32(8)):
            break

        a_mul(th, tl, numpy.array(h), yh)
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(h), numpy.array(yl), numpy.array(tl))
        )
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(l), numpy.array(yh), numpy.array(tl))
        )
        fast_two_sum(
            h,
            l,
            numpy.array(
                (E2)[((i_0) + (numpy.int32(8))).astype(numpy.uintp, casting="unsafe")]
            ),
            th,
        )
        l[()] = (l) + (tl)
        i_0 = numpy.array((i_0) - (numpy.int32(1)))

    i_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i_0_1 = numpy.array(numpy.int32(7))
    while True:
        if (i_0_1) < (numpy.int32(0)):
            break

        a_mul(th, tl, numpy.array(h), yh)
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(h), numpy.array(yl), numpy.array(tl))
        )
        tl = numpy.array(
            _utils.mul_add_float64(numpy.array(l), numpy.array(yh), numpy.array(tl))
        )
        fast_two_sum(
            h,
            l,
            numpy.array(
                (E2)[((numpy.int32(2)) * (i_0_1)).astype(numpy.uintp, casting="unsafe")]
            ),
            th,
        )
        l[()] = (l) + (
            (tl)
            + (
                (E2)[
                    (((numpy.int32(2)) * (i_0_1)) + (numpy.int32(1))).astype(
                        numpy.uintp, casting="unsafe"
                    )
                ]
            )
        )
        i_0_1 = numpy.array((i_0_1) - (numpy.int32(1)))

    e[()] = k


def erfc_asympt_fast(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    if (x) >= (numpy.float64(25.85589130550742)):
        h[()] = numpy.float64(0.0)
        l[()] = numpy.float64(0.0)
        return numpy.array(numpy.float64(1.0))

    eh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    uh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ul: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a_mul(uh, ul, x, x)
    exp_1(eh, el, numpy.array(-(uh)), numpy.array(-(ul)))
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
                numpy.array(-(x)), numpy.array(yh), numpy.array(numpy.float64(1.0))
            )
        )
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(0))
    while True:
        if (yh) <= ((lut_0_1)[(i).astype(numpy.uintp, casting="unsafe")]):
            break

        i = numpy.array((i) + (numpy.int32(1)))

    p: numpy.ndarray[tuple[typing.Literal[13]], numpy.dtype[numpy.float64]]
    p = (T)[(i).astype(numpy.uintp, casting="unsafe"), :]
    a_mul(uh, ul, yh, yh)
    ul = numpy.array(
        _utils.mul_add_float64(
            numpy.array((numpy.float64(2.0)) * (yh)), numpy.array(yl), numpy.array(ul)
        )
    )
    zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zh = numpy.array((p)[numpy.uintp(12)])
    zh = numpy.array(
        _utils.mul_add_float64(
            numpy.array(zh), numpy.array(uh), numpy.array((p)[numpy.uintp(11)])
        )
    )
    zh = numpy.array(
        _utils.mul_add_float64(
            numpy.array(zh), numpy.array(uh), numpy.array((p)[numpy.uintp(10)])
        )
    )
    s_mul(h, l, zh, uh, ul)
    fast_two_sum(zh, zl, numpy.array((p)[numpy.uintp(9)]), numpy.array(h))
    zl = numpy.array((zl) + (l))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j = numpy.array(numpy.int32(15))
    while True:
        if (j) < (numpy.int32(3)):
            break

        d_mul(h, l, zh, zl, uh, ul)
        fast_two_sum(
            zh,
            zl,
            numpy.array(
                (p)[
                    (((j) + (numpy.int32(1))) // (numpy.int32(2))).astype(
                        numpy.uintp, casting="unsafe"
                    )
                ]
            ),
            numpy.array(h),
        )
        zl = numpy.array((zl) + (l))
        j = numpy.array((j) - (numpy.int32(2)))

    d_mul(h, l, zh, zl, uh, ul)
    fast_two_sum(zh, zl, numpy.array((p)[numpy.uintp(0)]), numpy.array(h))
    zl = numpy.array((zl) + ((l) + ((p)[numpy.uintp(1)])))
    d_mul(uh, ul, zh, zl, yh, yl)
    d_mul(h, l, uh, ul, eh, el)
    if (h) >= (numpy.float64(3.5543726719065856e-288)):
        return numpy.array((numpy.float64(6.2601028758013134e-21)) * (h))
    else:
        return numpy.array(numpy.float64(2.2250738585072014e-308))


def cr_erfc_fast(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    if (x) < (numpy.float64(0.0)):
        err: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        err = numpy.array(cr_erf_fast(h, l, numpy.array(-(x))))
        err = numpy.array((err) * (h))
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fast_two_sum(h, t, numpy.array(numpy.float64(1.0)), numpy.array(h))
        l[()] = (t) + (l)
        return numpy.array((err) + (numpy.float64(2.465190328815662e-31)))
    else:
        if (x) <= (numpy.float64(2.8845070422535213)):
            err_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            err_0 = numpy.array(cr_erf_fast(h, l, x))
            err_0 = numpy.array((err_0) * (h))
            t_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            fast_two_sum(h, t_0, numpy.array(numpy.float64(1.0)), numpy.array(-(h)))
            l[()] = (t_0) - (l)
            if (x) >= (numpy.float64(0.4769362762044699)):
                return numpy.array(err_0)

            return numpy.array((err_0) + (numpy.float64(6.162975822039155e-32)))

    return numpy.array(erfc_asympt_fast(h, l, x))


def erfc_asympt_accurate(
    x: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(0))
    while True:
        if (i) >= (numpy.int32(22)):
            break

        if (x) == (
            ((lut_0_1_2)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ):
            return numpy.array(
                (
                    ((lut_0_1_2)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
                + (
                    ((lut_0_1_2)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
            )

        i = numpy.array((i) + (numpy.int32(1)))

    if (x) == (numpy.float64(26.560485590559058)):
        return numpy.array(numpy.float64(8.907573520005566e-309))

    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    eh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    uh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ul: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a_mul(uh, ul, x, x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    exp_accurate(eh, el, e, numpy.array(-(uh)), numpy.array(-(ul)))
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
                numpy.array(-(x)), numpy.array(yh), numpy.array(numpy.float64(1.0))
            )
        )
    )
    i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i_0 = numpy.array(numpy.int32(0))
    while True:
        if (yh) <= ((lut_0_1_2_3)[(i_0).astype(numpy.uintp, casting="unsafe")]):
            break

        i_0 = numpy.array((i_0) + (numpy.int32(1)))

    p: numpy.ndarray[tuple[typing.Literal[30]], numpy.dtype[numpy.float64]]
    p = (Tacc)[(i_0).astype(numpy.uintp, casting="unsafe"), :]
    a_mul(uh, ul, yh, yh)
    ul = numpy.array(
        _utils.mul_add_float64(
            numpy.array((numpy.float64(2.0)) * (yh)), numpy.array(yl), numpy.array(ul)
        )
    )
    zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zh = numpy.array(
        (p)[((numpy.int32(20)) + (i_0)).astype(numpy.uintp, casting="unsafe")]
    )
    zl = numpy.array(numpy.float64(0.0))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j = numpy.array((numpy.int32(27)) + ((numpy.int32(2)) * (i_0)))
    while True:
        if (j) < (numpy.int32(13)):
            break

        a_mul(h, l, zh, uh)
        l = numpy.array(
            _utils.mul_add_float64(numpy.array(zh), numpy.array(ul), numpy.array(l))
        )
        l = numpy.array(
            _utils.mul_add_float64(numpy.array(zl), numpy.array(uh), numpy.array(l))
        )
        two_sum(
            zh,
            zl,
            numpy.array(
                (p)[
                    (
                        (((j) - (numpy.int32(1))) // (numpy.int32(2)))
                        + (numpy.int32(6))
                    ).astype(numpy.uintp, casting="unsafe")
                ]
            ),
            h,
        )
        zl = numpy.array((zl) + (l))
        j = numpy.array((j) - (numpy.int32(2)))

    j_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j_0 = numpy.array(numpy.int32(11))
    while True:
        if (j_0) < (numpy.int32(1)):
            break

        a_mul(h, l, zh, uh)
        l = numpy.array(
            _utils.mul_add_float64(numpy.array(zh), numpy.array(ul), numpy.array(l))
        )
        l = numpy.array(
            _utils.mul_add_float64(numpy.array(zl), numpy.array(uh), numpy.array(l))
        )
        two_sum(
            zh,
            zl,
            numpy.array(
                (p)[((j_0) - (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")]
            ),
            h,
        )
        zl = numpy.array(
            (zl) + ((l) + ((p)[(j_0).astype(numpy.uintp, casting="unsafe")]))
        )
        j_0 = numpy.array((j_0) - (numpy.int32(2)))

    a_mul(uh, ul, zh, yh)
    ul = numpy.array(
        _utils.mul_add_float64(numpy.array(zh), numpy.array(yl), numpy.array(ul))
    )
    ul = numpy.array(
        _utils.mul_add_float64(numpy.array(zl), numpy.array(yh), numpy.array(ul))
    )
    fast_two_sum(uh, ul, uh, ul)
    a_mul(h, l, uh, eh)
    l = numpy.array(
        _utils.mul_add_float64(numpy.array(uh), numpy.array(el), numpy.array(l))
    )
    l = numpy.array(
        _utils.mul_add_float64(numpy.array(ul), numpy.array(eh), numpy.array(l))
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res = numpy.array(numpy.ldexp((h) + (l), e))
    if (res) < (numpy.float64(2.2250738585072014e-308)):
        corr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        corr = numpy.array((h) - (numpy.ldexp(res, -(e))))
        corr = numpy.array((corr) + (l))
        res = numpy.array((res) + (numpy.ldexp(corr, e)))

    return numpy.array(res)


def cr_erfc_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (x) < (numpy.float64(0.0)):
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        i = numpy.array(numpy.int32(0))
        while True:
            if (i) >= (numpy.int32(17)):
                break

            if (x) == (
                ((lut_0_1_2_3_4)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            ):
                return numpy.array(
                    (
                        ((lut_0_1_2_3_4)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                            numpy.uintp(1)
                        ]
                    )
                    + (
                        ((lut_0_1_2_3_4)[(i).astype(numpy.uintp, casting="unsafe"), :])[
                            numpy.uintp(2)
                        ]
                    )
                )

            i = numpy.array((i) + (numpy.int32(1)))

        cr_erf_accurate(h, l, numpy.array(-(x)))
        fast_two_sum(h, t, numpy.array(numpy.float64(1.0)), h)
        l = numpy.array((t) + (l))
        return numpy.array((h) + (l))
    else:
        if (x) <= (numpy.float64(1.7094723742995113)):
            i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            i_0 = numpy.array(numpy.int32(0))
            while True:
                if (i_0) >= (numpy.int32(29)):
                    break

                if (x) == (
                    ((lut_0_1_2_3_4_5)[(i_0).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(0)
                    ]
                ):
                    return numpy.array(
                        (
                            (
                                (lut_0_1_2_3_4_5)[
                                    (i_0).astype(numpy.uintp, casting="unsafe"), :
                                ]
                            )[numpy.uintp(1)]
                        )
                        + (
                            (
                                (lut_0_1_2_3_4_5)[
                                    (i_0).astype(numpy.uintp, casting="unsafe"), :
                                ]
                            )[numpy.uintp(2)]
                        )
                    )

                i_0 = numpy.array((i_0) + (numpy.int32(1)))

            cr_erf_accurate(h, l, x)
            fast_two_sum(h, t, numpy.array(numpy.float64(1.0)), numpy.array(-(h)))
            l = numpy.array((t) - (l))
            return numpy.array((h) + (l))

    return numpy.array(erfc_asympt_accurate(x))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def erfc(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded complementary error function for the binary64 format"""
    return erfc_vectorised(x)  # type: ignore[return-value]


def erfc_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    at: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    at = numpy.array(((t).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    if ((t).view(numpy.uint64)) >= (numpy.uint64(9223372036854775808)):
        if ((t).view(numpy.uint64)) >= (numpy.uint64(13841659864804550987)):
            if ((t).view(numpy.uint64)) >= (numpy.uint64(18442240474082181120)):
                if ((t).view(numpy.uint64)) == (numpy.uint64(18442240474082181120)):
                    return numpy.array(numpy.float64(2.0))

                return numpy.array((x) + (x))

            return numpy.array(numpy.float64(2.0))

        if (numpy.float64(-9.83909537680414e-17)) <= (x):
            return numpy.array(
                _utils.mul_add_float64(
                    numpy.array(-(x)),
                    numpy.array(numpy.float64(5.551115123125783e-17)),
                    numpy.array(numpy.float64(1.0)),
                )
            )

    else:
        if (at) >= (numpy.uint64(4628356660214402045)):
            if (at) >= (numpy.uint64(9218868437227405312)):
                if (at) == (numpy.uint64(9218868437227405312)):
                    return numpy.array(numpy.float64(0.0))

                return numpy.array((x) + (x))

            return numpy.array(numpy.float64(0.0))

        if (x) <= (numpy.float64(4.91954768840207e-17)):
            return numpy.array(
                _utils.mul_add_float64(
                    numpy.array(-(x)),
                    numpy.array(numpy.float64(5.551115123125783e-17)),
                    numpy.array(numpy.float64(1.0)),
                )
            )

    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    err: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    err = numpy.array(cr_erfc_fast(h, l, x))
    left: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    left = numpy.array((h) + ((l) - (err)))
    right: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    right = numpy.array((h) + ((l) + (err)))
    if (left) == (right):
        return numpy.array(left)

    return numpy.array(cr_erfc_accurate(x))


erfc_vectorised = numpy.vectorize(
    erfc_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
