# Correctly rounded hyperbolic cosine for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/cosh/cosh.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cosh"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[333]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.1001875279194748, dtype=xp.float64, device=device),
                xp.full(shape, 1.005022969789496, dtype=xp.float64, device=device),
                xp.full(shape, -6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.1653463259254159, dtype=xp.float64, device=device),
                xp.full(shape, 1.0137008756106034, dtype=xp.float64, device=device),
                xp.full(shape, 4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.2182674846488639, dtype=xp.float64, device=device),
                xp.full(shape, 1.0239150658903182, dtype=xp.float64, device=device),
                xp.full(shape, 6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.2726533410627696, dtype=xp.float64, device=device),
                xp.full(shape, 1.037400760741349, dtype=xp.float64, device=device),
                xp.full(shape, 4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.30972193314499713, dtype=xp.float64, device=device),
                xp.full(shape, 1.0483484876877136, dtype=xp.float64, device=device),
                xp.full(shape, -6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.5069751491863607, dtype=xp.float64, device=device),
                xp.full(shape, 1.131288143314319, dtype=xp.float64, device=device),
                xp.full(shape, -5.551115123125783e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8242424975584222, dtype=xp.float64, device=device),
                xp.full(shape, 1.3593599859505612, dtype=xp.float64, device=device),
                xp.full(shape, -6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.0636504029546148, dtype=xp.float64, device=device),
                xp.full(shape, 1.6210600367549, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5407439555097887e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.08406746741621, dtype=xp.float64, device=device),
                xp.full(shape, 1.6474491841784524, dtype=xp.float64, device=device),
                xp.full(shape, 2.465190328815662e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.9132766022536596, dtype=xp.float64, device=device),
                xp.full(shape, 3.461424127615681, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251565e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.524171669189694, dtype=xp.float64, device=device),
                xp.full(shape, 6.280338804628224, dtype=xp.float64, device=device),
                xp.full(shape, 1.9721522630525295e-31, dtype=xp.float64, device=device),
                xp.full(shape, 5.786625352653461, dtype=xp.float64, device=device),
                xp.full(shape, 162.95719950977306, dtype=xp.float64, device=device),
                xp.full(shape, -7.888609052210118e-31, dtype=xp.float64, device=device),
                xp.full(shape, 10.843425258684126, dtype=xp.float64, device=device),
                xp.full(shape, 25598.21953169233, dtype=xp.float64, device=device),
                xp.full(shape, 8.077935669463161e-28, dtype=xp.float64, device=device),
                xp.full(shape, 11.675069251598568, dtype=xp.float64, device=device),
                xp.full(shape, 58801.466327066475, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0194839173657902e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 11.993967969642801, dtype=xp.float64, device=device),
                xp.full(shape, 80888.00229316112, dtype=xp.float64, device=device),
                xp.full(shape, 3.2311742677852644e-27, dtype=xp.float64, device=device),
                xp.full(shape, 23.26497462840841, dtype=xp.float64, device=device),
                xp.full(shape, 6350678203.498573, dtype=xp.float64, device=device),
                xp.full(shape, -2.384185791015625e-7, dtype=xp.float64, device=device),
                xp.full(shape, 60.06174039698168, dtype=xp.float64, device=device),
                xp.full(shape, 6.073687348575258e25, dtype=xp.float64, device=device),
                xp.full(shape, 5.960464477539063e-8, dtype=xp.float64, device=device),
                xp.full(shape, 89.11403663154066, dtype=xp.float64, device=device),
                xp.full(shape, 2.5159637154374956e38, dtype=xp.float64, device=device),
                xp.full(shape, -1048576.0, dtype=xp.float64, device=device),
                xp.full(shape, 170.40063412375622, dtype=xp.float64, device=device),
                xp.full(shape, 5.046904851182803e73, dtype=xp.float64, device=device),
                xp.full(shape, 4.3556142965880123e40, dtype=xp.float64, device=device),
                xp.full(shape, 301.663664262519, dtype=xp.float64, device=device),
                xp.full(shape, 5.126663166814058e130, dtype=xp.float64, device=device),
                xp.full(shape, 1.093625362391506e99, dtype=xp.float64, device=device),
                xp.full(shape, 470.2797657541442, dtype=xp.float64, device=device),
                xp.full(shape, 8.687148032216733e203, dtype=xp.float64, device=device),
                xp.full(shape, -9.661343807543146e170, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 7.180385960686095e-29, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, -1.523885870582321e-28, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.213309146126262e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, -6.859765205627812e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device),
                xp.full(shape, 2.3129646346369136e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.001388888888888889, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3005440312980423e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.48015873015873e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.1765137868287872e-23, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.523477860336858e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(shape, 5.1092250289734445e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 7.60083887402709e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 8.551889705537964e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.7593257387720916e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, -7.899853966841582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, -6.656660436056593e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, -3.046782079812471e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, 5.2660368715706944e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 1.0410278456845571e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 5.165856758795456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 8.912812676025407e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 3.250710218863828e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 3.829204836924094e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 5.554203254218078e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 3.982015231465646e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 6.644981499252301e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, -7.712630692681488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8987816313025296e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, 4.658027591836937e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.7113898212968784e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(shape, 2.667932131342186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 1.713594918243561e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 2.5382502794888315e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, -7.181536135519455e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, -2.858731210038861e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(shape, 8.927282594831731e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 7.700948379802988e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 9.593797919118849e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, -6.770511658794785e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, -9.614213209051323e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, -9.667293313452913e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2031642489053654e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(shape, -3.023758134993988e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(shape, -5.600377186075217e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.4839945568927964e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, 1.4192920154284036e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, -1.016455327754295e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1024941712342561e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5255981507445384, dtype=xp.float64, device=device),
                xp.full(shape, 7.94983480969762e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 3.7812070533575275e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0136916471278304e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0094406542311962e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.593142151342267, dtype=xp.float64, device=device),
                xp.full(shape, 2.4707192569797888e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, -6.712955084707083e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0125679913674774e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(shape, 5.890992696713101e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 8.199010020581498e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, -8.0237193703977e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8513804182631107e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, 3.164389299292957e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 2.960140695448874e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 6.429731796556571e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 1.822745842791209e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, -9.969531538920349e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, 3.2831072242456266e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 9.761887490727594e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, -6.122763413004143e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, 3.40340353521653e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0619946056195964e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(shape, 1.0332385960676326e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 8.960767791036667e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 4.0388753109278167e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.336185335478462e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0001692397053021, dtype=xp.float64, device=device),
                xp.full(shape, -5.141333931318957e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003385080526823, dtype=xp.float64, device=device),
                xp.full(shape, 6.962424022020573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0005078050469876, dtype=xp.float64, device=device),
                xp.full(shape, -5.115123297685667e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0006771306930664, dtype=xp.float64, device=device),
                xp.full(shape, 8.422990024586488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0008464849957674, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8245220747761684e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.001015867959941, dtype=xp.float64, device=device),
                xp.full(shape, -7.180424565592133e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0011852795904375, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8973728416792996e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0013547198921082, dtype=xp.float64, device=device),
                xp.full(shape, 9.06044106726912e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0015241888698057, dtype=xp.float64, device=device),
                xp.full(shape, -7.17327634990032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0016936865283832, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3307196246722662e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0018632128726943, dtype=xp.float64, device=device),
                xp.full(shape, 2.572692594322112e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002032767907594, dtype=xp.float64, device=device),
                xp.full(shape, -3.929937785484517e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002202351637938, dtype=xp.float64, device=device),
                xp.full(shape, 8.461377247994717e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0023719640685822, dtype=xp.float64, device=device),
                xp.full(shape, -4.19488324163994e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0025416052043845, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6366159286922646e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0027112750502025, dtype=xp.float64, device=device),
                xp.full(shape, -2.610944063243938e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0028809736108952, dtype=xp.float64, device=device),
                xp.full(shape, 1.7530784779823324e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0030507008913223, dtype=xp.float64, device=device),
                xp.full(shape, 5.753923525628267e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0032204568963443, dtype=xp.float64, device=device),
                xp.full(shape, -8.684922005117958e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0033902416308227, dtype=xp.float64, device=device),
                xp.full(shape, 9.490035430981776e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0035600550996193, dtype=xp.float64, device=device),
                xp.full(shape, -8.710380605818421e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0037298973075977, dtype=xp.float64, device=device),
                xp.full(shape, 3.4958916958571545e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.003899768259621, dtype=xp.float64, device=device),
                xp.full(shape, 9.753787549840241e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004069667960554, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0576221196292857e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0042395964152628, dtype=xp.float64, device=device),
                xp.full(shape, 4.209188738127126e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0044095536286128, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6700166857554785e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0045795396054717, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6231463554124514e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0047495543507072, dtype=xp.float64, device=device),
                xp.full(shape, 2.3028539278028114e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004919597869188, dtype=xp.float64, device=device),
                xp.full(shape, 1.6418046976773032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0050896701657839, dtype=xp.float64, device=device),
                xp.full(shape, 3.726698431828413e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005259771245365, dtype=xp.float64, device=device),
                xp.full(shape, 9.499186535455033e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0054299011128027, dtype=xp.float64, device=device),
                xp.full(shape, -8.680931314444582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0056000597729693, dtype=xp.float64, device=device),
                xp.full(shape, 4.0005474910301175e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005770247230737, dtype=xp.float64, device=device),
                xp.full(shape, 7.190499111509974e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00594046349098, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3908068671065786e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.006110708558573, dtype=xp.float64, device=device),
                xp.full(shape, -8.14020864257305e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006280982438391, dtype=xp.float64, device=device),
                xp.full(shape, -5.762151043749534e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00645128513531, dtype=xp.float64, device=device),
                xp.full(shape, 6.745278477310458e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066216166542072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8998557240346293e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0067919769999607, dtype=xp.float64, device=device),
                xp.full(shape, -9.637430032316406e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006962366177449, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2528654462453979e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0071327841915512, dtype=xp.float64, device=device),
                xp.full(shape, 3.020578887843694e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.007303231047148, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.8693942586085655e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0074737067491204, dtype=xp.float64, device=device),
                xp.full(shape, 5.224029937687454e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0076442113023503, dtype=xp.float64, device=device),
                xp.full(shape, -9.361543551478456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0078147447117207, dtype=xp.float64, device=device),
                xp.full(shape, -8.65251323306195e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.007985306982115, dtype=xp.float64, device=device),
                xp.full(shape, -3.252058756084308e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0081558981184175, dtype=xp.float64, device=device),
                xp.full(shape, -9.917232268060916e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0083265181255139, dtype=xp.float64, device=device),
                xp.full(shape, -7.136047404162522e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0084971670082898, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7268683712243217e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0086678447716324, dtype=xp.float64, device=device),
                xp.full(shape, -6.619954693673941e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0088385514204294, dtype=xp.float64, device=device),
                xp.full(shape, 3.56545690151302e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0090092869595693, dtype=xp.float64, device=device),
                xp.full(shape, 3.717310013708818e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0091800513939415, dtype=xp.float64, device=device),
                xp.full(shape, 7.062572406825526e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0093508447284363, dtype=xp.float64, device=device),
                xp.full(shape, -1.432141230342882e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0095216669679448, dtype=xp.float64, device=device),
                xp.full(shape, 1.566818801313411e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0096925181173586, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1043695780393687e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0098633981815708, dtype=xp.float64, device=device),
                xp.full(shape, -5.767317427160398e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0100343071654745, dtype=xp.float64, device=device),
                xp.full(shape, 4.8354849784403835e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0102052450739643, dtype=xp.float64, device=device),
                xp.full(shape, 7.015121289715441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0103762119119353, dtype=xp.float64, device=device),
                xp.full(shape, 7.161802873619573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0105472076842836, dtype=xp.float64, device=device),
                xp.full(shape, 1.0504659134084051e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.010718232395906, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def as_cosh_database[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    f: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    f = _utils._copy_array(xp, f)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b = xp.full(shape, 20, dtype=xp.int32, device=device)
    m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    m = xp.full(shape, 10, dtype=xp.int32, device=device)
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, a, b: _utils._cast_bool(xp, (a) > (b)),
                cond,
                ...,
                shape=shape,
                a=a,
                b=b,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, m, ax: _utils._cast_bool(
                    xp,
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.astype(m, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                        )
                    )
                    < (ax),
                ),
                cond_0,
                ...,
                shape=shape,
                m=m,
                ax=ax,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cond_0: cond_0,
                cond_0_0,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_0):
                a = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, m: (
                        (m) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    a,
                    ...,
                    shape=shape,
                    m=m,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cond_0: ~(cond_0),
                cond_0_0_1,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_0_1):
                cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, m, ax: _utils._cast_bool(
                        xp,
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.astype(m, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                            )
                        )
                        == (ax),
                    ),
                    cond_0_0_0,
                    ...,
                    shape=shape,
                    m=m,
                    ax=ax,
                )
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_0_0: cond_0_0_0,
                    cond_0_1,
                    ...,
                    shape=shape,
                    cond_0_0_0=cond_0_0_0,
                )
                if xp.any(cond_0_1):
                    f = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, m: (
                            (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut),
                                    (
                                        (xp.astype(m, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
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
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut),
                                    (
                                        (xp.astype(m, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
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
                        f,
                        ...,
                        shape=shape,
                        m=m,
                    )
                    r_break = _utils._apply_where_with_out(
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

                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_break: ~(r_break),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_0_0: ~(cond_0_0_0),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    cond_0_0_0=cond_0_0_0,
                )
                if xp.any(cond_0_1_0):
                    b = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, m: (
                            (m) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                        ),
                        b,
                        ...,
                        shape=shape,
                        m=m,
                    )

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_break: ~(r_break),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            m = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, a, b: (
                    ((a) + (b)) // (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                m,
                ...,
                shape=shape,
                a=a,
                b=b,
            )

        if xp.all(r_break):
            break

    out = f
    return out
    return out


def fasttwosum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.float64],
    e: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    out = s
    return out
    return out


def muldd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h = (ch) * (xh)
    l[0] = ((_utils.mul_add_float64(xp, ch, xh, -(h))) + ((xh) * (cl))) + ((ch) * (xl))
    out = h
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    n = _utils._copy_array(xp, n)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_cl = [cl]
    impure = fasttwosum(
        xp,
        shape,
        device,
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            ),
        ),
        l[0],
        e_cl,
    )
    cl = e_cl[0]
    ch = impure
    cl = (cl) + (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (
                (c)
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        )
    )
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0 = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: _utils._cast_bool(
                    xp, (impure_0) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0_1,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1: impure_0_1,
                ch,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_e: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_e = [e]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, e_e: fasttwosum(
                    xp,
                    shape,
                    device,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    ch,
                    e_e,
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                e_e=e_e,
            )
            e = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_e: e_e[0],
                e,
                ...,
                shape=shape,
                e_e=e_e,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1_2: impure_0_1_2,
                ch,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cl, c, i, e: (
                    (
                        (cl)
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (c)
                                    + (
                                        (xp.astype(i, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                    + (e)
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                c=c,
                i=i,
                e=e,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_exp_accurate[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    t: _utils.ShapedArray[Shape, Device, _utils.float64],
    th: _utils.ShapedArray[Shape, Device, _utils.float64],
    tl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    t = _utils._copy_array(xp, t)
    th = _utils._copy_array(xp, th)
    tl = _utils._copy_array(xp, tl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx = (x) - (
        (xp.full(shape, 0.00016922538588914904, dtype=xp.float64, device=device)) * (t)
    )
    dxl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dxl = (xp.full(shape, 1.0256140314162804e-14, dtype=xp.float64, device=device)) * (
        t
    )
    dxll: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dxll = (
        (xp.full(shape, 3.2042720746546034e-31, dtype=xp.float64, device=device)) * (t)
    ) + (
        _utils.mul_add_float64(
            xp,
            xp.full(shape, 1.0256140314162804e-14, dtype=xp.float64, device=device),
            t,
            -(dxl),
        )
    )
    dxh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dxh = (dx) + (dxl)
    dxl = (((dx) - (dxh)) + (dxl)) + (dxll)
    fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = (dxh) * (
        (xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device))
        + (
            (dxh)
            * (
                (xp.full(shape, 0.008333333338507347, dtype=xp.float64, device=device))
                + (
                    (dxh)
                    * (
                        xp.full(
                            shape,
                            0.0013888888882434365,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            )
        )
    )
    fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl = [fl]
    impure = polydd(
        xp,
        shape,
        device,
        dxh,
        dxl,
        xp.full(shape, 3, dtype=xp.int32, device=device),
        xp.full(shape, 63, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = impure
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0 = [fl]
    impure_0 = muldd(xp, shape, device, dxh, dxl, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = impure_0
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0_1 = [fl]
    impure_0_1 = muldd(xp, shape, device, th, tl, fh, fl, l_fl_0_1)
    fl = l_fl_0_1[0]
    fh = impure_0_1
    zh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zh = (th) + (fh)
    zl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zl = ((th) - (zh)) + (fh)
    uh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    uh = (zh) + (tl)
    ul: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ul = (((zh) - (uh)) + (tl)) + (zl)
    vh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    vh = (uh) + (fl)
    vl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    vl = (((uh) - (vh)) + (fl)) + (ul)
    l[0] = vl
    out = vh
    return out
    return out


def as_cosh_zero[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2l = _utils.mul_add_float64(xp, x, x, -(x2))
    y2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    y2 = (x2) * (
        (xp.full(shape, 2.755731922398589e-7, dtype=xp.float64, device=device))
        + (
            (x2)
            * (
                (xp.full(shape, 2.087675698791894e-9, dtype=xp.float64, device=device))
                + (
                    (x2)
                    * (
                        (
                            xp.full(
                                shape,
                                1.1470745275937053e-11,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x2)
                            * (
                                xp.full(
                                    shape,
                                    4.7805756776808083e-14,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            )
        )
    )
    y1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_y2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_y2 = [y2]
    impure = polydd(
        xp,
        shape,
        device,
        x2,
        x2l,
        xp.full(shape, 4, dtype=xp.int32, device=device),
        xp.full(shape, 69, dtype=xp.uint64, device=device),
        l_y2,
    )
    y2 = l_y2[0]
    y1 = impure
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_y2_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_y2_0 = [y2]
    impure_0 = muldd(xp, shape, device, y1, y2, x2, x2l, l_y2_0)
    y2 = l_y2_0[0]
    y1 = impure_0
    y0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_y1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_y1 = [y1]
    impure_0_1 = fasttwosum(
        xp,
        shape,
        device,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        y1,
        e_y1,
    )
    y1 = e_y1[0]
    y0 = impure_0_1
    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_y2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_y2 = [y2]
    impure_0_1_2 = fasttwosum(xp, shape, device, y1, y2, e_y2)
    y2 = e_y2[0]
    y1 = impure_0_1_2
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = y1
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp,
        (
            (_utils._view_float64_as_uint64(xp, t))
            & (xp.full(shape, 1048575, dtype=xp.uint64, device=device))
        )
        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond):
        w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        w = _utils._apply_where_with_out(
            xp, cond, lambda shape, y2: y2, w, ..., shape=shape, y2=y2
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, w, t: _utils._cast_bool(
                xp,
                (
                    (
                        (_utils._view_float64_as_uint64(xp, w))
                        ^ (_utils._view_float64_as_uint64(xp, t))
                    )
                    >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                )
                != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0,
            ...,
            shape=shape,
            w=w,
            t=t,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, cond_0: cond_0,
            cond_0_1,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_1):
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t: _utils._view_uint64_as_float64(
                    xp,
                    (_utils._view_float64_as_uint64(xp, t))
                    - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t,
                ...,
                shape=shape,
                t=t,
            )

        cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, cond_0: ~(cond_0),
            cond_0_1_0,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_1_0):
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, t: _utils._view_uint64_as_float64(
                    xp,
                    (_utils._view_float64_as_uint64(xp, t))
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t,
                ...,
                shape=shape,
                t=t,
            )

        y1 = _utils._apply_where_with_out(
            xp, cond, lambda shape, t: t, y1, ..., shape=shape, t=t
        )

    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, t))
                    & (xp.full(shape, 1048575, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 1048575, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1_2):
            impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            impure_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, x, y0, y1: as_cosh_database(
                    xp, shape, device, x, (y0) + (y1)
                ),
                impure_0_1_2_3,
                ...,
                shape=shape,
                x=x,
                y0=y0,
                y1=y1,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y0, y1: (y0) + (y1),
            out,
            ...,
            shape=shape,
            y0=y0,
            y1=y1,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out


def cosh[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly rounded hyperbolic cosine for binary64 values."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cosh_impl(xp, shape, device, x)
    return out


def cosh_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    v0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v0 = _utils.mul_add_float64(
        xp,
        ax,
        xp.full(shape, 5909.278887481194, dtype=xp.float64, device=device),
        xp.full(shape, 100663296.5, dtype=xp.float64, device=device),
    )
    jt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    jt = v0
    v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = v0
    v = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, v))
        & (xp.full(shape, 18446744073642442752, dtype=xp.uint64, device=device)),
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = (v) - (xp.full(shape, 100663296.0, dtype=xp.float64, device=device))
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = ax
    aix: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    aix = _utils._view_float64_as_uint64(xp, ix)
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                < (xp.full(shape, 4593671619917905920, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            aix=aix,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    < (
                        xp.full(
                            shape, 4490088828488384512, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, ax: _utils.mul_add_float64(
                        xp,
                        ax,
                        xp.full(
                            shape,
                            2.7755575615628914e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2 = _utils._apply_where_with_out(
                xp, cond, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
            )
            x4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x4 = _utils._apply_where_with_out(
                xp, cond, lambda shape, x2: (x2) * (x2), x4, ..., shape=shape, x2=x2
            )
            p: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            p = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x2, x4: (
                    (x2)
                    * (
                        (
                            (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        shape,
                                        0.04166666666666666,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (x4)
                            * (
                                (
                                    (
                                        xp.full(
                                            shape,
                                            0.0013888888888944767,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (x2)
                                        * (
                                            xp.full(
                                                shape,
                                                2.4801586239054082e-5,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (x4)
                                    * (
                                        xp.full(
                                            shape,
                                            2.756532858526234e-7,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                p,
                ...,
                shape=shape,
                x2=x2,
                x4=x4,
            )
            e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x2: (
                    (x2)
                    * (
                        xp.full(
                            shape,
                            6.730727086790012e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                e,
                ...,
                shape=shape,
                x2=x2,
            )
            lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, p, e: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + ((p) - (e))
                ),
                lb,
                ...,
                shape=shape,
                p=p,
                e=e,
            )
            ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, p, e: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + ((p) + (e))
                ),
                ub,
                ...,
                shape=shape,
                p=p,
                e=e,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, lb, ub: _utils._cast_bool(xp, (lb) == (ub)),
                cond_0_0,
                ...,
                shape=shape,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: as_cosh_zero(xp, shape, device, x),
                impure,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                > (xp.full(shape, 4649460627574225021, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            aix=aix,
        )
        if xp.any(cond_0_1):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, x: (x) + (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    == (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, x: xp.abs(x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(
                    shape, float("inf"), dtype=xp.float64, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        il: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        il = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: xp.astype(
                (
                    (_utils._view_float64_as_uint64(xp, jt))
                    << (xp.full(shape, 14, dtype=xp.uint64, device=device))
                )
                >> (xp.full(shape, 40, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            il,
            ...,
            shape=shape,
            jt=jt,
        )
        jl: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        jl = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, il: -(il), jl, ..., shape=shape, il=il
        )
        i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, il: (
                (il) & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            i1,
            ...,
            shape=shape,
            il=il,
        )
        i0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, il: (
                ((il) >> (xp.full(shape, 6, dtype=xp.int64, device=device)))
                & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            shape=shape,
            il=il,
        )
        ie: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        ie = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, il: (
                (il) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
            ),
            ie,
            ...,
            shape=shape,
            il=il,
        )
        j1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        j1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jl: (
                (jl) & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            j1,
            ...,
            shape=shape,
            jl=jl,
        )
        j0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        j0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jl: (
                ((jl) >> (xp.full(shape, 6, dtype=xp.int64, device=device)))
                & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            j0,
            ...,
            shape=shape,
            jl=jl,
        )
        je: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        je = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jl: (
                (jl) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
            ),
            je,
            ...,
            shape=shape,
            jl=jl,
        )
        sp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sp = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ie: _utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full(shape, 1022, dtype=xp.int64, device=device)) + (ie),
                        xp.uint64,
                    )
                )
                << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
            ),
            sp,
            ...,
            shape=shape,
            ie=ie,
        )
        sm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sm = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, je: _utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full(shape, 1022, dtype=xp.int64, device=device)) + (je),
                        xp.uint64,
                    )
                )
                << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
            ),
            sm,
            ...,
            shape=shape,
            je=je,
        )
        t0h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t0h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i0: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (
                    (xp.full(shape, 77, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i0, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
            ),
            t0h,
            ...,
            shape=shape,
            i0=i0,
        )
        t0l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t0l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i0: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 77, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i0, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                ),
            ),
            t0l,
            ...,
            shape=shape,
            i0=i0,
        )
        t1h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t1h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i1: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (
                    (xp.full(shape, 205, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
            ),
            t1h,
            ...,
            shape=shape,
            i1=i1,
        )
        t1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t1l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i1: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 205, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                ),
            ),
            t1l,
            ...,
            shape=shape,
            i1=i1,
        )
        th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        th = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t0h, t1h: (t0h) * (t1h),
            th,
            ...,
            shape=shape,
            t0h=t0h,
            t1h=t1h,
        )
        tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t0h, t1l, t1h, t0l, th: (
                (((t0h) * (t1l)) + ((t1h) * (t0l)))
                + (_utils.mul_add_float64(xp, t0h, t1h, -(th)))
            ),
            tl,
            ...,
            shape=shape,
            t0h=t0h,
            t1l=t1l,
            t1h=t1h,
            t0l=t0l,
            th=th,
        )
        dx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dx = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, t: (
                (
                    (ax)
                    - (
                        (
                            xp.full(
                                shape,
                                0.00016922538588914904,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (t)
                    )
                )
                + (
                    (
                        xp.full(
                            shape,
                            1.0256140314162804e-14,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (t)
                )
            ),
            dx,
            ...,
            shape=shape,
            ax=ax,
            t=t,
        )
        dx2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dx2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, dx: (dx) * (dx),
            dx2,
            ...,
            shape=shape,
            dx=dx,
        )
        mx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        mx = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, dx: -(dx), mx, ..., shape=shape, dx=dx
        )
        pp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        pp = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, dx, dx2: (
                (dx)
                * (
                    (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (dx)
                            * (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                        )
                    )
                    + (
                        (dx2)
                        * (
                            (
                                xp.full(
                                    shape,
                                    0.1666666668218872,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (dx)
                                * (
                                    xp.full(
                                        shape,
                                        0.041666666640865824,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                )
            ),
            pp,
            ...,
            shape=shape,
            dx=dx,
            dx2=dx2,
        )
        rh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                > (xp.full(shape, 4617315517961601024, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            aix=aix,
        )
        cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full(
                            shape, 4630367062351886330, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_1_0):
                sp = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ie: _utils._view_uint64_as_float64(
                        xp,
                        xp.astype(
                            (
                                (xp.full(shape, 1021, dtype=xp.int64, device=device))
                                + (ie)
                            )
                            << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                    ),
                    sp,
                    ...,
                    shape=shape,
                    ie=ie,
                )
                rh = _utils._apply_where_with_out(
                    xp, cond_0_1_0, lambda shape, th: th, rh, ..., shape=shape, th=th
                )
                rl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, tl, th, pp: (tl) + ((th) * (pp)),
                    rl,
                    ...,
                    shape=shape,
                    tl=tl,
                    th=th,
                    pp=pp,
                )
                e_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                e_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, th: (
                        (xp.full(shape, 1.2e-19, dtype=xp.float64, device=device))
                        * (th)
                    ),
                    e_0,
                    ...,
                    shape=shape,
                    th=th,
                )
                lb_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                lb_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, rh, rl, e_0: (rh) + ((rl) - (e_0)),
                    lb_0,
                    ...,
                    shape=shape,
                    rh=rh,
                    rl=rl,
                    e_0=e_0,
                )
                ub_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ub_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, rh, rl, e_0: (rh) + ((rl) + (e_0)),
                    ub_0,
                    ...,
                    shape=shape,
                    rh=rh,
                    rl=rl,
                    e_0=e_0,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, lb_0, ub_0: _utils._cast_bool(xp, (lb_0) == (ub_0)),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    lb_0=lb_0,
                    ub_0=ub_0,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, lb_0, sp: (
                            ((lb_0) * (sp))
                            * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                        ),
                        out,
                        ...,
                        shape=shape,
                        lb_0=lb_0,
                        sp=sp,
                    )
                    r_return = _utils._apply_where_with_out(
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

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                l_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_tl = [tl]
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ax, t, th, tl, l_tl: as_exp_accurate(
                        xp, shape, device, ax, t, th, tl, l_tl
                    ),
                    impure_0,
                    ...,
                    shape=shape,
                    ax=ax,
                    t=t,
                    th=th,
                    tl=tl,
                    l_tl=l_tl,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, l_tl: l_tl[0],
                    tl,
                    ...,
                    shape=shape,
                    l_tl=l_tl,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0: impure_0,
                    th,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                e_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_tl = [tl]
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, th, tl, e_tl: fasttwosum(
                        xp, shape, device, th, tl, e_tl
                    ),
                    impure_0_1,
                    ...,
                    shape=shape,
                    th=th,
                    tl=tl,
                    e_tl=e_tl,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, e_tl: e_tl[0],
                    tl,
                    ...,
                    shape=shape,
                    e_tl=e_tl,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0_1: impure_0_1,
                    th,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                )
                ul: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ul = _utils._apply_where_with_out(
                    xp, cond_0_1_0, lambda shape, tl: tl, ul, ..., shape=shape, tl=tl
                )
                ml: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                    shape, dtype=xp.int64, device=device
                )
                ml = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ul: xp.astype(
                        (
                            (_utils._view_float64_as_uint64(xp, ul))
                            + (xp.full(shape, 8, dtype=xp.uint64, device=device))
                        )
                        & (xp.full(shape, 1048575, dtype=xp.uint64, device=device)),
                        xp.int64,
                    ),
                    ml,
                    ...,
                    shape=shape,
                    ul=ul,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, th, tl: (th) + (tl),
                    th,
                    ...,
                    shape=shape,
                    th=th,
                    tl=tl,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, th: (
                        (th) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                    ),
                    th,
                    ...,
                    shape=shape,
                    th=th,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, th, sp: (th) * (sp),
                    th,
                    ...,
                    shape=shape,
                    th=th,
                    sp=sp,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ml: _utils._cast_bool(
                        xp, (ml) <= (xp.full(shape, 16, dtype=xp.int64, device=device))
                    ),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    ml=ml,
                )
                if xp.any(cond_0_1_2_0_1):
                    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                        xp.zeros(shape, dtype=xp.float64, device=device)
                    )
                    impure_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, x, th: as_cosh_database(xp, shape, device, x, th),
                        impure_0_1_2,
                        ...,
                        shape=shape,
                        x=x,
                        th=th,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, impure_0_1_2: impure_0_1_2,
                        out,
                        ...,
                        shape=shape,
                        impure_0_1_2=impure_0_1_2,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp, cond_0_1_0, lambda shape, th: th, out, ..., shape=shape, th=th
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            q0h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            q0h = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, j0: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 77, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j0, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                q0h,
                ...,
                shape=shape,
                j0=j0,
            )
            q1h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            q1h = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, j1: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 205, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j1, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                q1h,
                ...,
                shape=shape,
                j1=j1,
            )
            qh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            qh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, q0h, q1h: (q0h) * (q1h),
                qh,
                ...,
                shape=shape,
                q0h=q0h,
                q1h=q1h,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, th, sp: (th) * (sp),
                th,
                ...,
                shape=shape,
                th=th,
                sp=sp,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, tl, sp: (tl) * (sp),
                tl,
                ...,
                shape=shape,
                tl=tl,
                sp=sp,
            )
            qh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, qh, sm: (qh) * (sm),
                qh,
                ...,
                shape=shape,
                qh=qh,
                sm=sm,
            )
            pm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            pm = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, mx, dx2: (
                    (mx)
                    * (
                        (
                            (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                            + (
                                (mx)
                                * (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            (dx2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        0.1666666668218872,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (mx)
                                    * (
                                        xp.full(
                                            shape,
                                            0.041666666640865824,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                pm,
                ...,
                shape=shape,
                mx=mx,
                dx2=dx2,
            )
            em: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            em = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, qh, pm: (qh) + ((qh) * (pm)),
                em,
                ...,
                shape=shape,
                qh=qh,
                pm=pm,
            )
            rh = _utils._apply_where_with_out(
                xp, cond_0_0_1_2_3, lambda shape, th: th, rh, ..., shape=shape, th=th
            )
            rl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, tl, em, th, pp: ((tl) + (em)) + ((th) * (pp)),
                rl,
                ...,
                shape=shape,
                tl=tl,
                em=em,
                th=th,
                pp=pp,
            )
            e_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, rh: (
                    (
                        xp.full(
                            shape,
                            1.2202568396382264e-19,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (rh)
                ),
                e_0_1,
                ...,
                shape=shape,
                rh=rh,
            )
            lb_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, rh, rl, e_0_1: (rh) + ((rl) - (e_0_1)),
                lb_0_1,
                ...,
                shape=shape,
                rh=rh,
                rl=rl,
                e_0_1=e_0_1,
            )
            ub_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, rh, rl, e_0_1: (rh) + ((rl) + (e_0_1)),
                ub_0_1,
                ...,
                shape=shape,
                rh=rh,
                rl=rl,
                e_0_1=e_0_1,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, lb_0_1, ub_0_1: _utils._cast_bool(
                    xp, (lb_0_1) == (ub_0_1)
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                lb_0_1=lb_0_1,
                ub_0_1=ub_0_1,
            )
            if xp.any(cond_0_1_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, lb_0_1: lb_0_1,
                    out,
                    ...,
                    shape=shape,
                    lb_0_1=lb_0_1,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            l_tl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_tl_0 = [tl]
            impure_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, ax, t, th, tl, l_tl_0: as_exp_accurate(
                    xp, shape, device, ax, t, th, tl, l_tl_0
                ),
                impure_0_1_2_3,
                ...,
                shape=shape,
                ax=ax,
                t=t,
                th=th,
                tl=tl,
                l_tl_0=l_tl_0,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, l_tl_0: l_tl_0[0],
                tl,
                ...,
                shape=shape,
                l_tl_0=l_tl_0,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                th,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full(
                            shape, 4629531531950843494, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                aix=aix,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2):
                rh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, th, qh: (th) + (qh),
                    rh,
                    ...,
                    shape=shape,
                    th=th,
                    qh=qh,
                )
                rl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, th, rh, qh, tl: (((th) - (rh)) + (qh)) + (tl),
                    rl,
                    ...,
                    shape=shape,
                    th=th,
                    rh=rh,
                    qh=qh,
                    tl=tl,
                )

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3):
                qh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, q0h, q1h: (q0h) * (q1h),
                    qh,
                    ...,
                    shape=shape,
                    q0h=q0h,
                    q1h=q1h,
                )
                q0l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                q0l = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, j0: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 77, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j0, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    q0l,
                    ...,
                    shape=shape,
                    j0=j0,
                )
                q1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                q1l = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, j1: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 205, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j1, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    q1l,
                    ...,
                    shape=shape,
                    j1=j1,
                )
                ql: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ql = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, q0h, q1l, q1h, q0l, qh: (
                        (((q0h) * (q1l)) + ((q1h) * (q0l)))
                        + (_utils.mul_add_float64(xp, q0h, q1h, -(qh)))
                    ),
                    ql,
                    ...,
                    shape=shape,
                    q0h=q0h,
                    q1l=q1l,
                    q1h=q1h,
                    q0l=q0l,
                    qh=qh,
                )
                qh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, qh, sm: (qh) * (sm),
                    qh,
                    ...,
                    shape=shape,
                    qh=qh,
                    sm=sm,
                )
                ql = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, ql, sm: (ql) * (sm),
                    ql,
                    ...,
                    shape=shape,
                    ql=ql,
                    sm=sm,
                )
                impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                l_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_ql = [ql]
                impure_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, ax, t, qh, ql, l_ql: as_exp_accurate(
                        xp, shape, device, -(ax), -(t), qh, ql, l_ql
                    ),
                    impure_0_1_2_3_4,
                    ...,
                    shape=shape,
                    ax=ax,
                    t=t,
                    qh=qh,
                    ql=ql,
                    l_ql=l_ql,
                )
                ql = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, l_ql: l_ql[0],
                    ql,
                    ...,
                    shape=shape,
                    l_ql=l_ql,
                )
                qh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                    qh,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4=impure_0_1_2_3_4,
                )
                rh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, th, qh: (th) + (qh),
                    rh,
                    ...,
                    shape=shape,
                    th=th,
                    qh=qh,
                )
                rl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, th, rh, qh, ql, tl: (
                        ((((th) - (rh)) + (qh)) + (ql)) + (tl)
                    ),
                    rl,
                    ...,
                    shape=shape,
                    th=th,
                    rh=rh,
                    qh=qh,
                    ql=ql,
                    tl=tl,
                )

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2_3_4,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3_4):
            q0h_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            q0h_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, j0: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 77, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j0, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                q0h_0,
                ...,
                shape=shape,
                j0=j0,
            )
            q0l_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            q0l_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, j0: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 77, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(j0, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                q0l_0,
                ...,
                shape=shape,
                j0=j0,
            )
            q1h_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            q1h_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, j1: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 205, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j1, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                q1h_0,
                ...,
                shape=shape,
                j1=j1,
            )
            q1l_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            q1l_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, j1: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 205, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(j1, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                q1l_0,
                ...,
                shape=shape,
                j1=j1,
            )
            qh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            qh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, q0h_0, q1h_0: (q0h_0) * (q1h_0),
                qh_0,
                ...,
                shape=shape,
                q0h_0=q0h_0,
                q1h_0=q1h_0,
            )
            ql_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ql_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, q0h_0, q1l_0, q1h_0, q0l_0, qh_0: (
                    (((q0h_0) * (q1l_0)) + ((q1h_0) * (q0l_0)))
                    + (_utils.mul_add_float64(xp, q0h_0, q1h_0, -(qh_0)))
                ),
                ql_0,
                ...,
                shape=shape,
                q0h_0=q0h_0,
                q1l_0=q1l_0,
                q1h_0=q1h_0,
                q0l_0=q0l_0,
                qh_0=qh_0,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, th, sp: (th) * (sp),
                th,
                ...,
                shape=shape,
                th=th,
                sp=sp,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, tl, sp: (tl) * (sp),
                tl,
                ...,
                shape=shape,
                tl=tl,
                sp=sp,
            )
            qh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, qh_0, sm: (qh_0) * (sm),
                qh_0,
                ...,
                shape=shape,
                qh_0=qh_0,
                sm=sm,
            )
            ql_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ql_0, sm: (ql_0) * (sm),
                ql_0,
                ...,
                shape=shape,
                ql_0=ql_0,
                sm=sm,
            )
            pm_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            pm_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, mx, dx2: (
                    (mx)
                    * (
                        (
                            (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                            + (
                                (mx)
                                * (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            (dx2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        0.1666666668218872,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (mx)
                                    * (
                                        xp.full(
                                            shape,
                                            0.041666666640865824,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                pm_0,
                ...,
                shape=shape,
                mx=mx,
                dx2=dx2,
            )
            fph: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fph = _utils._apply_where_with_out(
                xp, cond_0_0_1_2_3_4, lambda shape, th: th, fph, ..., shape=shape, th=th
            )
            fpl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fpl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, tl, th, pp: (tl) + ((th) * (pp)),
                fpl,
                ...,
                shape=shape,
                tl=tl,
                th=th,
                pp=pp,
            )
            fmh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fmh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, qh_0: qh_0,
                fmh,
                ...,
                shape=shape,
                qh_0=qh_0,
            )
            fml: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fml = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ql_0, qh_0, pm_0: (ql_0) + ((qh_0) * (pm_0)),
                fml,
                ...,
                shape=shape,
                ql_0=ql_0,
                qh_0=qh_0,
                pm_0=pm_0,
            )
            rh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, fph, fmh: (fph) + (fmh),
                rh,
                ...,
                shape=shape,
                fph=fph,
                fmh=fmh,
            )
            rl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, fph, rh, fmh, fml, fpl: (
                    ((((fph) - (rh)) + (fmh)) + (fml)) + (fpl)
                ),
                rl,
                ...,
                shape=shape,
                fph=fph,
                rh=rh,
                fmh=fmh,
                fml=fml,
                fpl=fpl,
            )
            e_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, rh: (
                    (
                        xp.full(
                            shape,
                            3.800001559619605e-19,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (rh)
                ),
                e_0_1_2,
                ...,
                shape=shape,
                rh=rh,
            )
            lb_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, rh, rl, e_0_1_2: (rh) + ((rl) - (e_0_1_2)),
                lb_0_1_2,
                ...,
                shape=shape,
                rh=rh,
                rl=rl,
                e_0_1_2=e_0_1_2,
            )
            ub_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, rh, rl, e_0_1_2: (rh) + ((rl) + (e_0_1_2)),
                ub_0_1_2,
                ...,
                shape=shape,
                rh=rh,
                rl=rl,
                e_0_1_2=e_0_1_2,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, lb_0_1_2, ub_0_1_2: _utils._cast_bool(
                    xp, (lb_0_1_2) == (ub_0_1_2)
                ),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                lb_0_1_2=lb_0_1_2,
                ub_0_1_2=ub_0_1_2,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, lb_0_1_2: lb_0_1_2,
                    out,
                    ...,
                    shape=shape,
                    lb_0_1_2=lb_0_1_2,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            l_tl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_tl_0_1 = [tl]
            impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ax, t, th, tl, l_tl_0_1: as_exp_accurate(
                    xp, shape, device, ax, t, th, tl, l_tl_0_1
                ),
                impure_0_1_2_3_4_5,
                ...,
                shape=shape,
                ax=ax,
                t=t,
                th=th,
                tl=tl,
                l_tl_0_1=l_tl_0_1,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, l_tl_0_1: l_tl_0_1[0],
                tl,
                ...,
                shape=shape,
                l_tl_0_1=l_tl_0_1,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
                th,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
            )
            impure_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            l_ql_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_ql_0 = [ql_0]
            impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ax, t, qh_0, ql_0, l_ql_0: as_exp_accurate(
                    xp, shape, device, -(ax), -(t), qh_0, ql_0, l_ql_0
                ),
                impure_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                ax=ax,
                t=t,
                qh_0=qh_0,
                ql_0=ql_0,
                l_ql_0=l_ql_0,
            )
            ql_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, l_ql_0: l_ql_0[0],
                ql_0,
                ...,
                shape=shape,
                l_ql_0=l_ql_0,
            )
            qh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
                qh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
            )
            rh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, th, qh_0: (th) + (qh_0),
                rh,
                ...,
                shape=shape,
                th=th,
                qh_0=qh_0,
            )
            rl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, th, rh, qh_0, ql_0, tl: (
                    ((((th) - (rh)) + (qh_0)) + (ql_0)) + (tl)
                ),
                rl,
                ...,
                shape=shape,
                th=th,
                rh=rh,
                qh_0=qh_0,
                ql_0=ql_0,
                tl=tl,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        e_rl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_rl = [rl]
        impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rh, rl, e_rl: fasttwosum(xp, shape, device, rh, rl, e_rl),
            impure_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            rh=rh,
            rl=rl,
            e_rl=e_rl,
        )
        rl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_rl: e_rl[0],
            rl,
            ...,
            shape=shape,
            e_rl=e_rl,
        )
        rh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
            rh,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
        )
        ul_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ul_0 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, rl: rl, ul_0, ..., shape=shape, rl=rl
        )
        ml_0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        ml_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ul_0: xp.astype(
                (
                    (_utils._view_float64_as_uint64(xp, ul_0))
                    + (xp.full(shape, 8, dtype=xp.uint64, device=device))
                )
                & (xp.full(shape, 1048575, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            ml_0,
            ...,
            shape=shape,
            ul_0=ul_0,
        )
        rh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rh, rl: (rh) + (rl),
            rh,
            ...,
            shape=shape,
            rh=rh,
            rl=rl,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ml_0: _utils._cast_bool(
                xp, (ml_0) <= (xp.full(shape, 16, dtype=xp.int64, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ml_0=ml_0,
        )
        if xp.any(cond_0_1_2_3):
            impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x, rh: as_cosh_database(xp, shape, device, x, rh),
                impure_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                x=x,
                rh=rh,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, rh: rh, out, ..., shape=shape, rh=rh
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
