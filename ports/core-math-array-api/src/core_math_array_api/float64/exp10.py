# Correctly rounded 10^x exponential function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/exp10/exp10.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[317]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.0007364605311275651, dtype=xp.float64, device=device),
            xp.full((), 0.0014505068037747198, dtype=xp.float64, device=device),
            xp.full((), 0.0015977584647815055, dtype=xp.float64, device=device),
            xp.full((), 0.007513367657211573, dtype=xp.float64, device=device),
            xp.full((), 0.012232686966359051, dtype=xp.float64, device=device),
            xp.full((), 0.02332985862011024, dtype=xp.float64, device=device),
            xp.full((), 0.03582303488601718, dtype=xp.float64, device=device),
            xp.full((), 0.05012845490368938, dtype=xp.float64, device=device),
            xp.full((), 0.05953461944860893, dtype=xp.float64, device=device),
            xp.full((), 0.2684332529078538, dtype=xp.float64, device=device),
            xp.full((), 0.4414850852827455, dtype=xp.float64, device=device),
            xp.full((), 0.46076371772845026, dtype=xp.float64, device=device),
            xp.full((), 0.5623012489460103, dtype=xp.float64, device=device),
            xp.full((), 0.6604966849318432, dtype=xp.float64, device=device),
            xp.full((), 1.1159604077800511, dtype=xp.float64, device=device),
            xp.full((), 1.4607637177284503, dtype=xp.float64, device=device),
            xp.full((), 1.6397630472104643, dtype=xp.float64, device=device),
            xp.full((), 1.797618453838866, dtype=xp.float64, device=device),
            xp.full((), 3.863966482921384, dtype=xp.float64, device=device),
            xp.full((), 4.708287458043986, dtype=xp.float64, device=device),
            xp.full((), 24.56401351820388, dtype=xp.float64, device=device),
            xp.full((), 74.58761661405285, dtype=xp.float64, device=device),
            xp.full((), 230.94426408279878, dtype=xp.float64, device=device),
            xp.full((), -3.8846252234572564e-5, dtype=xp.float64, device=device),
            xp.full((), -3.913983282567077e-5, dtype=xp.float64, device=device),
            xp.full((), -4.256052144087184e-5, dtype=xp.float64, device=device),
            xp.full((), -4.691376711863881e-5, dtype=xp.float64, device=device),
            xp.full((), -6.656924445567075e-5, dtype=xp.float64, device=device),
            xp.full((), -0.00011539663640418542, dtype=xp.float64, device=device),
            xp.full((), -0.00018048137861368554, dtype=xp.float64, device=device),
            xp.full((), -0.0003393854240296026, dtype=xp.float64, device=device),
            xp.full((), -0.0003983436214502109, dtype=xp.float64, device=device),
            xp.full((), -0.00045885361041403806, dtype=xp.float64, device=device),
            xp.full((), -0.0006341499939259991, dtype=xp.float64, device=device),
            xp.full((), -0.0009124905646964254, dtype=xp.float64, device=device),
            xp.full((), -0.001875655562522814, dtype=xp.float64, device=device),
            xp.full((), -0.007674779510465974, dtype=xp.float64, device=device),
            xp.full((), -0.013314973137858817, dtype=xp.float64, device=device),
            xp.full((), -0.019261606163466862, dtype=xp.float64, device=device),
            xp.full((), -0.02118803680797971, dtype=xp.float64, device=device),
            xp.full((), -0.10395724288069548, dtype=xp.float64, device=device),
            xp.full((), -0.22039948306237964, dtype=xp.float64, device=device),
            xp.full((), -0.3349578431886918, dtype=xp.float64, device=device),
            xp.full((), -0.4376987510539897, dtype=xp.float64, device=device),
            xp.full((), -0.5392362822715497, dtype=xp.float64, device=device),
            xp.full((), -0.9091908472231233, dtype=xp.float64, device=device),
            xp.full((), -6.661465901292746, dtype=xp.float64, device=device),
            xp.full((), -20.80192488353596, dtype=xp.float64, device=device),
            xp.full((), -118.588931447397, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), -1.523477860336858e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
            xp.full((), 5.1092250289734445e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
            xp.full((), 7.60083887402709e-18, dtype=xp.float64, device=device),
            xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
            xp.full((), 8.551889705537964e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.7593257387720916e-18, dtype=xp.float64, device=device),
            xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
            xp.full((), -7.899853966841582e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
            xp.full((), -6.656660436056593e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
            xp.full((), -3.046782079812471e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 5.2660368715706944e-17, dtype=xp.float64, device=device),
            xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
            xp.full((), 1.0410278456845571e-16, dtype=xp.float64, device=device),
            xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
            xp.full((), 5.165856758795456e-17, dtype=xp.float64, device=device),
            xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
            xp.full((), 8.912812676025407e-17, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 3.250710218863828e-17, dtype=xp.float64, device=device),
            xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
            xp.full((), 3.829204836924094e-17, dtype=xp.float64, device=device),
            xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
            xp.full((), 5.554203254218078e-17, dtype=xp.float64, device=device),
            xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
            xp.full((), 3.982015231465646e-17, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 6.644981499252301e-17, dtype=xp.float64, device=device),
            xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
            xp.full((), -7.712630692681488e-17, dtype=xp.float64, device=device),
            xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
            xp.full((), -1.8987816313025296e-17, dtype=xp.float64, device=device),
            xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
            xp.full((), 4.658027591836937e-17, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), -6.7113898212968784e-18, dtype=xp.float64, device=device),
            xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
            xp.full((), 2.667932131342186e-18, dtype=xp.float64, device=device),
            xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
            xp.full((), 1.713594918243561e-17, dtype=xp.float64, device=device),
            xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
            xp.full((), 2.5382502794888315e-17, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), -7.181536135519455e-17, dtype=xp.float64, device=device),
            xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
            xp.full((), -2.858731210038861e-17, dtype=xp.float64, device=device),
            xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
            xp.full((), 8.927282594831731e-17, dtype=xp.float64, device=device),
            xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
            xp.full((), 7.700948379802988e-17, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 9.593797919118849e-17, dtype=xp.float64, device=device),
            xp.full((), 1.3690024229745905, dtype=xp.float64, device=device),
            xp.full((), -6.770511658794785e-17, dtype=xp.float64, device=device),
            xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
            xp.full((), -9.614213209051323e-17, dtype=xp.float64, device=device),
            xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
            xp.full((), -9.667293313452913e-17, dtype=xp.float64, device=device),
            xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full((), -1.2031642489053654e-17, dtype=xp.float64, device=device),
            xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
            xp.full((), -3.023758134993988e-17, dtype=xp.float64, device=device),
            xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
            xp.full((), -5.600377186075217e-17, dtype=xp.float64, device=device),
            xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
            xp.full((), -3.4839945568927964e-17, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.4192920154284036e-17, dtype=xp.float64, device=device),
            xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
            xp.full((), -1.016455327754295e-16, dtype=xp.float64, device=device),
            xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
            xp.full((), -1.1024941712342561e-16, dtype=xp.float64, device=device),
            xp.full((), 1.5255981507445384, dtype=xp.float64, device=device),
            xp.full((), 7.94983480969762e-17, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full((), 3.7812070533575275e-17, dtype=xp.float64, device=device),
            xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
            xp.full((), -1.0136916471278304e-17, dtype=xp.float64, device=device),
            xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
            xp.full((), -1.0094406542311962e-16, dtype=xp.float64, device=device),
            xp.full((), 1.593142151342267, dtype=xp.float64, device=device),
            xp.full((), 2.4707192569797888e-17, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), -6.712955084707083e-17, dtype=xp.float64, device=device),
            xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
            xp.full((), -1.0125679913674774e-16, dtype=xp.float64, device=device),
            xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
            xp.full((), 5.890992696713101e-17, dtype=xp.float64, device=device),
            xp.full((), 1.6636765803267364, dtype=xp.float64, device=device),
            xp.full((), 8.199010020581498e-17, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), -8.0237193703977e-18, dtype=xp.float64, device=device),
            xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
            xp.full((), -1.8513804182631107e-17, dtype=xp.float64, device=device),
            xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
            xp.full((), 3.164389299292957e-17, dtype=xp.float64, device=device),
            xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
            xp.full((), 2.960140695448874e-17, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 6.429731796556571e-17, dtype=xp.float64, device=device),
            xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
            xp.full((), 1.822745842791209e-17, dtype=xp.float64, device=device),
            xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
            xp.full((), -9.969531538920349e-17, dtype=xp.float64, device=device),
            xp.full((), 1.8142521755003989, dtype=xp.float64, device=device),
            xp.full((), 3.2831072242456266e-17, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 9.761887490727594e-17, dtype=xp.float64, device=device),
            xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
            xp.full((), -6.122763413004143e-17, dtype=xp.float64, device=device),
            xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
            xp.full((), 3.40340353521653e-17, dtype=xp.float64, device=device),
            xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
            xp.full((), -1.0619946056195964e-16, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
            xp.full((), 1.0332385960676326e-16, dtype=xp.float64, device=device),
            xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
            xp.full((), 8.960767791036667e-17, dtype=xp.float64, device=device),
            xp.full((), 1.9571441241754002, dtype=xp.float64, device=device),
            xp.full((), 4.0388753109278167e-17, dtype=xp.float64, device=device),
            xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 9.336185335478462e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0001692397053021, dtype=xp.float64, device=device),
            xp.full((), -5.141333931318957e-18, dtype=xp.float64, device=device),
            xp.full((), 1.0003385080526823, dtype=xp.float64, device=device),
            xp.full((), 6.962424022020573e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0005078050469876, dtype=xp.float64, device=device),
            xp.full((), -5.115123297685667e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0006771306930664, dtype=xp.float64, device=device),
            xp.full((), 8.422990024586488e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0008464849957674, dtype=xp.float64, device=device),
            xp.full((), -2.8245220747761684e-17, dtype=xp.float64, device=device),
            xp.full((), 1.001015867959941, dtype=xp.float64, device=device),
            xp.full((), -7.180424565592133e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0011852795904375, dtype=xp.float64, device=device),
            xp.full((), -1.8973728416792996e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0013547198921082, dtype=xp.float64, device=device),
            xp.full((), 9.06044106726912e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0015241888698057, dtype=xp.float64, device=device),
            xp.full((), -7.17327634990032e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0016936865283832, dtype=xp.float64, device=device),
            xp.full((), -1.3307196246722662e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0018632128726943, dtype=xp.float64, device=device),
            xp.full((), 2.572692594322112e-17, dtype=xp.float64, device=device),
            xp.full((), 1.002032767907594, dtype=xp.float64, device=device),
            xp.full((), -3.929937785484517e-17, dtype=xp.float64, device=device),
            xp.full((), 1.002202351637938, dtype=xp.float64, device=device),
            xp.full((), 8.461377247994717e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0023719640685822, dtype=xp.float64, device=device),
            xp.full((), -4.19488324163994e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0025416052043845, dtype=xp.float64, device=device),
            xp.full((), -3.6366159286922646e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0027112750502025, dtype=xp.float64, device=device),
            xp.full((), -2.610944063243938e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0028809736108952, dtype=xp.float64, device=device),
            xp.full((), 1.7530784779823324e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0030507008913223, dtype=xp.float64, device=device),
            xp.full((), 5.753923525628267e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0032204568963443, dtype=xp.float64, device=device),
            xp.full((), -8.684922005117958e-18, dtype=xp.float64, device=device),
            xp.full((), 1.0033902416308227, dtype=xp.float64, device=device),
            xp.full((), 9.490035430981776e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0035600550996193, dtype=xp.float64, device=device),
            xp.full((), -8.710380605818421e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0037298973075977, dtype=xp.float64, device=device),
            xp.full((), 3.4958916958571545e-17, dtype=xp.float64, device=device),
            xp.full((), 1.003899768259621, dtype=xp.float64, device=device),
            xp.full((), 9.753787549840241e-17, dtype=xp.float64, device=device),
            xp.full((), 1.004069667960554, dtype=xp.float64, device=device),
            xp.full((), -1.0576221196292857e-16, dtype=xp.float64, device=device),
            xp.full((), 1.0042395964152628, dtype=xp.float64, device=device),
            xp.full((), 4.209188738127126e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0044095536286128, dtype=xp.float64, device=device),
            xp.full((), -1.6700166857554785e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0045795396054717, dtype=xp.float64, device=device),
            xp.full((), -1.6231463554124514e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0047495543507072, dtype=xp.float64, device=device),
            xp.full((), 2.3028539278028114e-17, dtype=xp.float64, device=device),
            xp.full((), 1.004919597869188, dtype=xp.float64, device=device),
            xp.full((), 1.6418046976773032e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0050896701657839, dtype=xp.float64, device=device),
            xp.full((), 3.726698431828413e-17, dtype=xp.float64, device=device),
            xp.full((), 1.005259771245365, dtype=xp.float64, device=device),
            xp.full((), 9.499186535455033e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0054299011128027, dtype=xp.float64, device=device),
            xp.full((), -8.680931314444582e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0056000597729693, dtype=xp.float64, device=device),
            xp.full((), 4.0005474910301175e-17, dtype=xp.float64, device=device),
            xp.full((), 1.005770247230737, dtype=xp.float64, device=device),
            xp.full((), 7.190499111509974e-17, dtype=xp.float64, device=device),
            xp.full((), 1.00594046349098, dtype=xp.float64, device=device),
            xp.full((), -1.3908068671065786e-17, dtype=xp.float64, device=device),
            xp.full((), 1.006110708558573, dtype=xp.float64, device=device),
            xp.full((), -8.14020864257305e-17, dtype=xp.float64, device=device),
            xp.full((), 1.006280982438391, dtype=xp.float64, device=device),
            xp.full((), -5.762151043749534e-17, dtype=xp.float64, device=device),
            xp.full((), 1.00645128513531, dtype=xp.float64, device=device),
            xp.full((), 6.745278477310458e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0066216166542072, dtype=xp.float64, device=device),
            xp.full((), 1.8998557240346293e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0067919769999607, dtype=xp.float64, device=device),
            xp.full((), -9.637430032316406e-17, dtype=xp.float64, device=device),
            xp.full((), 1.006962366177449, dtype=xp.float64, device=device),
            xp.full((), -1.2528654462453979e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0071327841915512, dtype=xp.float64, device=device),
            xp.full((), 3.020578887843694e-17, dtype=xp.float64, device=device),
            xp.full((), 1.007303231047148, dtype=xp.float64, device=device),
            xp.full((), -4.8693942586085655e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0074737067491204, dtype=xp.float64, device=device),
            xp.full((), 5.224029937687454e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0076442113023503, dtype=xp.float64, device=device),
            xp.full((), -9.361543551478456e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0078147447117207, dtype=xp.float64, device=device),
            xp.full((), -8.65251323306195e-17, dtype=xp.float64, device=device),
            xp.full((), 1.007985306982115, dtype=xp.float64, device=device),
            xp.full((), -3.252058756084308e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0081558981184175, dtype=xp.float64, device=device),
            xp.full((), -9.917232268060916e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0083265181255139, dtype=xp.float64, device=device),
            xp.full((), -7.136047404162522e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0084971670082898, dtype=xp.float64, device=device),
            xp.full((), -1.7268683712243217e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0086678447716324, dtype=xp.float64, device=device),
            xp.full((), -6.619954693673941e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0088385514204294, dtype=xp.float64, device=device),
            xp.full((), 3.56545690151302e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0090092869595693, dtype=xp.float64, device=device),
            xp.full((), 3.717310013708818e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0091800513939415, dtype=xp.float64, device=device),
            xp.full((), 7.062572406825526e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0093508447284363, dtype=xp.float64, device=device),
            xp.full((), -1.432141230342882e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0095216669679448, dtype=xp.float64, device=device),
            xp.full((), 1.566818801313411e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0096925181173586, dtype=xp.float64, device=device),
            xp.full((), -1.1043695780393687e-16, dtype=xp.float64, device=device),
            xp.full((), 1.0098633981815708, dtype=xp.float64, device=device),
            xp.full((), -5.767317427160398e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0100343071654745, dtype=xp.float64, device=device),
            xp.full((), 4.8354849784403835e-18, dtype=xp.float64, device=device),
            xp.full((), 1.0102052450739643, dtype=xp.float64, device=device),
            xp.full((), 7.015121289715441e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0103762119119353, dtype=xp.float64, device=device),
            xp.full((), 7.161802873619573e-17, dtype=xp.float64, device=device),
            xp.full((), 1.0105472076842836, dtype=xp.float64, device=device),
            xp.full((), 1.0504659134084051e-16, dtype=xp.float64, device=device),
            xp.full((), 1.010718232395906, dtype=xp.float64, device=device),
            xp.full((), 2.302585092994046, dtype=xp.float64, device=device),
            xp.full((), -2.1707562233820662e-16, dtype=xp.float64, device=device),
            xp.full((), 2.650949055239199, dtype=xp.float64, device=device),
            xp.full((), -2.0935887830501475e-16, dtype=xp.float64, device=device),
            xp.full((), 2.034678592293476, dtype=xp.float64, device=device),
            xp.full((), 1.673822301795714e-16, dtype=xp.float64, device=device),
            xp.full((), 1.171255148912267, dtype=xp.float64, device=device),
            xp.full((), 6.627676914237881e-17, dtype=xp.float64, device=device),
            xp.full((), 0.5393829293564817, dtype=xp.float64, device=device),
            xp.full((), 4.348239792565992e-17, dtype=xp.float64, device=device),
            xp.full((), 0.20699584875639732, dtype=xp.float64, device=device),
            xp.full((), -7.098878836043966e-18, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
clut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[2]], utils.Device, utils.uint64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 9129780463232083910, dtype=xp.uint64, device=device),
            xp.full((), 14899943905, dtype=xp.uint64, device=device),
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
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_sl = [sl]
    tmp = fasttwosum(xp, device, xh, yh, e_sl)
    sl = e_sl[0]
    sh = tmp
    e[0] = ((xl) + (yl)) + (sl)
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
    out = ahhh
    return out
    return out


def opolydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[Shape, Device, utils.usize],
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
    ch = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64)) * (xp.full((), 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full((), 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full((), 1, dtype=xp.uint64, device=device)),
    )
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        (), dtype=xp.bool, device=device
    )
    r_break = xp.full((), False, dtype=xp.bool, device=device)
    while True:
        tmp: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp = (i := i - 1)
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (tmp) < (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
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

        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_cl = [cl]
        tmp_0 = muldd(xp, device, xh, xl, ch, cl, l_cl)
        cl = l_cl[0]
        ch = tmp_0
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        th = (ch) + (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c)
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                ),
            )
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl = (
            (
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c)
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full((), 2, dtype=xp.uint64, device=device))
                    ),
                )
            )
            - (th)
        ) + (ch)
        ch = th
        cl = (cl) + (
            (tl)
            + (
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                )
            )
        )
        if xp.all(r_break):
            break

    l[0] = cl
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
    out = ix
    return out
    return out


def as_exp10_database[Shape: tuple[int, ...], Device: utils.Device](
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
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 48, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    m = xp.full((), 24, dtype=xp.int32, device=device)
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond):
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
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda a, b: utils._cast_bool(xp, (a) > (b)),
                cond_0,
                ...,
                a=a,
                b=b,
            )
            if xp.any(cond_0):
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                )
                if xp.all(break_0):
                    break

                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda break_0: ~(break_0), cond, ..., break_0=break_0
            )
            t: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                (), dtype=xp.uint64, device=device
            )
            t = utils._apply_where_with_out(
                xp,
                cond,
                lambda m: utils._view_float64_as_uint64(
                    xp,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(m, xp.uint64),
                    ),
                ),
                t,
                ...,
                m=m,
            )
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t, ix: utils._cast_bool(
                    xp, (t) < (utils._view_float64_as_uint64(xp, ix))
                ),
                cond_0_1,
                ...,
                t=t,
                ix=ix,
            )
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp, cond, lambda cond_0_1: cond_0_1, cond_0_1_2, ..., cond_0_1=cond_0_1
            )
            if xp.any(cond_0_1_2):
                a = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda m: (m) + (xp.full((), 1, dtype=xp.int32, device=device)),
                    a,
                    ...,
                    m=m,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda break_0: ~(break_0), cond, ..., break_0=break_0
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_1: ~(cond_0_1),
                cond_0_1_2_3,
                ...,
                cond_0_1=cond_0_1,
            )
            if xp.any(cond_0_1_2_3):
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda t, ix: utils._cast_bool(
                        xp, (t) == (utils._view_float64_as_uint64(xp, ix))
                    ),
                    cond_0_0,
                    ...,
                    t=t,
                    ix=ix,
                )
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_2_3_4,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4):
                    d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    d = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda m: utils._view_uint64_as_float64(
                            xp,
                            (
                                (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                371470981966157,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        >> (xp.astype(m, xp.uint64))
                                    )
                                    & (xp.full((), 1, dtype=xp.uint64, device=device))
                                )
                                << (xp.full((), 63, dtype=xp.uint64, device=device))
                            )
                            | (
                                xp.full(
                                    (),
                                    4363988038922010624,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        d,
                        ...,
                        m=m,
                    )
                    jf: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    jf = utils._apply_where_with_out(
                        xp, cond_0_1_2_3_4, lambda f: f, jf, ..., f=f
                    )
                    p: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    p = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda m: (
                            (
                                (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut_0),
                                        xp.astype(
                                            (m)
                                            >> (
                                                xp.full(
                                                    (), 5, dtype=xp.int32, device=device
                                                )
                                            ),
                                            xp.uint64,
                                        ),
                                    )
                                )
                                >> (
                                    xp.astype(
                                        (xp.full((), 2, dtype=xp.int32, device=device))
                                        * (
                                            (m)
                                            & (
                                                xp.full(
                                                    (),
                                                    31,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                )
                            )
                            & (xp.full((), 3, dtype=xp.uint64, device=device))
                        ),
                        p,
                        ...,
                        m=m,
                    )
                    k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    k = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), -1, dtype=xp.int64, device=device),
                        k,
                        ...,
                    )
                    break_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                        (), dtype=xp.bool, device=device
                    )
                    break_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        break_0_1,
                        ...,
                    )
                    while True:
                        cond_0_1_2_3_4_5: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda k: utils._cast_bool(
                                xp,
                                (k) > (xp.full((), 1, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2_3_4_5,
                            ...,
                            k=k,
                        )
                        if xp.any(cond_0_1_2_3_4_5):
                            break_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                break_0_1,
                                ...,
                            )
                            if xp.all(break_0_1):
                                break

                            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5,
                                ...,
                            )

                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda break_0_1: ~(break_0_1),
                            cond_0_1_2_3_4,
                            ...,
                            break_0_1=break_0_1,
                        )
                        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda jf, k: utils._view_uint64_as_float64(
                                xp,
                                (utils._view_float64_as_uint64(xp, jf))
                                + (xp.astype(k, xp.uint64)),
                            ),
                            r,
                            ...,
                            jf=jf,
                            k=k,
                        )
                        cond_0_1_2_3_4_5_6: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda r, p: utils._cast_bool(
                                xp,
                                (
                                    (utils._view_float64_as_uint64(xp, r))
                                    & (xp.full((), 3, dtype=xp.uint64, device=device))
                                )
                                == (p),
                            ),
                            cond_0_1_2_3_4_5_6,
                            ...,
                            r=r,
                            p=p,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda r, d: (r) + (d),
                                out,
                                ...,
                                r=r,
                                d=d,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6,
                                ...,
                            )
                            break_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                break_0_1,
                                ...,
                            )

                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda break_0_1: ~(break_0_1),
                            cond_0_1_2_3_4,
                            ...,
                            break_0_1=break_0_1,
                        )
                        k = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4,
                            lambda k: (
                                (k) + (xp.full((), 1, dtype=xp.int64, device=device))
                            ),
                            k,
                            ...,
                            k=k,
                        )
                        if xp.all(break_0_1):
                            break

                    break_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda break_0, r_return: (break_0) & (~(r_return)),
                        break_0,
                        ...,
                        break_0=break_0,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4,
                        ...,
                        r_return=r_return,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda break_0: ~(break_0),
                    cond_0_1_2_3,
                    ...,
                    break_0=break_0,
                )
                cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_0):
                    b = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0,
                        lambda m: (m) - (xp.full((), 1, dtype=xp.int32, device=device)),
                        b,
                        ...,
                        m=m,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda break_0: ~(break_0),
                    cond_0_1_2_3,
                    ...,
                    break_0=break_0,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda break_0: ~(break_0), cond, ..., break_0=break_0
            )
            m = utils._apply_where_with_out(
                xp,
                cond,
                lambda a, b: (
                    ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
                ),
                m,
                ...,
                a=a,
                b=b,
            )
            if xp.all(break_0):
                break

        cond = utils._apply_where_with_out(
            xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(xp, cond, lambda f: f, out, ..., f=f)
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

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out


def as_exp10_accurate[Shape: tuple[int, ...], Device: utils.Device](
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
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = xp.round(
        (xp.full((), 13606.617476658635, dtype=xp.float64, device=device)) * (x)
    )
    jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    jt = xp.astype(t, xp.int64)
    i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i1 = (jt) & (xp.full((), 63, dtype=xp.int64, device=device))
    i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    i0 = ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device))) & (
        xp.full((), 63, dtype=xp.int64, device=device)
    )
    ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    ie = (jt) >> (xp.full((), 12, dtype=xp.int64, device=device))
    t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t0h = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.full((), 49, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i0, xp.uint64))
                * (xp.full((), 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full((), 1, dtype=xp.uint64, device=device)),
    )
    t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t0l = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.full((), 49, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i0, xp.uint64))
            * (xp.full((), 2, dtype=xp.uint64, device=device))
        ),
    )
    t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1h = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.full((), 177, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full((), 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full((), 1, dtype=xp.uint64, device=device)),
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t1l = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.full((), 177, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i1, xp.uint64))
            * (xp.full((), 2, dtype=xp.uint64, device=device))
        ),
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_tl = [tl]
    tmp = muldd(xp, device, t0h, t0l, t1h, t1l, l_tl)
    tl = l_tl[0]
    th = tmp
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx = (x) - (
        (xp.full((), 7.349365125719487e-5, dtype=xp.float64, device=device)) * (t)
    )
    dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxl = (xp.full((), -2.795678930181113e-14, dtype=xp.float64, device=device)) * (t)
    dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxll = (
        (xp.full((), -6.5950754538526695e-31, dtype=xp.float64, device=device)) * (t)
    ) + (
        utils.mul_add_float64(
            xp,
            xp.full((), -2.795678930181113e-14, dtype=xp.float64, device=device),
            t,
            -(dxl),
        )
    )
    dxh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxh = (dx) + (dxl)
    dxl = (((dx) - (dxh)) + (dxl)) + (dxll)
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl = [fl]
    tmp_0 = opolydd(
        xp,
        device,
        dxh,
        dxl,
        xp.full((), 6, dtype=xp.int32, device=device),
        xp.full((), 305, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = tmp_0
    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl_0 = [fl]
    tmp_0_1 = muldd(xp, device, dxh, dxl, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = tmp_0_1
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp,
        (utils._view_float64_as_uint64(xp, ix))
        < (xp.full((), 13867491935800207938, dtype=xp.uint64, device=device)),
    )
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = cond
    if xp.any(cond_0):
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jt: utils._cast_bool(
                xp,
                ((jt) & (xp.full((), 4095, dtype=xp.int64, device=device)))
                == (xp.full((), 0, dtype=xp.int64, device=device)),
            ),
            cond_0_0,
            ...,
            jt=jt,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda cond_0_0: cond_0_0, cond_0_1, ..., cond_0_0=cond_0_0
        )
        if xp.any(cond_0_1):
            tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl = [fl]
            tmp_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda fh, fl, e_fl: fasttwosum(xp, device, fh, fl, e_fl),
                tmp_0_1_2,
                ...,
                fh=fh,
                fl=fl,
                e_fl=e_fl,
            )
            fl = utils._apply_where_with_out(
                xp, cond_0_1, lambda e_fl: e_fl[0], fl, ..., e_fl=e_fl
            )
            fh = utils._apply_where_with_out(
                xp, cond_0_1, lambda tmp_0_1_2: tmp_0_1_2, fh, ..., tmp_0_1_2=tmp_0_1_2
            )
            tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_fh: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fh = [fh]
            tmp_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda th, fh, e_fh: fasttwosum(xp, device, th, fh, e_fh),
                tmp_0_1_2_3,
                ...,
                th=th,
                fh=fh,
                e_fh=e_fh,
            )
            fh = utils._apply_where_with_out(
                xp, cond_0_1, lambda e_fh: e_fh[0], fh, ..., e_fh=e_fh
            )
            th = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tmp_0_1_2_3: tmp_0_1_2_3,
                th,
                ...,
                tmp_0_1_2_3=tmp_0_1_2_3,
            )
            tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl_0 = [fl]
            tmp_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda fh, fl, e_fl_0: fasttwosum(xp, device, fh, fl, e_fl_0),
                tmp_0_1_2_3_4,
                ...,
                fh=fh,
                fl=fl,
                e_fl_0=e_fl_0,
            )
            fl = utils._apply_where_with_out(
                xp, cond_0_1, lambda e_fl_0: e_fl_0[0], fl, ..., e_fl_0=e_fl_0
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                fh,
                ...,
                tmp_0_1_2_3_4=tmp_0_1_2_3_4,
            )
            ix = utils._apply_where_with_out(
                xp, cond_0_1, lambda fh: fh, ix, ..., fh=fh
            )
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, ix))
                        << (xp.full((), 12, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_2,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2):
                l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda fl: fl, l, ..., fl=fl
                )
                sfh: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                    (), dtype=xp.int64, device=device
                )
                sfh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda ix, l: (
                        (
                            (xp.astype(utils._view_float64_as_uint64(xp, ix), xp.int64))
                            >> (xp.full((), 63, dtype=xp.int64, device=device))
                        )
                        ^ (
                            (xp.astype(utils._view_float64_as_uint64(xp, l), xp.int64))
                            >> (xp.full((), 63, dtype=xp.int64, device=device))
                        )
                    ),
                    sfh,
                    ...,
                    ix=ix,
                    l=l,
                )
                ix = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda ix, sfh: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, ix))
                        + (
                            xp.astype(
                                (
                                    xp.full(
                                        (),
                                        2251799813685248,
                                        dtype=xp.int64,
                                        device=device,
                                    )
                                )
                                ^ (sfh),
                                xp.uint64,
                            )
                        ),
                    ),
                    ix,
                    ...,
                    ix=ix,
                    sfh=sfh,
                )

            fh = utils._apply_where_with_out(
                xp, cond_0_1, lambda th, ix: (th) + (ix), fh, ..., th=th, ix=ix
            )

        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_0: ~(cond_0_0),
            cond_0_1_2_0,
            ...,
            cond_0_0=cond_0_0,
        )
        if xp.any(cond_0_1_2_0):
            tmp_0_1_2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1 = [fl]
            tmp_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda fh, fl, th, tl, l_fl_0_1: muldd(
                    xp, device, fh, fl, th, tl, l_fl_0_1
                ),
                tmp_0_1_2_0,
                ...,
                fh=fh,
                fl=fl,
                th=th,
                tl=tl,
                l_fl_0_1=l_fl_0_1,
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda l_fl_0_1: l_fl_0_1[0],
                fl,
                ...,
                l_fl_0_1=l_fl_0_1,
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda tmp_0_1_2_0: tmp_0_1_2_0,
                fh,
                ...,
                tmp_0_1_2_0=tmp_0_1_2_0,
            )
            tmp_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl_0_1 = [fl]
            tmp_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda th, tl, fh, fl, e_fl_0_1: fastsum(
                    xp, device, th, tl, fh, fl, e_fl_0_1
                ),
                tmp_0_1_2_3_0,
                ...,
                th=th,
                tl=tl,
                fh=fh,
                fl=fl,
                e_fl_0_1=e_fl_0_1,
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda e_fl_0_1: e_fl_0_1[0],
                fl,
                ...,
                e_fl_0_1=e_fl_0_1,
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda tmp_0_1_2_3_0: tmp_0_1_2_3_0,
                fh,
                ...,
                tmp_0_1_2_3_0=tmp_0_1_2_3_0,
            )
            tmp_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_ix: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_ix = [ix]
            tmp_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda fh, fl, e_ix: fasttwosum(xp, device, fh, fl, e_ix),
                tmp_0_1_2_3_4_0,
                ...,
                fh=fh,
                fl=fl,
                e_ix=e_ix,
            )
            ix = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda e_ix: e_ix[0], ix, ..., e_ix=e_ix
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda tmp_0_1_2_3_4_0: tmp_0_1_2_3_4_0,
                fh,
                ...,
                tmp_0_1_2_3_4_0=tmp_0_1_2_3_4_0,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda ix: (
                    (
                        utils._cast_bool(
                            xp,
                            (
                                (
                                    (utils._view_float64_as_uint64(xp, ix))
                                    + (xp.full((), 4, dtype=xp.uint64, device=device))
                                )
                                & (
                                    xp.full(
                                        (),
                                        4503599627370495,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                )
                            )
                            <= (xp.full((), 4, dtype=xp.uint64, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (
                                (
                                    (utils._view_float64_as_uint64(xp, ix))
                                    >> (xp.full((), 52, dtype=xp.uint64, device=device))
                                )
                                & (xp.full((), 2047, dtype=xp.uint64, device=device))
                            )
                            < (xp.full((), 918, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2_3):
                tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda x, fh: as_exp10_database(xp, device, x, fh),
                    tmp_0_1_2_3_4_5,
                    ...,
                    x=x,
                    fh=fh,
                )
                fh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                    fh,
                    ...,
                    tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
                )

        tmp_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp_0_1_2_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda fh, ie: as_ldexp(xp, device, fh, ie),
            tmp_0_1_2_0_1,
            ...,
            fh=fh,
            ie=ie,
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tmp_0_1_2_0_1: tmp_0_1_2_0_1,
            fh,
            ...,
            tmp_0_1_2_0_1=tmp_0_1_2_0_1,
        )

    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_1_0 = ~(cond)
    if xp.any(cond_0_1_0):
        ix = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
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
        tmp_0_1_2_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l_fl_0_1_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_fl_0_1_0 = [fl]
        tmp_0_1_2_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda fh, fl, th, tl, l_fl_0_1_0: muldd(
                xp, device, fh, fl, th, tl, l_fl_0_1_0
            ),
            tmp_0_1_2_0_1_2,
            ...,
            fh=fh,
            fl=fl,
            th=th,
            tl=tl,
            l_fl_0_1_0=l_fl_0_1_0,
        )
        fl = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda l_fl_0_1_0: l_fl_0_1_0[0],
            fl,
            ...,
            l_fl_0_1_0=l_fl_0_1_0,
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda tmp_0_1_2_0_1_2: tmp_0_1_2_0_1_2,
            fh,
            ...,
            tmp_0_1_2_0_1_2=tmp_0_1_2_0_1_2,
        )
        tmp_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e_fl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        e_fl_0_1_2 = [fl]
        tmp_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda th, tl, fh, fl, e_fl_0_1_2: fastsum(
                xp, device, th, tl, fh, fl, e_fl_0_1_2
            ),
            tmp_0_1_2_3_0_1,
            ...,
            th=th,
            tl=tl,
            fh=fh,
            fl=fl,
            e_fl_0_1_2=e_fl_0_1_2,
        )
        fl = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda e_fl_0_1_2: e_fl_0_1_2[0],
            fl,
            ...,
            e_fl_0_1_2=e_fl_0_1_2,
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda tmp_0_1_2_3_0_1: tmp_0_1_2_3_0_1,
            fh,
            ...,
            tmp_0_1_2_3_0_1=tmp_0_1_2_3_0_1,
        )
        tmp_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        e_tl = [tl]
        tmp_0_1_2_3_4_0_1 = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda ix, fh, e_tl: fasttwosum(xp, device, ix, fh, e_tl),
            tmp_0_1_2_3_4_0_1,
            ...,
            ix=ix,
            fh=fh,
            e_tl=e_tl,
        )
        tl = utils._apply_where_with_out(
            xp, cond_0_1_0, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda tmp_0_1_2_3_4_0_1: tmp_0_1_2_3_4_0_1,
            fh,
            ...,
            tmp_0_1_2_3_4_0_1=tmp_0_1_2_3_4_0_1,
        )
        fl = utils._apply_where_with_out(
            xp, cond_0_1_0, lambda fl, tl: (fl) + (tl), fl, ..., fl=fl, tl=tl
        )
        tmp_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tmp_0_1_2_3_4_5_0 = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda fh, fl: as_todenormal(xp, device, (fh) + (fl)),
            tmp_0_1_2_3_4_5_0,
            ...,
            fh=fh,
            fl=fl,
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_0_1_0,
            lambda tmp_0_1_2_3_4_5_0: tmp_0_1_2_3_4_5_0,
            fh,
            ...,
            tmp_0_1_2_3_4_5_0=tmp_0_1_2_3_4_5_0,
        )

    out = fh
    return out
    return out


