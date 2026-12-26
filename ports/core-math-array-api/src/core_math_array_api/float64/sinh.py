# Correctly rounded hyperbolic sine for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/sinh/sinh.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[425]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 7.180385960686095e-29, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), -1.523885870582321e-28, dtype=xp.float64, device=device),
            xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
            xp.full((), 9.213309146126262e-18, dtype=xp.float64, device=device),
            xp.full((), 0.16666666666666666, dtype=xp.float64, device=device),
            xp.full((), 9.251858538542912e-18, dtype=xp.float64, device=device),
            xp.full((), 0.008333333333333333, dtype=xp.float64, device=device),
            xp.full((), 1.1564823185149052e-19, dtype=xp.float64, device=device),
            xp.full((), 0.0001984126984126984, dtype=xp.float64, device=device),
            xp.full((), 1.720553633109976e-22, dtype=xp.float64, device=device),
            xp.full((), 2.7557319223985893e-6, dtype=xp.float64, device=device),
            xp.full((), -1.8069132505534607e-22, dtype=xp.float64, device=device),
            xp.full((), 2.5052108385441396e-8, dtype=xp.float64, device=device),
            xp.full((), -7.738469464826113e-25, dtype=xp.float64, device=device),
            xp.full((), 0.30299001755646715, dtype=xp.float64, device=device),
            xp.full((), 0.3076472398520004, dtype=xp.float64, device=device),
            xp.full((), -2.1377822382698318e-32, dtype=xp.float64, device=device),
            xp.full((), 0.31388071487577524, dtype=xp.float64, device=device),
            xp.full((), 0.3190601423468649, dtype=xp.float64, device=device),
            xp.full((), -1.3877787807814457e-17, dtype=xp.float64, device=device),
            xp.full((), 0.34514152056570635, dtype=xp.float64, device=device),
            xp.full((), 0.35203481330285225, dtype=xp.float64, device=device),
            xp.full((), 6.2592723192585165e-34, dtype=xp.float64, device=device),
            xp.full((), 0.4201333991401245, dtype=xp.float64, device=device),
            xp.full((), 0.43260271067188394, dtype=xp.float64, device=device),
            xp.full((), -2.465190328815662e-32, dtype=xp.float64, device=device),
            xp.full((), 0.4296251699028713, dtype=xp.float64, device=device),
            xp.full((), 0.4429642251623777, dtype=xp.float64, device=device),
            xp.full((), -4.930380657631324e-32, dtype=xp.float64, device=device),
            xp.full((), 0.45947351342208725, dtype=xp.float64, device=device),
            xp.full((), 0.47581205771350993, dtype=xp.float64, device=device),
            xp.full((), -1.7333369499485123e-33, dtype=xp.float64, device=device),
            xp.full((), 0.4775966244944248, dtype=xp.float64, device=device),
            xp.full((), 0.49596134150989307, dtype=xp.float64, device=device),
            xp.full((), -6.066679324819793e-33, dtype=xp.float64, device=device),
            xp.full((), 0.8202857465751042, dtype=xp.float64, device=device),
            xp.full((), 0.9154214485698429, dtype=xp.float64, device=device),
            xp.full((), 1.1555579666323415e-32, dtype=xp.float64, device=device),
            xp.full((), 0.8324843825057703, dtype=xp.float64, device=device),
            xp.full((), 0.9320279933884077, dtype=xp.float64, device=device),
            xp.full((), 1.8970409952214273e-32, dtype=xp.float64, device=device),
            xp.full((), 0.8773838938338423, dtype=xp.float64, device=device),
            xp.full((), 0.9943656656548412, dtype=xp.float64, device=device),
            xp.full((), 3.5629703971163863e-32, dtype=xp.float64, device=device),
            xp.full((), 1.185016339536633, dtype=xp.float64, device=device),
            xp.full((), 1.4824995398105343, dtype=xp.float64, device=device),
            xp.full((), -5.700752635386218e-32, dtype=xp.float64, device=device),
            xp.full((), 1.2499400805943286, dtype=xp.float64, device=device),
            xp.full((), 1.601805929940096, dtype=xp.float64, device=device),
            xp.full((), 1.0785207688568521e-32, dtype=xp.float64, device=device),
            xp.full((), 1.26938426471358, dtype=xp.float64, device=device),
            xp.full((), 1.638828050846657, dtype=xp.float64, device=device),
            xp.full((), -9.860761315262648e-32, dtype=xp.float64, device=device),
            xp.full((), 1.4503004414888254, dtype=xp.float64, device=device),
            xp.full((), 2.01494785001618, dtype=xp.float64, device=device),
            xp.full((), 1.9721522630525295e-31, dtype=xp.float64, device=device),
            xp.full((), 1.714397862380115, dtype=xp.float64, device=device),
            xp.full((), 2.6866292599310433, dtype=xp.float64, device=device),
            xp.full((), -1.9721522630525295e-31, dtype=xp.float64, device=device),
            xp.full((), 1.8606010575067835, dtype=xp.float64, device=device),
            xp.full((), 3.1360099384712994, dtype=xp.float64, device=device),
            xp.full((), 8.743721947518051e-32, dtype=xp.float64, device=device),
            xp.full((), 1.9656974021850588, dtype=xp.float64, device=device),
            xp.full((), 3.499916026812682, dtype=xp.float64, device=device),
            xp.full((), 8.088905766426391e-32, dtype=xp.float64, device=device),
            xp.full((), 2.4011654868547234, dtype=xp.float64, device=device),
            xp.full((), 5.47270947657074, dtype=xp.float64, device=device),
            xp.full((), 3.13541394946242e-31, dtype=xp.float64, device=device),
            xp.full((), 2.6925353234887788, dtype=xp.float64, device=device),
            xp.full((), 7.350681906936157, dtype=xp.float64, device=device),
            xp.full((), 1.9721522630525295e-31, dtype=xp.float64, device=device),
            xp.full((), 3.0940598027467026, dtype=xp.float64, device=device),
            xp.full((), 11.010582167899472, dtype=xp.float64, device=device),
            xp.full((), -3.4358590207868288e-31, dtype=xp.float64, device=device),
            xp.full((), 3.4705864249662364, dtype=xp.float64, device=device),
            xp.full((), 16.062247485775032, dtype=xp.float64, device=device),
            xp.full((), 1.0877652325899108e-30, dtype=xp.float64, device=device),
            xp.full((), 8.315635076388645, dtype=xp.float64, device=device),
            xp.full((), 2043.6400519132815, dtype=xp.float64, device=device),
            xp.full((), 3.2343297114061484e-29, dtype=xp.float64, device=device),
            xp.full((), 9.960078282661085, dtype=xp.float64, device=device),
            xp.full((), 10582.226207531126, dtype=xp.float64, device=device),
            xp.full((), 8.077935669463161e-28, dtype=xp.float64, device=device),
            xp.full((), 10.114268934199528, dtype=xp.float64, device=device),
            xp.full((), 12346.424080601417, dtype=xp.float64, device=device),
            xp.full((), -8.077935669463161e-28, dtype=xp.float64, device=device),
            xp.full((), 17.388333161299133, dtype=xp.float64, device=device),
            xp.full((), 17808492.010525286, dtype=xp.float64, device=device),
            xp.full((), -6.462348535570529e-25, dtype=xp.float64, device=device),
            xp.full((), 18.05532709027637, dtype=xp.float64, device=device),
            xp.full((), 34697559.45436618, dtype=xp.float64, device=device),
            xp.full((), 2.6560252481194873e-24, dtype=xp.float64, device=device),
            xp.full((), 25.165468674093525, dtype=xp.float64, device=device),
            xp.full((), 42480946450.22329, dtype=xp.float64, device=device),
            xp.full((), 6.776263578034403e-21, dtype=xp.float64, device=device),
            xp.full((), 26.11839399977529, dtype=xp.float64, device=device),
            xp.full((), 110165191726.13094, dtype=xp.float64, device=device),
            xp.full((), -1.4690727678941772e-21, dtype=xp.float64, device=device),
            xp.full((), 28.033688490833303, dtype=xp.float64, device=device),
            xp.full((), 747904632603.6691, dtype=xp.float64, device=device),
            xp.full((), 2.117582368135751e-21, dtype=xp.float64, device=device),
            xp.full((), 30.26039953391218, dtype=xp.float64, device=device),
            xp.full((), 6932574447934.166, dtype=xp.float64, device=device),
            xp.full((), 3.091670257478196e-19, dtype=xp.float64, device=device),
            xp.full((), 32.607090268654645, dtype=xp.float64, device=device),
            xp.full((), 72451833254484.55, dtype=xp.float64, device=device),
            xp.full((), 7.331917191433224e-18, dtype=xp.float64, device=device),
            xp.full((), 36.21680092007135, dtype=xp.float64, device=device),
            xp.full((), 2677483456477309.5, dtype=xp.float64, device=device),
            xp.full((), 2.2941717969793274e-16, dtype=xp.float64, device=device),
            xp.full((), 39.248194185756915, dtype=xp.float64, device=device),
            xp.full((), 5.549376156977022e16, dtype=xp.float64, device=device),
            xp.full((), 1.2698175844150228e-15, dtype=xp.float64, device=device),
            xp.full((), 39.567072919844186, dtype=xp.float64, device=device),
            xp.full((), 7.633635844414822e16, dtype=xp.float64, device=device),
            xp.full((), -2.0539125955565396e-15, dtype=xp.float64, device=device),
            xp.full((), 60.06174039698168, dtype=xp.float64, device=device),
            xp.full((), 6.073687348575258e25, dtype=xp.float64, device=device),
            xp.full((), 5.960464477539063e-8, dtype=xp.float64, device=device),
            xp.full((), 62.89131983565637, dtype=xp.float64, device=device),
            xp.full((), 1.028781553530319e27, dtype=xp.float64, device=device),
            xp.full((), -3.0517578125e-5, dtype=xp.float64, device=device),
            xp.full((), 89.11403663154066, dtype=xp.float64, device=device),
            xp.full((), 2.5159637154374956e38, dtype=xp.float64, device=device),
            xp.full((), -1081344.0, dtype=xp.float64, device=device),
            xp.full((), 94.5946582241399, dtype=xp.float64, device=device),
            xp.full((), 6.038208269509039e40, dtype=xp.float64, device=device),
            xp.full((), 905969664.0, dtype=xp.float64, device=device),
            xp.full((), 143.5266815223847, dtype=xp.float64, device=device),
            xp.full((), 1.0760087311882896e62, dtype=xp.float64, device=device),
            xp.full((), 6.833429016855299e30, dtype=xp.float64, device=device),
            xp.full((), 170.40063412375622, dtype=xp.float64, device=device),
            xp.full((), 5.046904851182803e73, dtype=xp.float64, device=device),
            xp.full((), 4.900066083661514e40, dtype=xp.float64, device=device),
            xp.full((), 170.71172754077605, dtype=xp.float64, device=device),
            xp.full((), 6.888604824123322e73, dtype=xp.float64, device=device),
            xp.full((), 2.809371221299268e42, dtype=xp.float64, device=device),
            xp.full((), 188.63649973560388, dtype=xp.float64, device=device),
            xp.full((), 4.1952797428635125e81, dtype=xp.float64, device=device),
            xp.full((), -1.8487995712235922e50, dtype=xp.float64, device=device),
            xp.full((), 301.663664262519, dtype=xp.float64, device=device),
            xp.full((), 5.126663166814058e130, dtype=xp.float64, device=device),
            xp.full((), 1.1363451031099242e99, dtype=xp.float64, device=device),
            xp.full((), 340.8075257062713, dtype=xp.float64, device=device),
            xp.full((), 5.126226715920517e147, dtype=xp.float64, device=device),
            xp.full((), -1.785403405774125e116, dtype=xp.float64, device=device),
            xp.full((), 414.48199762232366, dtype=xp.float64, device=device),
            xp.full((), 5.084103930744147e179, dtype=xp.float64, device=device),
            xp.full((), 2.557336412418861e148, dtype=xp.float64, device=device),
            xp.full((), 455.12664958584196, dtype=xp.float64, device=device),
            xp.full((), 2.2801451094916737e197, dtype=xp.float64, device=device),
            xp.full((), -1.3532732693985935e165, dtype=xp.float64, device=device),
            xp.full((), 470.2797657541442, dtype=xp.float64, device=device),
            xp.full((), 8.687148032216733e203, dtype=xp.float64, device=device),
            xp.full((), -1.2076679759428932e171, dtype=xp.float64, device=device),
            xp.full((), 491.59797410203873, dtype=xp.float64, device=device),
            xp.full((), 1.5749162775397027e213, dtype=xp.float64, device=device),
            xp.full((), -3.3455469274103006e181, dtype=xp.float64, device=device),
            xp.full((), 535.5022871124662, dtype=xp.float64, device=device),
            xp.full((), 1.839324449670326e232, dtype=xp.float64, device=device),
            xp.full((), 4.0903762017695584e200, dtype=xp.float64, device=device),
            xp.full((), 589.8601769026294, dtype=xp.float64, device=device),
            xp.full((), 7.447147019077431e255, dtype=xp.float64, device=device),
            xp.full((), -2.4652512253939255e224, dtype=xp.float64, device=device),
            xp.full((), 661.0515291649695, dtype=xp.float64, device=device),
            xp.full((), 6.165969531701819e286, dtype=xp.float64, device=device),
            xp.full((), -2.2067993803420066e255, dtype=xp.float64, device=device),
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
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (xh) * (ch)
    l[0] = ((utils.mul_add_float64(xp, xh, ch, -(h))) + ((xh) * (cl))) + ((xl) * (ch))
    out = h
    return out
    return out


def mulddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    ch = xp.asarray(ch, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (xh) * (ch)
    l[0] = (utils.mul_add_float64(xp, xh, ch, -(h))) + ((xl) * (ch))
    out = h
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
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
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_cl = [cl]
    tmp = fasttwosum(
        xp,
        device,
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full((), 2, dtype=xp.uint64, device=device))
            ),
        ),
        l[0],
        e_cl,
    )
    cl = e_cl[0]
    ch = tmp
    cl = (cl) + (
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
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        (), dtype=xp.bool, device=device
    )
    r_break = xp.full((), False, dtype=xp.bool, device=device)
    while True:
        tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0 = (i := i - 1)
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (tmp_0) < (xp.full((), 0, dtype=xp.int32, device=device))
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

        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_cl = [cl]
        tmp_0_1 = muldd(xp, device, xh, xl, ch, cl, l_cl)
        cl = l_cl[0]
        ch = tmp_0_1
        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
        e_e = [e]
        tmp_0_1_2 = fasttwosum(
            xp,
            device,
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c)
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                ),
            ),
            ch,
            e_e,
        )
        e = e_e[0]
        ch = tmp_0_1_2
        cl = (
            (cl)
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
        ) + (e)
        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_exp_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    t: utils.ShapedArray[Shape, Device, utils.float64],
    th: utils.ShapedArray[Shape, Device, utils.float64],
    tl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    t = xp.asarray(t, copy=True)
    th = xp.asarray(th, copy=True)
    tl = xp.asarray(tl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dx = (x) - (
        (xp.full((), 0.00016922538588914904, dtype=xp.float64, device=device)) * (t)
    )
    dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxl = (xp.full((), 1.0256140314162804e-14, dtype=xp.float64, device=device)) * (t)
    dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    dxll = (
        (xp.full((), 3.2042720746546034e-31, dtype=xp.float64, device=device)) * (t)
    ) + (
        utils.mul_add_float64(
            xp,
            xp.full((), 1.0256140314162804e-14, dtype=xp.float64, device=device),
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
    fl = (dxh) * (
        (xp.full((), 0.041666666666666664, dtype=xp.float64, device=device))
        + (
            (dxh)
            * (
                (xp.full((), 0.008333333338507347, dtype=xp.float64, device=device))
                + (
                    (dxh)
                    * (
                        xp.full(
                            (), 0.0013888888882434365, dtype=xp.float64, device=device
                        )
                    )
                )
            )
        )
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl = [fl]
    tmp = polydd(
        xp,
        device,
        dxh,
        dxl,
        xp.full((), 3, dtype=xp.int32, device=device),
        xp.full((), 0, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = tmp
    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl_0 = [fl]
    tmp_0 = muldd(xp, device, dxh, dxl, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = tmp_0
    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl_0_1 = [fl]
    tmp_0_1 = muldd(xp, device, th, tl, fh, fl, l_fl_0_1)
    fl = l_fl_0_1[0]
    fh = tmp_0_1
    zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zh = (th) + (fh)
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zl = ((th) - (zh)) + (fh)
    uh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    uh = (zh) + (tl)
    ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ul = (((zh) - (uh)) + (tl)) + (zl)
    vh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    vh = (uh) + (fl)
    vl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    vl = (((uh) - (vh)) + (fl)) + (ul)
    l[0] = vl
    out = vh
    return out
    return out


def as_sinh_zero[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2l = utils.mul_add_float64(xp, x, x, -(x2))
    y2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    y2 = (x2) * (
        (xp.full((), 1.6059043837926057e-10, dtype=xp.float64, device=device))
        + (
            (x2)
            * (
                (xp.full((), 7.647161643548583e-13, dtype=xp.float64, device=device))
                + (
                    (x2)
                    * (
                        xp.full(
                            (), 2.8135131492069468e-15, dtype=xp.float64, device=device
                        )
                    )
                )
            )
        )
    )
    y1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_y2: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_y2 = [y2]
    tmp = polydd(
        xp,
        device,
        x2,
        x2l,
        xp.full((), 5, dtype=xp.int32, device=device),
        xp.full((), 6, dtype=xp.uint64, device=device),
        l_y2,
    )
    y2 = l_y2[0]
    y1 = tmp
    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_y2_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_y2_0 = [y2]
    tmp_0 = mulddd(xp, device, y1, y2, x, l_y2_0)
    y2 = l_y2_0[0]
    y1 = tmp_0
    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_y2_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_y2_0_1 = [y2]
    tmp_0_1 = muldd(xp, device, y1, y2, x2, x2l, l_y2_0_1)
    y2 = l_y2_0_1[0]
    y1 = tmp_0_1
    y0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e_y1: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_y1 = [y1]
    tmp_0_1_2 = fasttwosum(xp, device, x, y1, e_y1)
    y1 = e_y1[0]
    y0 = tmp_0_1_2
    tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e_y2: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_y2 = [y2]
    tmp_0_1_2_3 = fasttwosum(xp, device, y1, y2, e_y2)
    y2 = e_y2[0]
    y1 = tmp_0_1_2_3
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = y1
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp,
        (
            (utils._view_float64_as_uint64(xp, t))
            & (xp.full((), 1048575, dtype=xp.uint64, device=device))
        )
        == (xp.full((), 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond):
        w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        w = utils._apply_where_with_out(xp, cond, lambda y2: y2, w, ..., y2=y2)
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda w, t: utils._cast_bool(
                xp,
                (
                    (
                        (utils._view_float64_as_uint64(xp, w))
                        ^ (utils._view_float64_as_uint64(xp, t))
                    )
                    >> (xp.full((), 63, dtype=xp.uint64, device=device))
                )
                != (xp.full((), 0, dtype=xp.uint64, device=device)),
            ),
            cond_0,
            ...,
            w=w,
            t=t,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp, cond, lambda cond_0: cond_0, cond_0_1, ..., cond_0=cond_0
        )
        if xp.any(cond_0_1):
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda t: utils._view_uint64_as_float64(
                    xp,
                    (utils._view_float64_as_uint64(xp, t))
                    - (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                t,
                ...,
                t=t,
            )

        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp, cond, lambda cond_0: ~(cond_0), cond_0_1_2, ..., cond_0=cond_0
        )
        if xp.any(cond_0_1_2):
            t = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda t: utils._view_uint64_as_float64(
                    xp,
                    (utils._view_float64_as_uint64(xp, t))
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                t,
                ...,
                t=t,
            )

        y1 = utils._apply_where_with_out(xp, cond, lambda t: t, y1, ..., t=t)

    out = (y0) + (y1)
    return out
    return out


def as_sinh_database[Shape: tuple[int, ...], Device: utils.Device](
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
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    a = xp.full((), 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    b = xp.full((), 50, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    m = xp.full((), 25, dtype=xp.int32, device=device)
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        (), dtype=xp.bool, device=device
    )
    r_break = xp.full((), False, dtype=xp.bool, device=device)
    while True:
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(xp, (a) > (b))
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

        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._cast_bool(
            xp,
            (
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full((), 16, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(m, xp.uint64))
                        * (xp.full((), 3, dtype=xp.uint64, device=device))
                    ),
                )
            )
            < (ax),
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = cond_0
        if xp.any(cond_0_1):
            a = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda m: (m) + (xp.full((), 1, dtype=xp.int32, device=device)),
                a,
                ...,
                m=m,
            )

        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_0 = ~(cond_0_1)
        if xp.any(cond_0_0):
            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda m, ax: utils._cast_bool(
                    xp,
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full((), 16, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(m, xp.uint64))
                                * (xp.full((), 3, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                    == (ax),
                ),
                cond_0_0_0,
                ...,
                m=m,
                ax=ax,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda cond_0_0_0: cond_0_0_0,
                cond_0_1_0,
                ...,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0):
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda x, m: (
                        (
                            (
                                xp.copysign(
                                    xp.full((), 1.0, dtype=xp.float64, device=device), x
                                )
                            )
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        (
                                            xp.full(
                                                (), 16, dtype=xp.uint64, device=device
                                            )
                                        )
                                        + (
                                            (xp.astype(m, xp.uint64))
                                            * (
                                                xp.full(
                                                    (),
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                                )
                            )
                        )
                        + (
                            (
                                xp.copysign(
                                    xp.full((), 1.0, dtype=xp.float64, device=device), x
                                )
                            )
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        (
                                            xp.full(
                                                (), 16, dtype=xp.uint64, device=device
                                            )
                                        )
                                        + (
                                            (xp.astype(m, xp.uint64))
                                            * (
                                                xp.full(
                                                    (),
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (xp.full((), 2, dtype=xp.uint64, device=device)),
                                )
                            )
                        )
                    ),
                    f,
                    ...,
                    x=x,
                    m=m,
                )
                r_break = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                )
                if xp.all(r_break):
                    break

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp, cond_0_0, lambda r_break: ~(r_break), cond_0_0, ..., r_break=r_break
            )
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_2,
                ...,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_2):
                b = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda m: (m) - (xp.full((), 1, dtype=xp.int32, device=device)),
                    b,
                    ...,
                    m=m,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp, cond_0_0, lambda r_break: ~(r_break), cond_0_0, ..., r_break=r_break
            )

        m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
        if xp.all(r_break):
            break

    out = f
    return out
    return out


def sinh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded hyperbolic sine for binary64 values."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = sinh_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def sinh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    v0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v0 = utils.mul_add_float64(
        xp,
        ax,
        xp.full((), 5909.278887481194, dtype=xp.float64, device=device),
        xp.full((), 100663296.5, dtype=xp.float64, device=device),
    )
    jt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    jt = v0
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    v = v0
    v = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, v))
        & (xp.full((), 18446744073642442752, dtype=xp.uint64, device=device)),
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = (v) - (xp.full((), 100663296.0, dtype=xp.float64, device=device))
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = ax
    aix: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    aix = utils._view_float64_as_uint64(xp, ix)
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
                < (xp.full((), 4598175219545276416, dtype=xp.uint64, device=device)),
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
                    < (
                        xp.full((), 4492080543488425719, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda x: utils.mul_add_float64(
                        xp,
                        x,
                        xp.full(
                            (), 2.7755575615628914e-17, dtype=xp.float64, device=device
                        ),
                        x,
                    ),
                    out,
                    ...,
                    x=x,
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
            x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            x2 = utils._apply_where_with_out(
                xp, cond_0_1, lambda x: (x) * (x), x2, ..., x=x
            )
            x3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            x3 = utils._apply_where_with_out(
                xp, cond_0_1, lambda x2, x: (x2) * (x), x3, ..., x2=x2, x=x
            )
            x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            x4 = utils._apply_where_with_out(
                xp, cond_0_1, lambda x2: (x2) * (x2), x4, ..., x2=x2
            )
            p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            p = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda x3, x2, x4: (
                    (x3)
                    * (
                        (
                            (
                                xp.full(
                                    (),
                                    0.16666666666666666,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        (),
                                        0.008333333333335132,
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
                                            (),
                                            0.00019841269832592963,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (x2)
                                        * (
                                            xp.full(
                                                (),
                                                2.7557330544555877e-6,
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
                                            (),
                                            2.5059397415904265e-8,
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
                x3=x3,
                x2=x2,
                x4=x4,
            )
            e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda x3: (
                    (x3)
                    * (
                        xp.full(
                            (), 1.942890293094024e-16, dtype=xp.float64, device=device
                        )
                    )
                ),
                e,
                ...,
                x3=x3,
            )
            lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            lb = utils._apply_where_with_out(
                xp, cond_0_1, lambda x, p, e: (x) + ((p) - (e)), lb, ..., x=x, p=p, e=e
            )
            ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ub = utils._apply_where_with_out(
                xp, cond_0_1, lambda x, p, e: (x) + ((p) + (e)), ub, ..., x=x, p=p, e=e
            )
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                cond_0_1_2_3,
                ...,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda lb: lb, out, ..., lb=lb
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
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
            tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp = utils._apply_where_with_out(
                xp, cond_0_1, lambda x: as_sinh_zero(xp, device, x), tmp, ..., x=x
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda tmp: tmp, out, ..., tmp=tmp
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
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
            lambda aix: utils._cast_bool(
                xp,
                (aix)
                > (xp.full((), 4649460627574225021, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_0,
            ...,
            aix=aix,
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
                    (aix)
                    >= (
                        xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2_3_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2_3_0):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0, lambda x: (x) + (x), out, ..., x=x
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0,
                    ...,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda x: (
                    (
                        xp.copysign(
                            xp.full(
                                (),
                                8.98846567431158e307,
                                dtype=xp.float64,
                                device=device,
                            ),
                            x,
                        )
                    )
                    * (xp.full((), 2.0, dtype=xp.float64, device=device))
                ),
                out,
                ...,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        il: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        il = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jt: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, jt))
                    << (xp.full((), 14, dtype=xp.uint64, device=device))
                )
                >> (xp.full((), 40, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            il,
            ...,
            jt=jt,
        )
        jl: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jl = utils._apply_where_with_out(xp, cond_0, lambda il: -(il), jl, ..., il=il)
        i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda il: (il) & (xp.full((), 63, dtype=xp.int64, device=device)),
            i1,
            ...,
            il=il,
        )
        i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        i0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda il: (
                ((il) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            il=il,
        )
        ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ie = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda il: (il) >> (xp.full((), 12, dtype=xp.int64, device=device)),
            ie,
            ...,
            il=il,
        )
        j1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jl: (jl) & (xp.full((), 63, dtype=xp.int64, device=device)),
            j1,
            ...,
            jl=jl,
        )
        j0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        j0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jl: (
                ((jl) >> (xp.full((), 6, dtype=xp.int64, device=device)))
                & (xp.full((), 63, dtype=xp.int64, device=device))
            ),
            j0,
            ...,
            jl=jl,
        )
        je: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        je = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jl: (jl) >> (xp.full((), 12, dtype=xp.int64, device=device)),
            je,
            ...,
            jl=jl,
        )
        sp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sp = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ie: utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full((), 1022, dtype=xp.int64, device=device)) + (ie),
                        xp.uint64,
                    )
                )
                << (xp.full((), 52, dtype=xp.uint64, device=device)),
            ),
            sp,
            ...,
            ie=ie,
        )
        sm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sm = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda je: utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full((), 1022, dtype=xp.int64, device=device)) + (je),
                        xp.uint64,
                    )
                )
                << (xp.full((), 52, dtype=xp.uint64, device=device)),
            ),
            sm,
            ...,
            je=je,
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
                    (xp.full((), 169, dtype=xp.uint64, device=device))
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
                (xp.full((), 169, dtype=xp.uint64, device=device))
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
                    (xp.full((), 297, dtype=xp.uint64, device=device))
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
                (xp.full((), 297, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                ),
            ),
            t1l,
            ...,
            i1=i1,
        )
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        th = utils._apply_where_with_out(
            xp, cond_0, lambda t0h, t1h: (t0h) * (t1h), th, ..., t0h=t0h, t1h=t1h
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda t0h, t1l, t1h, t0l, th: (
                (((t0h) * (t1l)) + ((t1h) * (t0l)))
                + (utils.mul_add_float64(xp, t0h, t1h, -(th)))
            ),
            tl,
            ...,
            t0h=t0h,
            t1l=t1l,
            t1h=t1h,
            t0l=t0l,
            th=th,
        )
        dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ax, t: (
                (
                    (ax)
                    - (
                        (
                            xp.full(
                                (),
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
                            (), 1.0256140314162804e-14, dtype=xp.float64, device=device
                        )
                    )
                    * (t)
                )
            ),
            dx,
            ...,
            ax=ax,
            t=t,
        )
        dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        dx2 = utils._apply_where_with_out(
            xp, cond_0, lambda dx: (dx) * (dx), dx2, ..., dx=dx
        )
        mx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        mx = utils._apply_where_with_out(xp, cond_0, lambda dx: -(dx), mx, ..., dx=dx)
        pp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        pp = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda dx, dx2: (
                (dx)
                * (
                    (
                        (xp.full((), 1.0, dtype=xp.float64, device=device))
                        + ((dx) * (xp.full((), 0.5, dtype=xp.float64, device=device)))
                    )
                    + (
                        (dx2)
                        * (
                            (
                                xp.full(
                                    (),
                                    0.1666666668218872,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (dx)
                                * (
                                    xp.full(
                                        (),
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
            dx=dx,
            dx2=dx2,
        )
        rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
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
                > (xp.full((), 4617315517961601024, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_0_1,
            ...,
            aix=aix,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_1_2_3_0_1: cond_0_1_2_3_0_1,
            cond,
            ...,
            cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
        )
        if xp.any(cond):
            cond_0_1_2_3_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full((), 4630367062351886330, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2_3_0_0,
                ...,
                aix=aix,
            )
            if xp.any(cond_0_1_2_3_0_0):
                sp = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda ie: utils._view_uint64_as_float64(
                        xp,
                        xp.astype(
                            ((xp.full((), 1021, dtype=xp.int64, device=device)) + (ie))
                            << (xp.full((), 52, dtype=xp.int64, device=device)),
                            xp.uint64,
                        ),
                    ),
                    sp,
                    ...,
                    ie=ie,
                )
                rh = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0_0, lambda th: th, rh, ..., th=th
                )
                rl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda tl, th, pp: (tl) + ((th) * (pp)),
                    rl,
                    ...,
                    tl=tl,
                    th=th,
                    pp=pp,
                )
                rh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda rh, x: (
                        (rh)
                        * (
                            xp.copysign(
                                xp.full((), 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                    ),
                    rh,
                    ...,
                    rh=rh,
                    x=x,
                )
                rl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda rl, x: (
                        (rl)
                        * (
                            xp.copysign(
                                xp.full((), 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                    ),
                    rl,
                    ...,
                    rl=rl,
                    x=x,
                )
                e_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                e_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda th: (
                        (
                            xp.full(
                                (),
                                1.2001398071409368e-19,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (th)
                    ),
                    e_0,
                    ...,
                    th=th,
                )
                lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                lb_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda rh, rl, e_0: (rh) + ((rl) - (e_0)),
                    lb_0,
                    ...,
                    rh=rh,
                    rl=rl,
                    e_0=e_0,
                )
                ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ub_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda rh, rl, e_0: (rh) + ((rl) + (e_0)),
                    ub_0,
                    ...,
                    rh=rh,
                    rl=rl,
                    e_0=e_0,
                )
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda lb_0, ub_0: utils._cast_bool(xp, (lb_0) == (ub_0)),
                    cond_0_1_2_3_4,
                    ...,
                    lb_0=lb_0,
                    ub_0=ub_0,
                )
                if xp.any(cond_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda lb_0, sp: (
                            ((lb_0) * (sp))
                            * (xp.full((), 2.0, dtype=xp.float64, device=device))
                        ),
                        out,
                        ...,
                        lb_0=lb_0,
                        sp=sp,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4,
                        ...,
                    )

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0_0,
                    ...,
                    r_return=r_return,
                )
                tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_tl = [tl]
                tmp_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda ax, t, th, tl, l_tl: as_exp_accurate(
                        xp, device, ax, t, th, tl, l_tl
                    ),
                    tmp_0,
                    ...,
                    ax=ax,
                    t=t,
                    th=th,
                    tl=tl,
                    l_tl=l_tl,
                )
                tl = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0_0, lambda l_tl: l_tl[0], tl, ..., l_tl=l_tl
                )
                th = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0_0, lambda tmp_0: tmp_0, th, ..., tmp_0=tmp_0
                )
                tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_tl = [tl]
                tmp_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda th, tl, e_tl: fasttwosum(xp, device, th, tl, e_tl),
                    tmp_0_0,
                    ...,
                    th=th,
                    tl=tl,
                    e_tl=e_tl,
                )
                tl = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0_0, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda tmp_0_0: tmp_0_0,
                    th,
                    ...,
                    tmp_0_0=tmp_0_0,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda th, x: (
                        (th)
                        * (
                            xp.copysign(
                                xp.full((), 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                    ),
                    th,
                    ...,
                    th=th,
                    x=x,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda tl, x: (
                        (tl)
                        * (
                            xp.copysign(
                                xp.full((), 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                    ),
                    tl,
                    ...,
                    tl=tl,
                    x=x,
                )
                ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ul = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0_0, lambda tl: tl, ul, ..., tl=tl
                )
                ml: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                    (), dtype=xp.int64, device=device
                )
                ml = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda ul: xp.astype(
                        (
                            (utils._view_float64_as_uint64(xp, ul))
                            + (xp.full((), 8, dtype=xp.uint64, device=device))
                        )
                        & (xp.full((), 1048575, dtype=xp.uint64, device=device)),
                        xp.int64,
                    ),
                    ml,
                    ...,
                    ul=ul,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda th, tl: (th) + (tl),
                    th,
                    ...,
                    th=th,
                    tl=tl,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda th: (
                        (th) * (xp.full((), 2.0, dtype=xp.float64, device=device))
                    ),
                    th,
                    ...,
                    th=th,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda th, sp: (th) * (sp),
                    th,
                    ...,
                    th=th,
                    sp=sp,
                )
                cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda ml: utils._cast_bool(
                        xp, (ml) <= (xp.full((), 16, dtype=xp.int64, device=device))
                    ),
                    cond_0_1_2_3_4_5,
                    ...,
                    ml=ml,
                )
                if xp.any(cond_0_1_2_3_4_5):
                    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    tmp_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda x, th: as_sinh_database(xp, device, x, th),
                        tmp_0_1,
                        ...,
                        x=x,
                        th=th,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda tmp_0_1: tmp_0_1,
                        out,
                        ...,
                        tmp_0_1=tmp_0_1,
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

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0_0,
                    ...,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_0_0, lambda th: th, out, ..., th=th
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0_0,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            q0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            q0h = utils._apply_where_with_out(
                xp,
                cond,
                lambda j0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full((), 169, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j0, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                q0h,
                ...,
                j0=j0,
            )
            q1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            q1h = utils._apply_where_with_out(
                xp,
                cond,
                lambda j1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full((), 297, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j1, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                q1h,
                ...,
                j1=j1,
            )
            qh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            qh = utils._apply_where_with_out(
                xp, cond, lambda q0h, q1h: (q0h) * (q1h), qh, ..., q0h=q0h, q1h=q1h
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda th, sp: (th) * (sp), th, ..., th=th, sp=sp
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda tl, sp: (tl) * (sp), tl, ..., tl=tl, sp=sp
            )
            qh = utils._apply_where_with_out(
                xp, cond, lambda qh, sm: (qh) * (sm), qh, ..., qh=qh, sm=sm
            )
            pm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            pm = utils._apply_where_with_out(
                xp,
                cond,
                lambda mx, dx2: (
                    (mx)
                    * (
                        (
                            (xp.full((), 1.0, dtype=xp.float64, device=device))
                            + (
                                (mx)
                                * (xp.full((), 0.5, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            (dx2)
                            * (
                                (
                                    xp.full(
                                        (),
                                        0.1666666668218872,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (mx)
                                    * (
                                        xp.full(
                                            (),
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
                mx=mx,
                dx2=dx2,
            )
            em: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            em = utils._apply_where_with_out(
                xp, cond, lambda qh, pm: (qh) + ((qh) * (pm)), em, ..., qh=qh, pm=pm
            )
            rh = utils._apply_where_with_out(xp, cond, lambda th: th, rh, ..., th=th)
            rl = utils._apply_where_with_out(
                xp,
                cond,
                lambda tl, em, th, pp: ((tl) - (em)) + ((th) * (pp)),
                rl,
                ...,
                tl=tl,
                em=em,
                th=th,
                pp=pp,
            )
            rh = utils._apply_where_with_out(
                xp,
                cond,
                lambda rh, x: (
                    (rh)
                    * (
                        xp.copysign(
                            xp.full((), 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                ),
                rh,
                ...,
                rh=rh,
                x=x,
            )
            rl = utils._apply_where_with_out(
                xp,
                cond,
                lambda rl, x: (
                    (rl)
                    * (
                        xp.copysign(
                            xp.full((), 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                ),
                rl,
                ...,
                rl=rl,
                x=x,
            )
            e_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda rh: (
                    (
                        xp.full(
                            (), 1.2202568396382264e-19, dtype=xp.float64, device=device
                        )
                    )
                    * (rh)
                ),
                e_0_1,
                ...,
                rh=rh,
            )
            lb_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            lb_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda rh, rl, e_0_1: (rh) + ((rl) - (e_0_1)),
                lb_0_1,
                ...,
                rh=rh,
                rl=rl,
                e_0_1=e_0_1,
            )
            ub_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ub_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda rh, rl, e_0_1: (rh) + ((rl) + (e_0_1)),
                ub_0_1,
                ...,
                rh=rh,
                rl=rl,
                e_0_1=e_0_1,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb_0_1, ub_0_1: utils._cast_bool(xp, (lb_0_1) == (ub_0_1)),
                cond_0_1_2_3_4_0,
                ...,
                lb_0_1=lb_0_1,
                ub_0_1=ub_0_1,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_0, lambda lb_0_1: lb_0_1, out, ..., lb_0_1=lb_0_1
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

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl_0 = [tl]
            tmp_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax, t, th, tl, l_tl_0: as_exp_accurate(
                    xp, device, ax, t, th, tl, l_tl_0
                ),
                tmp_0_1_2,
                ...,
                ax=ax,
                t=t,
                th=th,
                tl=tl,
                l_tl_0=l_tl_0,
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda l_tl_0: l_tl_0[0], tl, ..., l_tl_0=l_tl_0
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1_2: tmp_0_1_2, th, ..., tmp_0_1_2=tmp_0_1_2
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda aix: utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full((), 4629531531950843494, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0,
                ...,
                aix=aix,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_0: cond_0_0,
                cond_0_1_2_3_4_5_0,
                ...,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                rh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda th, qh: (th) - (qh),
                    rh,
                    ...,
                    th=th,
                    qh=qh,
                )
                rl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda th, rh, qh, tl: (((th) - (rh)) - (qh)) + (tl),
                    rl,
                    ...,
                    th=th,
                    rh=rh,
                    qh=qh,
                    tl=tl,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_0: ~(cond_0_0),
                cond_0_1_2_3_4_5_6,
                ...,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6):
                qh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda q0h, q1h: (q0h) * (q1h),
                    qh,
                    ...,
                    q0h=q0h,
                    q1h=q1h,
                )
                q0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                q0l = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda j0: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full((), 169, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j0, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    q0l,
                    ...,
                    j0=j0,
                )
                q1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                q1l = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda j1: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full((), 297, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j1, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    q1l,
                    ...,
                    j1=j1,
                )
                ql: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ql = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda q0h, q1l, q1h, q0l, qh: (
                        (((q0h) * (q1l)) + ((q1h) * (q0l)))
                        + (utils.mul_add_float64(xp, q0h, q1h, -(qh)))
                    ),
                    ql,
                    ...,
                    q0h=q0h,
                    q1l=q1l,
                    q1h=q1h,
                    q0l=q0l,
                    qh=qh,
                )
                qh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda qh, sm: (qh) * (sm),
                    qh,
                    ...,
                    qh=qh,
                    sm=sm,
                )
                ql = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda ql, sm: (ql) * (sm),
                    ql,
                    ...,
                    ql=ql,
                    sm=sm,
                )
                tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_ql: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_ql = [ql]
                tmp_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda ax, t, qh, ql, l_ql: as_exp_accurate(
                        xp, device, -(ax), -(t), qh, ql, l_ql
                    ),
                    tmp_0_0_1,
                    ...,
                    ax=ax,
                    t=t,
                    qh=qh,
                    ql=ql,
                    l_ql=l_ql,
                )
                ql = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6, lambda l_ql: l_ql[0], ql, ..., l_ql=l_ql
                )
                qh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda tmp_0_0_1: tmp_0_0_1,
                    qh,
                    ...,
                    tmp_0_0_1=tmp_0_0_1,
                )
                rh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda th, qh: (th) - (qh),
                    rh,
                    ...,
                    th=th,
                    qh=qh,
                )
                rl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda th, rh, qh, ql, tl: ((((th) - (rh)) - (qh)) - (ql)) + (tl),
                    rl,
                    ...,
                    th=th,
                    rh=rh,
                    qh=qh,
                    ql=ql,
                    tl=tl,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda cond: ~(cond), cond_0_1_2_3_0_0_1, ..., cond=cond
        )
        if xp.any(cond_0_1_2_3_0_0_1):
            q0h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            q0h_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda j0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full((), 169, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j0, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                q0h_0,
                ...,
                j0=j0,
            )
            q0l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            q0l_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda j0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full((), 169, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(j0, xp.uint64))
                        * (xp.full((), 2, dtype=xp.uint64, device=device))
                    ),
                ),
                q0l_0,
                ...,
                j0=j0,
            )
            q1h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            q1h_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda j1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full((), 297, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(j1, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                ),
                q1h_0,
                ...,
                j1=j1,
            )
            q1l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            q1l_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda j1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full((), 297, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(j1, xp.uint64))
                        * (xp.full((), 2, dtype=xp.uint64, device=device))
                    ),
                ),
                q1l_0,
                ...,
                j1=j1,
            )
            qh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            qh_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda q0h_0, q1h_0: (q0h_0) * (q1h_0),
                qh_0,
                ...,
                q0h_0=q0h_0,
                q1h_0=q1h_0,
            )
            ql_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ql_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda q0h_0, q1l_0, q1h_0, q0l_0, qh_0: (
                    (((q0h_0) * (q1l_0)) + ((q1h_0) * (q0l_0)))
                    + (utils.mul_add_float64(xp, q0h_0, q1h_0, -(qh_0)))
                ),
                ql_0,
                ...,
                q0h_0=q0h_0,
                q1l_0=q1l_0,
                q1h_0=q1h_0,
                q0l_0=q0l_0,
                qh_0=qh_0,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda th, sp: (th) * (sp),
                th,
                ...,
                th=th,
                sp=sp,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda tl, sp: (tl) * (sp),
                tl,
                ...,
                tl=tl,
                sp=sp,
            )
            qh_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda qh_0, sm: (qh_0) * (sm),
                qh_0,
                ...,
                qh_0=qh_0,
                sm=sm,
            )
            ql_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda ql_0, sm: (ql_0) * (sm),
                ql_0,
                ...,
                ql_0=ql_0,
                sm=sm,
            )
            pm_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            pm_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda mx, dx2: (
                    (mx)
                    * (
                        (
                            (xp.full((), 1.0, dtype=xp.float64, device=device))
                            + (
                                (mx)
                                * (xp.full((), 0.5, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            (dx2)
                            * (
                                (
                                    xp.full(
                                        (),
                                        0.1666666668218872,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (mx)
                                    * (
                                        xp.full(
                                            (),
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
                mx=mx,
                dx2=dx2,
            )
            fph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            fph = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0_0_1, lambda th: th, fph, ..., th=th
            )
            fpl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            fpl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda tl, th, pp: (tl) + ((th) * (pp)),
                fpl,
                ...,
                tl=tl,
                th=th,
                pp=pp,
            )
            fmh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            fmh = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0_0_1, lambda qh_0: qh_0, fmh, ..., qh_0=qh_0
            )
            fml: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            fml = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda ql_0, qh_0, pm_0: (ql_0) + ((qh_0) * (pm_0)),
                fml,
                ...,
                ql_0=ql_0,
                qh_0=qh_0,
                pm_0=pm_0,
            )
            rh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda fph, fmh: (fph) - (fmh),
                rh,
                ...,
                fph=fph,
                fmh=fmh,
            )
            rl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda fph, rh, fmh, fml, fpl: (
                    ((((fph) - (rh)) - (fmh)) - (fml)) + (fpl)
                ),
                rl,
                ...,
                fph=fph,
                rh=rh,
                fmh=fmh,
                fml=fml,
                fpl=fpl,
            )
            rh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda rh, x: (
                    (rh)
                    * (
                        xp.copysign(
                            xp.full((), 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                ),
                rh,
                ...,
                rh=rh,
                x=x,
            )
            rl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda rl, x: (
                    (rl)
                    * (
                        xp.copysign(
                            xp.full((), 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                ),
                rl,
                ...,
                rl=rl,
                x=x,
            )
            e_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda rh: (
                    (
                        xp.full(
                            (), 3.800001559619605e-19, dtype=xp.float64, device=device
                        )
                    )
                    * (rh)
                ),
                e_0_1_2,
                ...,
                rh=rh,
            )
            lb_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            lb_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda rh, rl, e_0_1_2: (rh) + ((rl) - (e_0_1_2)),
                lb_0_1_2,
                ...,
                rh=rh,
                rl=rl,
                e_0_1_2=e_0_1_2,
            )
            ub_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ub_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda rh, rl, e_0_1_2: (rh) + ((rl) + (e_0_1_2)),
                ub_0_1_2,
                ...,
                rh=rh,
                rl=rl,
                e_0_1_2=e_0_1_2,
            )
            cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda lb_0_1_2, ub_0_1_2: utils._cast_bool(
                    xp, (lb_0_1_2) == (ub_0_1_2)
                ),
                cond_0_1_2_3_4_0_1,
                ...,
                lb_0_1_2=lb_0_1_2,
                ub_0_1_2=ub_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda lb_0_1_2: lb_0_1_2,
                    out,
                    ...,
                    lb_0_1_2=lb_0_1_2,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0_1,
                    ...,
                )

            cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0_1,
                ...,
                r_return=r_return,
            )
            tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_tl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl_0_1 = [tl]
            tmp_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda ax, t, th, tl, l_tl_0_1: as_exp_accurate(
                    xp, device, ax, t, th, tl, l_tl_0_1
                ),
                tmp_0_1_2_3,
                ...,
                ax=ax,
                t=t,
                th=th,
                tl=tl,
                l_tl_0_1=l_tl_0_1,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda l_tl_0_1: l_tl_0_1[0],
                tl,
                ...,
                l_tl_0_1=l_tl_0_1,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda tmp_0_1_2_3: tmp_0_1_2_3,
                th,
                ...,
                tmp_0_1_2_3=tmp_0_1_2_3,
            )
            tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_ql_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_ql_0 = [ql_0]
            tmp_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda ax, t, qh_0, ql_0, l_ql_0: as_exp_accurate(
                    xp, device, -(ax), -(t), qh_0, ql_0, l_ql_0
                ),
                tmp_0_0_1_2,
                ...,
                ax=ax,
                t=t,
                qh_0=qh_0,
                ql_0=ql_0,
                l_ql_0=l_ql_0,
            )
            ql_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda l_ql_0: l_ql_0[0],
                ql_0,
                ...,
                l_ql_0=l_ql_0,
            )
            qh_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda tmp_0_0_1_2: tmp_0_0_1_2,
                qh_0,
                ...,
                tmp_0_0_1_2=tmp_0_0_1_2,
            )
            rh = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda th, qh_0: (th) - (qh_0),
                rh,
                ...,
                th=th,
                qh_0=qh_0,
            )
            rl = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0_1,
                lambda th, rh, qh_0, ql_0, tl: (
                    ((((th) - (rh)) - (qh_0)) - (ql_0)) + (tl)
                ),
                rl,
                ...,
                th=th,
                rh=rh,
                qh_0=qh_0,
                ql_0=ql_0,
                tl=tl,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        e_rl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        e_rl = [rl]
        tmp_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda rh, rl, e_rl: fasttwosum(xp, device, rh, rl, e_rl),
            tmp_0_1_2_3_4,
            ...,
            rh=rh,
            rl=rl,
            e_rl=e_rl,
        )
        rl = utils._apply_where_with_out(
            xp, cond_0, lambda e_rl: e_rl[0], rl, ..., e_rl=e_rl
        )
        rh = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
            rh,
            ...,
            tmp_0_1_2_3_4=tmp_0_1_2_3_4,
        )
        ul_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ul_0 = utils._apply_where_with_out(xp, cond_0, lambda rl: rl, ul_0, ..., rl=rl)
        ml_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        ml_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ul_0: xp.astype(
                (
                    (utils._view_float64_as_uint64(xp, ul_0))
                    + (xp.full((), 8, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 1048575, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            ml_0,
            ...,
            ul_0=ul_0,
        )
        rh = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda rh, x: (
                (rh)
                * (xp.copysign(xp.full((), 1.0, dtype=xp.float64, device=device), x))
            ),
            rh,
            ...,
            rh=rh,
            x=x,
        )
        rl = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda rl, x: (
                (rl)
                * (xp.copysign(xp.full((), 1.0, dtype=xp.float64, device=device), x))
            ),
            rl,
            ...,
            rl=rl,
            x=x,
        )
        rh = utils._apply_where_with_out(
            xp, cond_0, lambda rh, rl: (rh) + (rl), rh, ..., rh=rh, rl=rl
        )
        cond_0_1_2_3_4_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ml_0: utils._cast_bool(
                xp, (ml_0) <= (xp.full((), 16, dtype=xp.int64, device=device))
            ),
            cond_0_1_2_3_4_0_1_2,
            ...,
            ml_0=ml_0,
        )
        if xp.any(cond_0_1_2_3_4_0_1_2):
            tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            tmp_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda x, rh: as_sinh_database(xp, device, x, rh),
                tmp_0_0_1_2_3,
                ...,
                x=x,
                rh=rh,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda tmp_0_0_1_2_3: tmp_0_0_1_2_3,
                out,
                ...,
                tmp_0_0_1_2_3=tmp_0_0_1_2_3,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_0_1_2,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(xp, cond_0, lambda rh: rh, out, ..., rh=rh)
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