def exp10[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded 10^x exponential function for binary64 values."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp10_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def exp10_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda aix: utils._cast_bool(
                xp,
                (aix)
                > (xp.full((), 4644130490496809470, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            aix=aix,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda x: (x) + (x), out, ..., x=x
                )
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

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    == (
                        xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2_3,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2_3):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda ix: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ix))
                            >> (xp.full((), 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    ix=ix,
                )
                cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda cond_0_1_2_3_4: cond_0_1_2_3_4,
                    cond_0_1_2_3_4_5,
                    ...,
                    cond_0_1_2_3_4=cond_0_1_2_3_4,
                )
                if xp.any(cond_0_1_2_3_4_5):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda: xp.full((), 0.0, dtype=xp.float64, device=device),
                        out,
                        ...,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5,
                        ...,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda cond_0_1_2_3_4: ~(cond_0_1_2_3_4),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    cond_0_1_2_3_4=cond_0_1_2_3_4,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3_4_5_6, lambda x: x, out, ..., x=x
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6,
                        ...,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3,
                    ...,
                    r_return=r_return,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, ix))
                        >> (xp.full((), 63, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                ix=ix,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), float("inf"), dtype=xp.float64, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full((), 4644400575056931666, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2_3_4_5_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda: xp.full((), 0.0, dtype=xp.float64, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_0,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, ix))
                    << (xp.full((), 16, dtype=xp.uint64, device=device))
                )
                == (xp.full((), 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_0,
            ...,
            ix=ix,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda aix: utils._cast_bool(
                    xp,
                    ((aix) >> (xp.full((), 48, dtype=xp.uint64, device=device)))
                    <= (xp.full((), 16438, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_2_3_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2_3_0):
                kx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                kx = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0, lambda x: xp.round(x), kx, ..., x=x
                )
                cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda kx, x: utils._cast_bool(xp, (kx) == (x)),
                    cond_0_1_2_3_4_0_1,
                    ...,
                    kx=kx,
                    x=x,
                )
                if xp.any(cond_0_1_2_3_4_0_1):
                    k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    k = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_0_1,
                        lambda kx: xp.astype(kx, xp.int64),
                        k,
                        ...,
                        kx=kx,
                    )
                    cond_0_1_2_3_4_5_0_1: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_0_1,
                        lambda k: utils._cast_bool(
                            xp, (k) >= (xp.full((), 0, dtype=xp.int64, device=device))
                        ),
                        cond_0_1_2_3_4_5_0_1,
                        ...,
                        k=k,
                    )
                    if xp.any(cond_0_1_2_3_4_5_0_1):
                        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_0_1,
                            lambda: xp.full((), 1.0, dtype=xp.float64, device=device),
                            r,
                            ...,
                        )
                        i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                            (), dtype=xp.int64, device=device
                        )
                        i = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_0_1,
                            lambda: xp.full((), 0, dtype=xp.int64, device=device),
                            i,
                            ...,
                        )
                        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                            (), dtype=xp.bool, device=device
                        )
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            r_break,
                            ...,
                        )
                        while True:
                            cond_0_1_2_3_4_5_6_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_0_1,
                                lambda i, k: utils._cast_bool(xp, (i) >= (k)),
                                cond_0_1_2_3_4_5_6_0,
                                ...,
                                i=i,
                                k=k,
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_0):
                                r_break = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_break,
                                    ...,
                                )
                                if xp.all(r_break):
                                    break

                                cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_0,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5_6_0,
                                    ...,
                                )

                            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_0_1,
                                lambda r_break: ~(r_break),
                                cond_0_1_2_3_4_5_0_1,
                                ...,
                                r_break=r_break,
                            )
                            r = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_0_1,
                                lambda r: (
                                    (r)
                                    * (
                                        xp.full(
                                            (), 10.0, dtype=xp.float64, device=device
                                        )
                                    )
                                ),
                                r,
                                ...,
                                r=r,
                            )
                            i = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_0_1,
                                lambda i: (
                                    (i)
                                    + (xp.full((), 1, dtype=xp.int64, device=device))
                                ),
                                i,
                                ...,
                                i=i,
                            )
                            if xp.all(r_break):
                                break

                        cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_0_1,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_0_1,
                            ...,
                            r_return=r_return,
                        )
                        out = utils._apply_where_with_out(
                            xp, cond_0_1_2_3_4_5_0_1, lambda r: r, out, ..., r=r
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_0_1,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2_3_4_5_0_1,
                            ...,
                        )

                    cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_0_1,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_0_1,
                        ...,
                        r_return=r_return,
                    )

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda aix: utils._cast_bool(
                xp,
                (aix)
                <= (xp.full((), 4358300793907373326, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_0_1,
            ...,
            aix=aix,
        )
        if xp.any(cond_0_1_2_3_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda x: (xp.full((), 1.0, dtype=xp.float64, device=device)) + (x),
                out,
                ...,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_0_1,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda x: xp.round(
                (xp.full((), 13606.617476658635, dtype=xp.float64, device=device)) * (x)
            ),
            t,
            ...,
            x=x,
        )
        jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jt = utils._apply_where_with_out(
            xp, cond_0, lambda t: xp.astype(t, xp.int64), jt, ..., t=t
        )
        i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jt: (jt) & (xp.full((), 63, dtype=xp.int64, device=device)),
            i1,
            ...,
            jt=jt,
        )
        i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jt: (
                ((jt) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            jt=jt,
        )
        ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ie = utils._apply_where_with_out(
            xp,
            cond_0,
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
            cond_0,
            lambda i0: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (
                    (xp.full((), 49, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i0, xp.uint64))
                        * (xp.full((), 2, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full((), 1, dtype=xp.uint64, device=device)),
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
            cond_0,
            lambda i0: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (xp.full((), 49, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i0, xp.uint64))
                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                ),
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
            cond_0,
            lambda i1: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (
                    (xp.full((), 177, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full((), 2, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full((), 1, dtype=xp.uint64, device=device)),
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
            cond_0,
            lambda i1: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (xp.full((), 177, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                ),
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
        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_tl = [tl]
        tmp = utils._apply_where_with_out(
            xp,
            cond_0,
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
            xp, cond_0, lambda l_tl: l_tl[0], tl, ..., l_tl=l_tl
        )
        th = utils._apply_where_with_out(xp, cond_0, lambda tmp: tmp, th, ..., tmp=tmp)
        dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda x, t: (
                (
                    (x)
                    - (
                        (
                            xp.full(
                                (),
                                7.349365125719487e-5,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (t)
                    )
                )
                - (
                    (
                        xp.full(
                            (), 2.795678930181113e-14, dtype=xp.float64, device=device
                        )
                    )
                    * (t)
                )
            ),
            dx,
            ...,
            x=x,
            t=t,
        )
        dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx2 = utils._apply_where_with_out(
            xp, cond_0, lambda dx: (dx) * (dx), dx2, ..., dx=dx
        )
        p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        p = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda dx, dx2: (
                (
                    (xp.full((), 2.302585092994046, dtype=xp.float64, device=device))
                    + (
                        (dx)
                        * (
                            xp.full(
                                (), 2.650949055239199, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (dx2)
                    * (
                        (
                            xp.full(
                                (), 2.0346785932039073, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (dx)
                            * (
                                xp.full(
                                    (),
                                    1.171255149401227,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            p,
            ...,
            dx=dx,
            dx2=dx2,
        )
        fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fh = utils._apply_where_with_out(xp, cond_0, lambda th: th, fh, ..., th=th)
        fx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fx = utils._apply_where_with_out(
            xp, cond_0, lambda th, dx: (th) * (dx), fx, ..., th=th, dx=dx
        )
        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tl, fx, p: (tl) + ((fx) * (p)),
            fl,
            ...,
            tl=tl,
            fx=fx,
            p=p,
        )
        cond_0_1_2_3_4_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix: utils._cast_bool(
                xp,
                (utils._view_float64_as_uint64(xp, ix))
                < (xp.full((), 13867491935800207938, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_0_1_2,
            ...,
            ix=ix,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_1_2_3_4_0_1_2: cond_0_1_2_3_4_0_1_2,
            cond,
            ...,
            cond_0_1_2_3_4_0_1_2=cond_0_1_2_3_4_0_1_2,
        )
        if xp.any(cond):
            ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ub = utils._apply_where_with_out(
                xp,
                cond,
                lambda fh, fl: (
                    (fh)
                    + ((fl) + (xp.full((), 2.17e-19, dtype=xp.float64, device=device)))
                ),
                ub,
                ...,
                fh=fh,
                fl=fl,
            )
            lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            lb = utils._apply_where_with_out(
                xp,
                cond,
                lambda fh, fl: (
                    (fh)
                    + ((fl) - (xp.full((), 2.17e-19, dtype=xp.float64, device=device)))
                ),
                lb,
                ...,
                fh=fh,
                fl=fl,
            )
            cond_0_1_2_3_4_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb, ub: utils._cast_bool(xp, (lb) != (ub)),
                cond_0_1_2_3_4_0_0,
                ...,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_1_2_3_4_0_0):
                tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_0,
                    lambda x: as_exp10_accurate(xp, device, x),
                    tmp_0,
                    ...,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_0_0, lambda tmp_0: tmp_0, out, ..., tmp_0=tmp_0
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0_0,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda fh, fl, ie: as_ldexp(xp, device, (fh) + (fl), ie),
                tmp_0_0,
                ...,
                fh=fh,
                fl=fl,
                ie=ie,
            )
            fh = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_0: tmp_0_0, fh, ..., tmp_0_0=tmp_0_0
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda cond: ~(cond), cond_0_1_2_3_4_0_0_1, ..., cond=cond
        )
        if xp.any(cond_0_1_2_3_4_0_0_1):
            ix = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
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
            tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_tl = [tl]
            tmp_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda ix, fh, e_tl: fasttwosum(xp, device, ix, fh, e_tl),
                tmp_0_0_1,
                ...,
                ix=ix,
                fh=fh,
                e_tl=e_tl,
            )
            tl = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_0_0_1, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda tmp_0_0_1: tmp_0_0_1,
                fh,
                ...,
                tmp_0_0_1=tmp_0_0_1,
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda fl, tl: (fl) + (tl),
                fl,
                ...,
                fl=fl,
                tl=tl,
            )
            lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            lb_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda fh, fl: (
                    (fh)
                    + ((fl) - (xp.full((), 2.17e-19, dtype=xp.float64, device=device)))
                ),
                lb_0,
                ...,
                fh=fh,
                fl=fl,
            )
            ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ub_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda fh, fl: (
                    (fh)
                    + ((fl) + (xp.full((), 2.17e-19, dtype=xp.float64, device=device)))
                ),
                ub_0,
                ...,
                fh=fh,
                fl=fl,
            )
            cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda lb_0, ub_0: utils._cast_bool(xp, (lb_0) != (ub_0)),
                cond_0_1_2_3_4_5_0_1_2,
                ...,
                lb_0=lb_0,
                ub_0=ub_0,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1_2):
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda x: as_exp10_accurate(xp, device, x),
                    tmp_0_1,
                    ...,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda tmp_0_1: tmp_0_1,
                    out,
                    ...,
                    tmp_0_1=tmp_0_1,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_0_1_2,
                    ...,
                )

            cond_0_1_2_3_4_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_0_0_1,
                ...,
                r_return=r_return,
            )
            tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda fh, fl: as_todenormal(xp, device, (fh) + (fl)),
                tmp_0_1_0,
                ...,
                fh=fh,
                fl=fl,
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0_1,
                lambda tmp_0_1_0: tmp_0_1_0,
                fh,
                ...,
                tmp_0_1_0=tmp_0_1_0,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(xp, cond_0, lambda fh: fh, out, ..., fh=fh)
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

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
