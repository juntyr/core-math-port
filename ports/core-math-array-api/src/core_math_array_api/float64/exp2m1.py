# Correctly-rounded exp2m1 function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/exp2m1/exp2m1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp2m1"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[880]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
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
                xp.full(shape, -0.12278409237595427, dtype=xp.float64, device=device),
                xp.full(shape, -0.08158640209756125, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9316624209121148e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.10038038917415064, dtype=xp.float64, device=device),
                xp.full(shape, -0.06721298481552045, dtype=xp.float64, device=device),
                xp.full(shape, -8.5099522220368e-34, dtype=xp.float64, device=device),
                xp.full(shape, -0.044870511267564674, dtype=xp.float64, device=device),
                xp.full(shape, -0.030623180795555503, dtype=xp.float64, device=device),
                xp.full(shape, -2.88322087026596e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.004777485592554721, dtype=xp.float64, device=device),
                xp.full(shape, -0.003306023697638213, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1684043449710086e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.002963679682293283, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020521576551170684, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1684043449710086e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0020172549508062966, dtype=xp.float64, device=device),
                xp.full(shape, -0.0013972774791501917, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0842021724855043e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0017078509440462278, dtype=xp.float64, device=device),
                xp.full(shape, -0.001183091661259104, dtype=xp.float64, device=device),
                xp.full(shape, 1.0845443442462133e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005116368358408819, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00035457675303318805, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.234219519312202e-37, dtype=xp.float64, device=device),
                xp.full(shape, -7.545337463355651e-5, dtype=xp.float64, device=device),
                xp.full(shape, -5.2298926254455155e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.9219315866129096e-37, dtype=xp.float64, device=device),
                xp.full(shape, -3.7878404784198557e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.625496481265408e-5, dtype=xp.float64, device=device),
                xp.full(shape, 9.754132400515731e-38, dtype=xp.float64, device=device),
                xp.full(shape, -9.399783560693283e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.5154122475777e-6, dtype=xp.float64, device=device),
                xp.full(shape, -5.439963814805675e-38, dtype=xp.float64, device=device),
                xp.full(shape, -5.650832172979455e-6, dtype=xp.float64, device=device),
                xp.full(shape, -3.916850717638336e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.235164736271501e-22, dtype=xp.float64, device=device),
                xp.full(shape, -3.044811089940802e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.1104999952218727e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.1175823681357506e-22, dtype=xp.float64, device=device),
                xp.full(shape, -2.3982937350444826e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.662369158863522e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0587911840678753e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.0099616299378509e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.000518112287646e-7, dtype=xp.float64, device=device),
                xp.full(shape, 7.72686093667396e-40, dtype=xp.float64, device=device),
                xp.full(shape, -1.0027057201916185e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.950224013539687e-7, dtype=xp.float64, device=device),
                xp.full(shape, 8.169896224786663e-40, dtype=xp.float64, device=device),
                xp.full(shape, -1.799943925980855e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.2476259796310927e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3234889800848441e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.26150797255502e-7, dtype=xp.float64, device=device),
                xp.full(shape, -8.744106562007029e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8231073397823436e-39, dtype=xp.float64, device=device
                ),
                xp.full(shape, -9.362744406199928e-8, dtype=xp.float64, device=device),
                xp.full(shape, -6.489759676875967e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.6970126136299796e-40, dtype=xp.float64, device=device),
                xp.full(shape, -2.2947124197232864e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.5905734426621239e-9, dtype=xp.float64, device=device),
                xp.full(shape, 5.913065932532891e-42, dtype=xp.float64, device=device),
                xp.full(shape, -1.7479662015776751e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.2115978436036578e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0339757656912845e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.005320249507885e-10, dtype=xp.float64, device=device),
                xp.full(shape, -6.968348964819323e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.532779497252999e-43, dtype=xp.float64, device=device),
                xp.full(shape, -5.281545939454397e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.660888676863632e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4622604822287468e-43, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.090413106879984e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.528405492857004e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.231174267785264e-27, dtype=xp.float64, device=device),
                xp.full(shape, -6.491833564702144e-13, dtype=xp.float64, device=device),
                xp.full(shape, -4.499796132036698e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5243548967072375e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.712109138435508e-13, dtype=xp.float64, device=device),
                xp.full(shape, -2.573037983237049e-13, dtype=xp.float64, device=device),
                xp.full(shape, 8.9947960050721e-46, dtype=xp.float64, device=device),
                xp.full(shape, -7.971326932106605e-14, dtype=xp.float64, device=device),
                xp.full(shape, -5.525302788311099e-14, dtype=xp.float64, device=device),
                xp.full(shape, -3.155443620884047e-30, dtype=xp.float64, device=device),
                xp.full(shape, -7.09097883252254e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.9150919851731304e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.826489467987332e-47, dtype=xp.float64, device=device),
                xp.full(shape, -5.270032560375819e-14, dtype=xp.float64, device=device),
                xp.full(shape, -3.652908210683542e-14, dtype=xp.float64, device=device),
                xp.full(shape, -4.185674174915627e-46, dtype=xp.float64, device=device),
                xp.full(shape, -7.50338065435211e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.2009471452321885e-15, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.1451450496577893e-47, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.4670155695310487e-15, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.0168577058579883e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.331716821305256e-48, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0237965477254078e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.096416905228716e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.3698447562149587e-48, dtype=xp.float64, device=device),
                xp.full(shape, -5.209619764979153e-16, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6110332518846645e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.724227188272615e-48, dtype=xp.float64, device=device),
                xp.full(shape, 5.431177824170555e-16, dtype=xp.float64, device=device),
                xp.full(shape, 3.764605595943519e-16, dtype=xp.float64, device=device),
                xp.full(shape, -2.599514657450709e-49, dtype=xp.float64, device=device),
                xp.full(shape, 5.754661934429896e-16, dtype=xp.float64, device=device),
                xp.full(shape, 3.988827694925724e-16, dtype=xp.float64, device=device),
                xp.full(shape, -3.137048468313579e-48, dtype=xp.float64, device=device),
                xp.full(shape, 1.0332934283789047e-15, dtype=xp.float64, device=device),
                xp.full(shape, 7.162244265719578e-16, dtype=xp.float64, device=device),
                xp.full(shape, -5.911256329814553e-49, dtype=xp.float64, device=device),
                xp.full(shape, 1.628694478899465e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.128924986042714e-15, dtype=xp.float64, device=device),
                xp.full(shape, -9.160131595271457e-48, dtype=xp.float64, device=device),
                xp.full(shape, 3.4879997433782045e-15, dtype=xp.float64, device=device),
                xp.full(shape, 2.417697187916418e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.9721522630525293e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.2517717913690074e-14, dtype=xp.float64, device=device),
                xp.full(shape, 8.676620878919033e-15, dtype=xp.float64, device=device),
                xp.full(shape, -4.417297514296508e-47, dtype=xp.float64, device=device),
                xp.full(shape, 1.521976864389819e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.0549539724298258e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4774042685348398e-44, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.054327681144706e-12, dtype=xp.float64, device=device),
                xp.full(shape, 4.8896873429433844e-12, dtype=xp.float64, device=device),
                xp.full(shape, -2.690753644081643e-44, dtype=xp.float64, device=device),
                xp.full(shape, 7.35564417154007e-12, dtype=xp.float64, device=device),
                xp.full(shape, 5.098544018718192e-12, dtype=xp.float64, device=device),
                xp.full(shape, -4.03896783473158e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.6449718530381023e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.1402076020403297e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.604636283115757e-44, dtype=xp.float64, device=device),
                xp.full(shape, 1.7132578624936076e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.1875398569666537e-11, dtype=xp.float64, device=device),
                xp.full(shape, 8.07793566946316e-28, dtype=xp.float64, device=device),
                xp.full(shape, 4.9499228111234884e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.4310250405784647e-11, dtype=xp.float64, device=device),
                xp.full(shape, -3.231174267785264e-27, dtype=xp.float64, device=device),
                xp.full(shape, 7.225006444518273e-11, dtype=xp.float64, device=device),
                xp.full(shape, 5.007992846670676e-11, dtype=xp.float64, device=device),
                xp.full(shape, 4.669061481826341e-43, dtype=xp.float64, device=device),
                xp.full(shape, 2.0078648793383584e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.3917458801555659e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2924697071141056e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.418333740990071e-8, dtype=xp.float64, device=device),
                xp.full(shape, 9.831140384928735e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.99759669826509e-41, dtype=xp.float64, device=device),
                xp.full(shape, 2.8217479246444796e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.9558866373456605e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1519305354074444e-40, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.3238547648287946e-7, dtype=xp.float64, device=device),
                xp.full(shape, 9.176262398138216e-8, dtype=xp.float64, device=device),
                xp.full(shape, 6.617444900424221e-24, dtype=xp.float64, device=device),
                xp.full(shape, 2.9283501565567025e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.029777860709433e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.3234889800848443e-23, dtype=xp.float64, device=device),
                xp.full(shape, 3.0484671563110977e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.1130366376727915e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.3234889800848441e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.6115998741058626e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.8102394741242213e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.3166393149136769e-37, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001234400030369351, dtype=xp.float64, device=device),
                xp.full(shape, 8.556575061339192e-5, dtype=xp.float64, device=device),
                xp.full(shape, -4.676430733617873e-37, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002027927077448631, dtype=xp.float64, device=device),
                xp.full(shape, 0.00014057507336120726, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3552527156068804e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.00022734989526060226, dtype=xp.float64, device=device),
                xp.full(shape, 0.00015759935637441, dtype=xp.float64, device=device),
                xp.full(shape, 9.231549821628936e-37, dtype=xp.float64, device=device),
                xp.full(shape, 0.0030514476928963957, dtype=xp.float64, device=device),
                xp.full(shape, 0.0021173407718394384, dtype=xp.float64, device=device),
                xp.full(shape, 1.7054967754271135e-35, dtype=xp.float64, device=device),
                xp.full(shape, 0.022128796799082185, dtype=xp.float64, device=device),
                xp.full(shape, 0.015456751864736393, dtype=xp.float64, device=device),
                xp.full(shape, 1.343601697767561e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.11441890823353033, dtype=xp.float64, device=device),
                xp.full(shape, 0.08253893037722897, dtype=xp.float64, device=device),
                xp.full(shape, -5.258700447901321e-34, dtype=xp.float64, device=device),
                xp.full(shape, -1.8520870847455853, dtype=xp.float64, device=device),
                xp.full(shape, -0.7230086334424767, dtype=xp.float64, device=device),
                xp.full(shape, -2.763207800340289e-33, dtype=xp.float64, device=device),
                xp.full(shape, -1.61858796079535, dtype=xp.float64, device=device),
                xp.full(shape, -0.6743459578520525, dtype=xp.float64, device=device),
                xp.full(shape, 1.1941720287229393e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.9474027387296536, dtype=xp.float64, device=device),
                xp.full(shape, -0.4814348131379837, dtype=xp.float64, device=device),
                xp.full(shape, 2.2198146036763223e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.9042110819962906, dtype=xp.float64, device=device),
                xp.full(shape, -0.46567518765304955, dtype=xp.float64, device=device),
                xp.full(shape, 2.3650526540710913e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.8520870847455853, dtype=xp.float64, device=device),
                xp.full(shape, -0.44601726688495336, dtype=xp.float64, device=device),
                xp.full(shape, -5.526415600680578e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.808367782247107, dtype=xp.float64, device=device),
                xp.full(shape, -0.4289724655984942, dtype=xp.float64, device=device),
                xp.full(shape, 2.3226473648247815e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.7285352295947867, dtype=xp.float64, device=device),
                xp.full(shape, -0.39648364606762826, dtype=xp.float64, device=device),
                xp.full(shape, 1.1504412166628595e-31, dtype=xp.float64, device=device),
                xp.full(shape, -0.61858796079535, dtype=xp.float64, device=device),
                xp.full(shape, -0.34869191570410507, dtype=xp.float64, device=device),
                xp.full(shape, 2.3883440574458786e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.5942709405182012, dtype=xp.float64, device=device),
                xp.full(shape, -0.3376208990512553, dtype=xp.float64, device=device),
                xp.full(shape, 2.2070625490270187e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.47095680395564515, dtype=xp.float64, device=device),
                xp.full(shape, -0.278514054725795, dtype=xp.float64, device=device),
                xp.full(shape, 1.564001278124733e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.4557538400279928, dtype=xp.float64, device=device),
                xp.full(shape, -0.2708709134882273, dtype=xp.float64, device=device),
                xp.full(shape, 1.2745097218201565e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.41105730737700524, dtype=xp.float64, device=device),
                xp.full(shape, -0.24792799903904633, dtype=xp.float64, device=device),
                xp.full(shape, 4.299807490032733e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.382964523377998, dtype=xp.float64, device=device),
                xp.full(shape, -0.2331398129041458, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814444e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.36504995353993586, dtype=xp.float64, device=device),
                xp.full(shape, -0.22355800988894428, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6798521217039216e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.35688257177933275, dtype=xp.float64, device=device),
                xp.full(shape, -0.21914995265826914, dtype=xp.float64, device=device),
                xp.full(shape, 3.6887354133403357e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.3547058369349735, dtype=xp.float64, device=device),
                xp.full(shape, -0.2179709187269862, dtype=xp.float64, device=device),
                xp.full(shape, 1.711291915993198e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.35169525198408874, dtype=xp.float64, device=device),
                xp.full(shape, -0.21633729336254967, dtype=xp.float64, device=device),
                xp.full(shape, 1.6053630964954237e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.34154895264687657, dtype=xp.float64, device=device),
                xp.full(shape, -0.21080646250876608, dtype=xp.float64, device=device),
                xp.full(shape, 3.040426026215861e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.3379506223107506, dtype=xp.float64, device=device),
                xp.full(shape, -0.20883562088108298, dtype=xp.float64, device=device),
                xp.full(shape, 5.134736273492817e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.3320554611234142, dtype=xp.float64, device=device),
                xp.full(shape, -0.2055961395371323, dtype=xp.float64, device=device),
                xp.full(shape, 4.788941028761817e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.2985944140751486, dtype=xp.float64, device=device),
                xp.full(shape, -0.18695585844053372, dtype=xp.float64, device=device),
                xp.full(shape, -9.059659809176579e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.28636861270915265, dtype=xp.float64, device=device),
                xp.full(shape, -0.18003661855896874, dtype=xp.float64, device=device),
                xp.full(shape, 5.973237530964472e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.2678571976328644, dtype=xp.float64, device=device),
                xp.full(shape, -0.16944776937795356, dtype=xp.float64, device=device),
                xp.full(shape, 2.6657086124455654e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.2647725161934817, dtype=xp.float64, device=device),
                xp.full(shape, -0.1676700340464701, dtype=xp.float64, device=device),
                xp.full(shape, 7.785729424020513e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.24972527598613406, dtype=xp.float64, device=device),
                xp.full(shape, -0.15894344249261497, dtype=xp.float64, device=device),
                xp.full(shape, 5.316368098731497e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.24928514095356566, dtype=xp.float64, device=device),
                xp.full(shape, -0.15868681519627215, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5355337784844736e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.24045294541051004, dtype=xp.float64, device=device),
                xp.full(shape, -0.15352048823462403, dtype=xp.float64, device=device),
                xp.full(shape, 1.4769477613824572e-31, dtype=xp.float64, device=device),
                xp.full(shape, -0.22876988070583898, dtype=xp.float64, device=device),
                xp.full(shape, -0.1466377958906263, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5337750868351288e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.20706585793531793, dtype=xp.float64, device=device),
                xp.full(shape, -0.13370269031823692, dtype=xp.float64, device=device),
                xp.full(shape, 1.7705341265753075e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.19687139849015434, dtype=xp.float64, device=device),
                xp.full(shape, -0.12755952854887723, dtype=xp.float64, device=device),
                xp.full(shape, 5.779443747360864e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.19376966383928576, dtype=xp.float64, device=device),
                xp.full(shape, -0.1256817998335444, dtype=xp.float64, device=device),
                xp.full(shape, 6.034783190399815e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.18188424020216856, dtype=xp.float64, device=device),
                xp.full(shape, -0.11844911054121303, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2916716917839982e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.17416552564054666, dtype=xp.float64, device=device),
                xp.full(shape, -0.11371999276212698, dtype=xp.float64, device=device),
                xp.full(shape, 6.957734905027512e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.1658083487741203, dtype=xp.float64, device=device),
                xp.full(shape, -0.10857109231746977, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0224161085392742e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.16390986076595385, dtype=xp.float64, device=device),
                xp.full(shape, -0.10739726066792046, dtype=xp.float64, device=device),
                xp.full(shape, 3.1531242052051983e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.16219315086590466, dtype=xp.float64, device=device),
                xp.full(shape, -0.10633449135885097, dtype=xp.float64, device=device),
                xp.full(shape, -5.25870290638843e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.15801179805422155, dtype=xp.float64, device=device),
                xp.full(shape, -0.10374062987970402, dtype=xp.float64, device=device),
                xp.full(shape, -2.891082980488416e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.15701201244795443, dtype=xp.float64, device=device),
                xp.full(shape, -0.10311930815147323, dtype=xp.float64, device=device),
                xp.full(shape, 5.322457926713573e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.1524686626423359, dtype=xp.float64, device=device),
                xp.full(shape, -0.10029039032065237, dtype=xp.float64, device=device),
                xp.full(shape, 3.6075463958728867e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.14856337056759403, dtype=xp.float64, device=device),
                xp.full(shape, -0.09785162911505503, dtype=xp.float64, device=device),
                xp.full(shape, 9.591341377086037e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.14230054931343158, dtype=xp.float64, device=device),
                xp.full(shape, -0.09392683900450187, dtype=xp.float64, device=device),
                xp.full(shape, 4.7398980921873797e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.12829765408101035, dtype=xp.float64, device=device),
                xp.full(shape, -0.08508961390664284, dtype=xp.float64, device=device),
                xp.full(shape, 6.938893903907206e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.1280929859094549, dtype=xp.float64, device=device),
                xp.full(shape, -0.08495981078573304, dtype=xp.float64, device=device),
                xp.full(shape, 3.7714089123867956e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.12501320266431476, dtype=xp.float64, device=device),
                xp.full(shape, -0.0830043486181446, dtype=xp.float64, device=device),
                xp.full(shape, -8.854544022105633e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.12833917203434814, dtype=xp.float64, device=device),
                xp.full(shape, 0.0930346771299503, dtype=xp.float64, device=device),
                xp.full(shape, 6.9388939039072245e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.12870625393996366, dtype=xp.float64, device=device),
                xp.full(shape, 0.09331282621232331, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0473037500343054e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.13192655555247917, dtype=xp.float64, device=device),
                xp.full(shape, 0.09575598248852821, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2891693602927795e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.13335424047101746, dtype=xp.float64, device=device),
                xp.full(shape, 0.09684087469417542, dtype=xp.float64, device=device),
                xp.full(shape, 3.707116206081038e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.13591787505035263, dtype=xp.float64, device=device),
                xp.full(shape, 0.09879166743548264, dtype=xp.float64, device=device),
                xp.full(shape, 6.938893903907223e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.13680944368136638, dtype=xp.float64, device=device),
                xp.full(shape, 0.09947091767399172, dtype=xp.float64, device=device),
                xp.full(shape, -4.16862566600075e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.13795472197301234, dtype=xp.float64, device=device),
                xp.full(shape, 0.10034407525522866, dtype=xp.float64, device=device),
                xp.full(shape, 8.941642349613568e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.13852252895512573, dtype=xp.float64, device=device),
                xp.full(shape, 0.10077722709688569, dtype=xp.float64, device=device),
                xp.full(shape, 5.576541336266701e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.14631957712702348, dtype=xp.float64, device=device),
                xp.full(shape, 0.1067424848789264, dtype=xp.float64, device=device),
                xp.full(shape, 1.7372098729822643e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.1473361998443215, dtype=xp.float64, device=device),
                xp.full(shape, 0.1075226470331841, dtype=xp.float64, device=device),
                xp.full(shape, 8.328178421239903e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.14791291525441475, dtype=xp.float64, device=device),
                xp.full(shape, 0.10796546623009329, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1052831201361156e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.15906578131639196, dtype=xp.float64, device=device),
                xp.full(shape, 0.1165638718178263, dtype=xp.float64, device=device),
                xp.full(shape, -5.838779669065298e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.16415243398235257, dtype=xp.float64, device=device),
                xp.full(shape, 0.12050759985968686, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6958964973411552e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.16813419521156844, dtype=xp.float64, device=device),
                xp.full(shape, 0.1236044125191935, dtype=xp.float64, device=device),
                xp.full(shape, 7.779593962881657e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.17149492916832731, dtype=xp.float64, device=device),
                xp.full(shape, 0.12622488118054445, dtype=xp.float64, device=device),
                xp.full(shape, 2.939012239892907e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.1763219145563831, dtype=xp.float64, device=device),
                xp.full(shape, 0.12999932790042631, dtype=xp.float64, device=device),
                xp.full(shape, 7.907818081884413e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.1778592311907721, dtype=xp.float64, device=device),
                xp.full(shape, 0.13120408191572352, dtype=xp.float64, device=device),
                xp.full(shape, 5.084171618346085e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.17939237457430027, dtype=xp.float64, device=device),
                xp.full(shape, 0.13240684469304312, dtype=xp.float64, device=device),
                xp.full(shape, 2.5317595767410884e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.18468229582695816, dtype=xp.float64, device=device),
                xp.full(shape, 0.1365666557945317, dtype=xp.float64, device=device),
                xp.full(shape, 4.2386142573374313e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.18613422030675938, dtype=xp.float64, device=device),
                xp.full(shape, 0.1377110692466338, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6763434553287518e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.19163221775289296, dtype=xp.float64, device=device),
                xp.full(shape, 0.14205506880301155, dtype=xp.float64, device=device),
                xp.full(shape, 4.645294729649563e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.19525848271281604, dtype=xp.float64, device=device),
                xp.full(shape, 0.14492927526711916, dtype=xp.float64, device=device),
                xp.full(shape, 9.277933914417966e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.19649005786728485, dtype=xp.float64, device=device),
                xp.full(shape, 0.14590707614743637, dtype=xp.float64, device=device),
                xp.full(shape, 2.6306572220810313e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.20332096113952025, dtype=xp.float64, device=device),
                xp.full(shape, 0.15134560650410936, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6644777578435404e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.21096706717947697, dtype=xp.float64, device=device),
                xp.full(shape, 0.15746379492488025, dtype=xp.float64, device=device),
                xp.full(shape, 1.1875083421952802e-31, dtype=xp.float64, device=device),
                xp.full(shape, 0.21529875541619667, dtype=xp.float64, device=device),
                xp.full(shape, 0.16094429955046682, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.6783636664734545e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2205523818433618, dtype=xp.float64, device=device),
                xp.full(shape, 0.1651796272822403, dtype=xp.float64, device=device),
                xp.full(shape, 2.7212826381880124e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.2293328410314304, dtype=xp.float64, device=device),
                xp.full(shape, 0.17229270957700035, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0473300519756756e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.23892817296061505, dtype=xp.float64, device=device),
                xp.full(shape, 0.18011558780124676, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2842322230658052e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.27169886789535, dtype=xp.float64, device=device),
                xp.full(shape, 0.20722858172968722, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9007883997805824e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2912296911110705, dtype=xp.float64, device=device),
                xp.full(shape, 0.223682847859329, dtype=xp.float64, device=device),
                xp.full(shape, -3.691542481817897e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.38141203920465006, dtype=xp.float64, device=device),
                xp.full(shape, 0.30261616859178986, dtype=xp.float64, device=device),
                xp.full(shape, 4.776688114891757e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.40847378373504, dtype=xp.float64, device=device),
                xp.full(shape, 0.3272809505659345, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628883e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4297210029004063, dtype=xp.float64, device=device),
                xp.full(shape, 0.3469730658722428, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628877e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.43275556944523513, dtype=xp.float64, device=device),
                xp.full(shape, 0.3498092724902501, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0030894781073616e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.43877072478005513, dtype=xp.float64, device=device),
                xp.full(shape, 0.355448899747718, dtype=xp.float64, device=device),
                xp.full(shape, 5.488614037509684e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.4924437140826445, dtype=xp.float64, device=device),
                xp.full(shape, 0.406825815555895, dtype=xp.float64, device=device),
                xp.full(shape, 1.6502994399494628e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.5442461599720072, dtype=xp.float64, device=device),
                xp.full(shape, 0.45825817302354543, dtype=xp.float64, device=device),
                xp.full(shape, 2.549019443640313e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.5593207134779832, dtype=xp.float64, device=device),
                xp.full(shape, 0.4735752276028194, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628907e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6452941630650265, dtype=xp.float64, device=device),
                xp.full(shape, 0.5640581625460276, dtype=xp.float64, device=device),
                xp.full(shape, 3.422583831986396e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795075428708, dtype=xp.float64, device=device),
                xp.full(shape, 0.8972101705544034, dtype=xp.float64, device=device),
                xp.full(shape, 8.767180286164308e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.1479129152544147, dtype=xp.float64, device=device),
                xp.full(shape, 1.2159309324601866, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2105662402722312e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.38141203920465, dtype=xp.float64, device=device),
                xp.full(shape, 1.6052323371835797, dtype=xp.float64, device=device),
                xp.full(shape, 9.553376229783514e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.5442461599720072, dtype=xp.float64, device=device),
                xp.full(shape, 1.9165163460470909, dtype=xp.float64, device=device),
                xp.full(shape, 5.098038887280626e-32, dtype=xp.float64, device=device),
                xp.full(shape, 2.1479129152544147, dtype=xp.float64, device=device),
                xp.full(shape, 3.431861864920373, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.4211324805444623e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.1479129152544147, dtype=xp.float64, device=device),
                xp.full(shape, 7.863723729840746, dtype=xp.float64, device=device),
                xp.full(shape, -8.842264961088925e-32, dtype=xp.float64, device=device),
                xp.full(shape, 63.99181975023878, dtype=xp.float64, device=device),
                xp.full(shape, 1.8342444849310329e19, dtype=xp.float64, device=device),
                xp.full(shape, -3.114343049443412e-13, dtype=xp.float64, device=device),
                xp.full(shape, 86.10486930786558, dtype=xp.float64, device=device),
                xp.full(shape, 8.320481022601906e25, dtype=xp.float64, device=device),
                xp.full(shape, -1.0229032938995225e-6, dtype=xp.float64, device=device),
                xp.full(shape, 91.80058931319718, dtype=xp.float64, device=device),
                xp.full(shape, 4.312518815424032e27, dtype=xp.float64, device=device),
                xp.full(shape, 4.080046394684792e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.262767013158205e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5684305754346584e-17, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.1785069391435774e-49, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.6855803487720835e-18, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.8615024469185643e-18, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.9807932847017678e-51, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.8354753228597977e-18, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2722545450276241e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.518080430225718e-50, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5002771839238629e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.03991290009524e-18, dtype=xp.float64, device=device),
                xp.full(shape, -1.717242092349922e-50, dtype=xp.float64, device=device),
                xp.full(shape, -4.413164030043231e-19, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0589722047730316e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.802353761422662e-51, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3060394972896027e-19, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.5984247758061618e-19, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2941724738834814e-51, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.269977853139467e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6528702905169746e-20, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.0092655381050557e-36, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -5.0053881509886925e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.46947068446597e-20, dtype=xp.float64, device=device),
                xp.full(shape, -3.23355254956086e-52, dtype=xp.float64, device=device),
                xp.full(shape, -4.324387025820057e-20, dtype=xp.float64, device=device),
                xp.full(shape, -2.99743667459718e-20, dtype=xp.float64, device=device),
                xp.full(shape, -7.378248317147908e-52, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1986887214201721e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.30867707621398e-22, dtype=xp.float64, device=device),
                xp.full(shape, -5.584849032202481e-54, dtype=xp.float64, device=device),
                xp.full(shape, -8.600306688299149e-22, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.9612783329453955e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.103127752488689e-54, dtype=xp.float64, device=device),
                xp.full(shape, -1.017986952877573e-22, dtype=xp.float64, device=device),
                xp.full(shape, -7.056147862338997e-23, dtype=xp.float64, device=device),
                xp.full(shape, -6.468488338511652e-55, dtype=xp.float64, device=device),
                xp.full(shape, -8.923428779427285e-23, dtype=xp.float64, device=device),
                xp.full(shape, -6.185249499387497e-23, dtype=xp.float64, device=device),
                xp.full(shape, -9.457913368411745e-55, dtype=xp.float64, device=device),
                xp.full(shape, -5.594956899589215e-23, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8781286003046776e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.524483703842581e-55, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7749818510074446e-23, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2303236655708832e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.265967512085205e-56, dtype=xp.float64, device=device),
                xp.full(shape, -1.559715723592268e-24, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0811125562829957e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.18354961579912e-41, dtype=xp.float64, device=device),
                xp.full(shape, -4.14009818242425e-25, dtype=xp.float64, device=device),
                xp.full(shape, -2.869697382388723e-25, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0024174153269516e-57, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.780333498260417e-26, dtype=xp.float64, device=device),
                xp.full(shape, -4.006621867015414e-26, dtype=xp.float64, device=device),
                xp.full(shape, 2.8698592549372254e-42, dtype=xp.float64, device=device),
                xp.full(shape, -5.69444879439728e-26, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.9470911266794545e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.875051171002315e-58, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0756824067283217e-26, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.4387534079616178e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.644553903915923e-59, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0930736886723495e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.576609454474985e-27, dtype=xp.float64, device=device),
                xp.full(shape, -4.278609918927945e-59, dtype=xp.float64, device=device),
                xp.full(shape, -8.019753788883795e-27, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.5588697275497414e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.554488194671163e-59, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1649061977687595e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.074514466002217e-28, dtype=xp.float64, device=device),
                xp.full(shape, -1.564217772767659e-59, dtype=xp.float64, device=device),
                xp.full(shape, -6.247218232472215e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.330241704180801e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.143962336162295e-60, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.4114946202706385e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.750962238655905e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6837415951476209e-60, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.218034404760911e-28, dtype=xp.float64, device=device),
                xp.full(shape, -3.616865835724818e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.011811853979363e-60, dtype=xp.float64, device=device),
                xp.full(shape, -9.13383534910497e-29, dtype=xp.float64, device=device),
                xp.full(shape, -6.331092219930874e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0157799844682674e-60, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.287329241767113e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6648973566230273e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.977759236690236e-45, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8175943447633545e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.646154756594311e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1238032858714834e-61, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.1944887028402765e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.27956476584444e-30, dtype=xp.float64, device=device),
                xp.full(shape, -2.385958409742666e-61, dtype=xp.float64, device=device),
                xp.full(shape, -7.201291326819999e-30, dtype=xp.float64, device=device),
                xp.full(shape, -4.99155477957607e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3041193351259068e-61, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -5.5781610553483565e-30, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.8664866082240024e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -9.46202546689493e-62, dtype=xp.float64, device=device),
                xp.full(shape, -3.517799437800763e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4383527620869597e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.070639680114791e-62, dtype=xp.float64, device=device),
                xp.full(shape, 7.595222272244775e-32, dtype=xp.float64, device=device),
                xp.full(shape, 5.264606903732568e-32, dtype=xp.float64, device=device),
                xp.full(shape, -5.815936009160618e-48, dtype=xp.float64, device=device),
                xp.full(shape, 1.0409180305795279e-30, dtype=xp.float64, device=device),
                xp.full(shape, 7.215093980902107e-31, dtype=xp.float64, device=device),
                xp.full(shape, 6.91638918065852e-64, dtype=xp.float64, device=device),
                xp.full(shape, 1.3037145705505905e-29, dtype=xp.float64, device=device),
                xp.full(shape, 9.036660788320616e-30, dtype=xp.float64, device=device),
                xp.full(shape, 7.006492321624087e-46, dtype=xp.float64, device=device),
                xp.full(shape, 7.964696114550766e-28, dtype=xp.float64, device=device),
                xp.full(shape, 5.5207066558176145e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.325369162348312e-60, dtype=xp.float64, device=device),
                xp.full(shape, 1.247474104799572e-27, dtype=xp.float64, device=device),
                xp.full(shape, 8.646831585633652e-28, dtype=xp.float64, device=device),
                xp.full(shape, -8.968310171678828e-44, dtype=xp.float64, device=device),
                xp.full(shape, 4.1052008435101166e-27, dtype=xp.float64, device=device),
                xp.full(shape, 2.8455083903113464e-27, dtype=xp.float64, device=device),
                xp.full(shape, 1.7936620343357657e-43, dtype=xp.float64, device=device),
                xp.full(shape, 2.7476239573459837e-26, dtype=xp.float64, device=device),
                xp.full(shape, 1.904507799273328e-26, dtype=xp.float64, device=device),
                xp.full(shape, 6.304227832951461e-59, dtype=xp.float64, device=device),
                xp.full(shape, 1.6556670651656494e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.1476209581655292e-25, dtype=xp.float64, device=device),
                xp.full(shape, 3.137500384243271e-58, dtype=xp.float64, device=device),
                xp.full(shape, 2.1910021879469015e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.5186869891760661e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.3280903945053413e-56, dtype=xp.float64, device=device),
                xp.full(shape, 4.5625693571160565e-24, dtype=xp.float64, device=device),
                xp.full(shape, 3.1625320859941966e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.836709923159824e-40, dtype=xp.float64, device=device),
                xp.full(shape, 6.090917798936215e-24, dtype=xp.float64, device=device),
                xp.full(shape, 4.221902499355025e-24, dtype=xp.float64, device=device),
                xp.full(shape, 3.673419846319648e-40, dtype=xp.float64, device=device),
                xp.full(shape, 2.58687456030994e-19, dtype=xp.float64, device=device),
                xp.full(shape, 1.7930848079410832e-19, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2037062152420223e-35, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.16825821377888e-19, dtype=xp.float64, device=device),
                xp.full(shape, 2.1960692481667193e-19, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4074124304840445e-35, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1900133436050536e-18, dtype=xp.float64, device=device),
                xp.full(shape, 8.248543939485563e-19, dtype=xp.float64, device=device),
                xp.full(shape, 3.412564550372343e-51, dtype=xp.float64, device=device),
                xp.full(shape, 1.3908811405004106e-18, dtype=xp.float64, device=device),
                xp.full(shape, 9.640853410318608e-19, dtype=xp.float64, device=device),
                xp.full(shape, -9.629649721936178e-35, dtype=xp.float64, device=device),
                xp.full(shape, 2.517454441530675e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.744966448335099e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.4408231896947874e-50, dtype=xp.float64, device=device),
                xp.full(shape, 2.1568281609151345e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4949993586906175e-17, dtype=xp.float64, device=device),
                xp.full(shape, 5.183869721948792e-50, dtype=xp.float64, device=device),
                xp.full(shape, 3.200724667528236e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.218573279045865e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5407439555097885e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.914598812628011e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.7133931299964158e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5407439555097885e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.2802421014864327e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.6599849253192415e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.067098334452397e-49, dtype=xp.float64, device=device),
                xp.full(shape, 1.421326764989463e-16, dtype=xp.float64, device=device),
                xp.full(shape, 9.851886398068343e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6756415370850406e-48, dtype=xp.float64, device=device),
                xp.full(shape, 4.077773574780353e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.826497256320851e-16, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4685886693084047e-48, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.492082870260096e-16, dtype=xp.float64, device=device),
                xp.full(shape, 3.113674576362413e-16, dtype=xp.float64, device=device),
                xp.full(shape, 8.490719269883319e-48, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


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
        (xp.astype(i2, xp.uint64))
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1l = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.astype(i2, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2h = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 128, dtype=xp.uint64, device=device))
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
            (xp.full(shape, 128, dtype=xp.uint64, device=device))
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
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp, (M) == (xp.full(shape, 2047, dtype=xp.int64, device=device))
    )
    if xp.any(cond):
        hi[0] = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, hi: (
                (hi[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            hi[0],
            ...,
            shape=shape,
            hi=hi,
        )
        lo[0] = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, lo: (
                (lo[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            lo[0],
            ...,
            shape=shape,
            lo=lo,
        )
        _d = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, M: utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((M) - (xp.full(shape, 1, dtype=xp.int64, device=device)))
                    << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            _d,
            ...,
            shape=shape,
            M=M,
        )

    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def q_2[Shape: tuple[int, ...], Device: utils.Device](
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
        xp.full(shape, 0.000198412702925094, dtype=xp.float64, device=device),
        zh,
        xp.full(shape, 0.0013888890379584226, dtype=xp.float64, device=device),
    )
    q = utils.mul_add_float64(
        xp, q, z, xp.full(shape, 0.008333333333333333, dtype=xp.float64, device=device)
    )
    q = utils.mul_add_float64(
        xp, q, z, xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device)
    )
    a_mul(xp, shape, device, hi, lo, q, z)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t,
        xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t[0]
    lo[0] = (lo[0]) + (
        (t) + (xp.full(shape, 9.251858539246562e-18, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], zh, zl)
    lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t_0 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t_0,
        xp.full(shape, 0.5, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t_0[0]
    lo[0] = (lo[0]) + (t)
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], zh, zl)
    lo_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t_0_1 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t_0_1,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t_0_1[0]
    lo[0] = (lo[0]) + (t)
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], zh, zl)
    lo_t_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t_0_1_2 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t_0_1_2,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t_0_1_2[0]
    lo[0] = (lo[0]) + (t)


def exp_2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[utils.ShapedArray[Shape, Device, utils.float64]],
    lo: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> None:
    x = utils._copy_array(xp, x)
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k = xp.round((x) * (xp.full(shape, 4096.0, dtype=xp.float64, device=device)))
    yh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yh = utils.mul_add_float64(
        xp, -(k), xp.full(shape, 0.000244140625, dtype=xp.float64, device=device), x
    )
    hi_yh: list[utils.ShapedArray[Shape, Device, utils.float64]]
    hi_yh = [yh]
    lo_yl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_yl = [yl]
    s_mul(
        xp,
        shape,
        device,
        hi_yh,
        lo_yl,
        yh,
        xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
        xp.full(shape, 2.3190468138462996e-17, dtype=xp.float64, device=device),
    )
    yh = hi_yh[0]
    yl = lo_yl[0]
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
        (xp.astype(i2, xp.uint64))
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1l = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.astype(i2, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2h = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 128, dtype=xp.uint64, device=device))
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
            (xp.full(shape, 128, dtype=xp.uint64, device=device))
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
    q_2(xp, shape, device, hi_qh, lo_ql, yh, yl)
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
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp, (M) == (xp.full(shape, 2047, dtype=xp.int64, device=device))
    )
    if xp.any(cond):
        hi[0] = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, hi: (
                (hi[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            hi[0],
            ...,
            shape=shape,
            hi=hi,
        )
        lo[0] = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, lo: (
                (lo[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            lo[0],
            ...,
            shape=shape,
            lo=lo,
        )
        _d = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, M: utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((M) - (xp.full(shape, 1, dtype=xp.int64, device=device)))
                    << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            _d,
            ...,
            shape=shape,
            M=M,
        )

    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def exp2m1_fast_tiny[Shape: tuple[int, ...], Device: utils.Device](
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
    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x4 = (x2) * (x2)
    c8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c8 = utils.mul_add_float64(
        xp,
        xp.full(shape, 1.0179912590809149e-7, dtype=xp.float64, device=device),
        x,
        xp.full(shape, 1.321548690146947e-6, dtype=xp.float64, device=device),
    )
    c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c6 = utils.mul_add_float64(
        xp,
        xp.full(shape, 1.525273353654919e-5, dtype=xp.float64, device=device),
        x,
        xp.full(shape, 0.00015403530393357304, dtype=xp.float64, device=device),
    )
    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c4 = utils.mul_add_float64(
        xp,
        xp.full(shape, 0.0013333558146444934, dtype=xp.float64, device=device),
        x,
        xp.full(shape, 0.009618129107628479, dtype=xp.float64, device=device),
    )
    c8 = utils.mul_add_float64(
        xp,
        xp.full(shape, 7.055252991927373e-9, dtype=xp.float64, device=device),
        x2,
        c8,
    )
    c4 = utils.mul_add_float64(xp, c6, x2, c4)
    c4 = utils.mul_add_float64(xp, c8, x4, c4)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a_mul(xp, shape, device, h, l, c4, x)
    lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t,
        xp.full(shape, 0.055504108664821576, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t[0]
    l[0] = (l[0]) + (t)
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t_0 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t_0,
        xp.full(shape, 0.24022650695910072, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t_0[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, -9.496310139986098e-18, dtype=xp.float64, device=device))
    )
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    lo_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
    lo_t_0_1 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t_0_1,
        xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t_0_1[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, 2.3192061105416476e-17, dtype=xp.float64, device=device))
    )
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    out = (xp.full(shape, 1.768181277393352e-20, dtype=xp.float64, device=device)) * (
        h[0]
    )
    return out
    return out


def exp2m1_fast[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[utils.ShapedArray[Shape, Device, utils.float64]],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
    tiny: utils.ShapedArray[Shape, Device, utils.int32],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    tiny = utils._copy_array(xp, tiny)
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
            lambda shape, tiny: utils._cast_bool(
                xp, (tiny) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            tiny=tiny,
        )
        if xp.any(cond):
            impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, h, l, x: exp2m1_fast_tiny(xp, shape, device, h, l, x),
                impure,
                ...,
                shape=shape,
                h=h,
                l=l,
                x=x,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, x: s_mul(
                xp,
                shape,
                device,
                h,
                l,
                x,
                xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
                xp.full(shape, 2.3190468138462996e-17, dtype=xp.float64, device=device),
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            x=x,
        )
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l: exp_1(xp, shape, device, h, l, h[0], l[0]),
            ...,
            shape=shape,
            h=h,
            l=l,
        )
        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp, (x) >= (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0: cond_0,
            cond_0_0,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_0):
            lo_u: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_u = [u]
            utils._apply_where_unit_with_out(
                xp,
                cond_0_0,
                lambda shape, h, lo_u: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_u,
                    h[0],
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                ),
                ...,
                shape=shape,
                h=h,
                lo_u=lo_u,
            )
            u = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, lo_u: lo_u[0],
                u,
                ...,
                shape=shape,
                lo_u=lo_u,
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
            lambda shape, cond_0: ~(cond_0),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_0_1):
            lo_u_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_u_0 = [u]
            utils._apply_where_unit_with_out(
                xp,
                cond_0_0_1,
                lambda shape, h, lo_u_0: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_u_0,
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                    h[0],
                ),
                ...,
                shape=shape,
                h=h,
                lo_u_0=lo_u_0,
            )
            u = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, lo_u_0: lo_u_0[0],
                u,
                ...,
                shape=shape,
                lo_u_0=lo_u_0,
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
        l[0] = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, u: (l[0]) + (u),
            l[0],
            ...,
            shape=shape,
            l=l,
            u=u,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (xp.full(shape, 5.327043144841498e-22, dtype=xp.float64, device=device))
                * (h[0])
            ),
            out,
            ...,
            shape=shape,
            h=h,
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
    print("not all control flow returned in exp2m1_fast\n", end="")
    raise RuntimeError()


def exp2m1_accurate_tiny[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    c: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b = xp.full(shape, 59, dtype=xp.int32, device=device)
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
                lambda shape, a, b: utils._cast_bool(
                    xp,
                    ((a) + (xp.full(shape, 1, dtype=xp.int32, device=device))) == (b),
                ),
                cond,
                ...,
                shape=shape,
                a=a,
                b=b,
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
            c = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, a, b: (
                    ((a) + (b)) // (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                c,
                ...,
                shape=shape,
                a=a,
                b=b,
            )
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, x: utils._cast_bool(
                    xp,
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 256, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(c, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                    <= (x),
                ),
                cond_0,
                ...,
                shape=shape,
                c=c,
                x=x,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cond_0: cond_0,
                cond_0_0,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_0):
                a = utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, c: c, a, ..., shape=shape, c=c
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
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cond_0: ~(cond_0),
                cond_0_0_1,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_0_1):
                b = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, c: c, b, ..., shape=shape, c=c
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

        if xp.all(r_break):
            break

    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, a: utils._cast_bool(
                xp,
                (x)
                == (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 256, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        ),
                    )
                ),
            ),
            cond_0_1,
            ...,
            shape=shape,
            x=x,
            a=a,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, a: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (
                                (xp.full(shape, 256, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                            )
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (
                                (xp.full(shape, 256, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                            )
                            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                a=a,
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
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
        )
        x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2: (x2) * (x2),
            x4,
            ...,
            shape=shape,
            x2=x2,
        )
        c13: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c13 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils.mul_add_float64(
                xp,
                xp.full(shape, 6.779360276982027e-14, dtype=xp.float64, device=device),
                x,
                xp.full(shape, 1.3691496662690397e-12, dtype=xp.float64, device=device),
            ),
            c13,
            ...,
            shape=shape,
            x=x,
        )
        c11: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c11 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils.mul_add_float64(
                xp,
                xp.full(shape, 2.56784358907723e-11, dtype=xp.float64, device=device),
                x,
                xp.full(shape, 4.4455382716893877e-10, dtype=xp.float64, device=device),
            ),
            c11,
            ...,
            shape=shape,
            x=x,
        )
        c13 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2, c13: utils.mul_add_float64(
                xp,
                xp.full(shape, 3.1191452583847997e-15, dtype=xp.float64, device=device),
                x2,
                c13,
            ),
            c13,
            ...,
            shape=shape,
            x2=x2,
            c13=c13,
        )
        hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h = [h]
        lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h, lo_l, x, c11, x2, c13, x4: fast_two_sum(
                xp,
                shape,
                device,
                hi_h,
                lo_l,
                xp.full(shape, 1.0178086009239721e-7, dtype=xp.float64, device=device),
                (
                    (
                        (
                            xp.full(
                                shape,
                                7.054911620801671e-9,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (x)
                    )
                    + ((c11) * (x2))
                )
                + ((c13) * (x4)),
            ),
            ...,
            shape=shape,
            hi_h=hi_h,
            lo_l=lo_l,
            x=x,
            c11=c11,
            x2=x2,
            c13=c13,
            x4=x4,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h: hi_h[0],
            h,
            ...,
            shape=shape,
            hi_h=hi_h,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l: lo_l[0],
            l,
            ...,
            shape=shape,
            lo_l=lo_l,
        )
        hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0 = [h]
        lo_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0, lo_l_0, x, h, l: s_mul(
                xp, shape, device, hi_h_0, lo_l_0, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0=hi_h_0,
            lo_l_0=lo_l_0,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0: hi_h_0[0],
            h,
            ...,
            shape=shape,
            hi_h_0=hi_h_0,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0: lo_l_0[0],
            l,
            ...,
            shape=shape,
            lo_l_0=lo_l_0,
        )
        hi_h_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1 = [h]
        lo_t: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1, lo_t, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1,
                lo_t,
                xp.full(shape, 1.321548679014431e-6, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1=hi_h_0_1,
            lo_t=lo_t,
            h=h,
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
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t: lo_t[0],
            t,
            ...,
            shape=shape,
            lo_t=lo_t,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (l) + (t),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2 = [h]
        lo_l_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2, lo_l_0_1, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2, lo_l_0_1, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2=hi_h_0_1_2,
            lo_l_0_1=lo_l_0_1,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2: hi_h_0_1_2[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2=hi_h_0_1_2,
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
        hi_h_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3 = [h]
        lo_t_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3, lo_t_0, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3,
                lo_t_0,
                xp.full(shape, 1.5252733804059841e-5, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3=hi_h_0_1_2_3,
            lo_t_0=lo_t_0,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3: hi_h_0_1_2_3[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3=hi_h_0_1_2_3,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0: lo_t_0[0],
            t,
            ...,
            shape=shape,
            lo_t_0=lo_t_0,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -8.040883904075278e-22,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3_4 = [h]
        lo_l_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4, lo_l_0_1_2, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2_3_4, lo_l_0_1_2, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4=hi_h_0_1_2_3_4,
            lo_l_0_1_2=lo_l_0_1_2,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4: hi_h_0_1_2_3_4[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4=hi_h_0_1_2_3_4,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2: lo_l_0_1_2[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2=lo_l_0_1_2,
        )
        hi_h_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3_4_5 = [h]
        lo_t_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5, lo_t_0_1, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5,
                lo_t_0_1,
                xp.full(shape, 0.0001540353039338161, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5=hi_h_0_1_2_3_4_5,
            lo_t_0_1=lo_t_0_1,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5: hi_h_0_1_2_3_4_5[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5=hi_h_0_1_2_3_4_5,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1: lo_t_0_1[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1=lo_t_0_1,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            1.1783588001919348e-20,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3_4_5_6 = [h]
        lo_l_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2_3 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6, lo_l_0_1_2_3, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2_3_4_5_6, lo_l_0_1_2_3, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6=hi_h_0_1_2_3_4_5_6,
            lo_l_0_1_2_3=lo_l_0_1_2_3,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6: hi_h_0_1_2_3_4_5_6[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6=hi_h_0_1_2_3_4_5_6,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3: lo_l_0_1_2_3[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3=lo_l_0_1_2_3,
        )
        hi_h_0_1_2_3_4_5_6_7: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3_4_5_6_7 = [h]
        lo_t_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1_2 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7, lo_t_0_1_2, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5_6_7,
                lo_t_0_1_2,
                xp.full(shape, 0.0013333558146428443, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7=hi_h_0_1_2_3_4_5_6_7,
            lo_t_0_1_2=lo_t_0_1_2,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7: hi_h_0_1_2_3_4_5_6_7[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7=hi_h_0_1_2_3_4_5_6_7,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2: lo_t_0_1_2[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2=lo_t_0_1_2,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            1.3928063887458134e-20,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3_4_5_6_7_8 = [h]
        lo_l_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2_3_4 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8, lo_l_0_1_2_3_4, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2_3_4_5_6_7_8, lo_l_0_1_2_3_4, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8=hi_h_0_1_2_3_4_5_6_7_8,
            lo_l_0_1_2_3_4=lo_l_0_1_2_3_4,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8: hi_h_0_1_2_3_4_5_6_7_8[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8=hi_h_0_1_2_3_4_5_6_7_8,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4: lo_l_0_1_2_3_4[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4=lo_l_0_1_2_3_4,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h_0_1_2_3_4_5_6_7_8_9 = [h]
        lo_t_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1_2_3 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9, lo_t_0_1_2_3, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5_6_7_8_9,
                lo_t_0_1_2_3,
                xp.full(shape, 0.009618129107628477, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9=hi_h_0_1_2_3_4_5_6_7_8_9,
            lo_t_0_1_2_3=lo_t_0_1_2_3,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9: hi_h_0_1_2_3_4_5_6_7_8_9[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9=hi_h_0_1_2_3_4_5_6_7_8_9,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3: lo_t_0_1_2_3[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3=lo_t_0_1_2_3,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            2.8324606793531896e-19,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10 = [h]
        lo_l_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2_3_4_5 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10, lo_l_0_1_2_3_4_5, x, h, l: s_mul(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5_6_7_8_9_10,
                lo_l_0_1_2_3_4_5,
                x,
                h,
                l,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10=hi_h_0_1_2_3_4_5_6_7_8_9_10,
            lo_l_0_1_2_3_4_5=lo_l_0_1_2_3_4_5,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10: hi_h_0_1_2_3_4_5_6_7_8_9_10[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10=hi_h_0_1_2_3_4_5_6_7_8_9_10,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5: lo_l_0_1_2_3_4_5[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5=lo_l_0_1_2_3_4_5,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11 = [h]
        lo_t_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1_2_3_4 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11, lo_t_0_1_2_3_4, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11,
                    lo_t_0_1_2_3_4,
                    xp.full(
                        shape, 0.05550410866482158, dtype=xp.float64, device=device
                    ),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11=hi_h_0_1_2_3_4_5_6_7_8_9_10_11,
            lo_t_0_1_2_3_4=lo_t_0_1_2_3_4,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11=hi_h_0_1_2_3_4_5_6_7_8_9_10_11,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4: lo_t_0_1_2_3_4[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4=lo_t_0_1_2_3_4,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -3.165822290397403e-18,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12 = [h]
        lo_l_0_1_2_3_4_5_6: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2_3_4_5_6 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12, lo_l_0_1_2_3_4_5_6, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lo_l_0_1_2_3_4_5_6,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12,
            lo_l_0_1_2_3_4_5_6=lo_l_0_1_2_3_4_5_6,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6: lo_l_0_1_2_3_4_5_6[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6=lo_l_0_1_2_3_4_5_6,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = [h]
        lo_t_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1_2_3_4_5 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13, lo_t_0_1_2_3_4_5, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lo_t_0_1_2_3_4_5,
                    xp.full(
                        shape, 0.24022650695910072, dtype=xp.float64, device=device
                    ),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            lo_t_0_1_2_3_4_5=lo_t_0_1_2_3_4_5,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4_5: lo_t_0_1_2_3_4_5[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4_5=lo_t_0_1_2_3_4_5,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -9.493931253182943e-18,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = [h]
        lo_l_0_1_2_3_4_5_6_7: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2_3_4_5_6_7 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14, lo_l_0_1_2_3_4_5_6_7, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lo_l_0_1_2_3_4_5_6_7,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
            lo_l_0_1_2_3_4_5_6_7=lo_l_0_1_2_3_4_5_6_7,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6_7: lo_l_0_1_2_3_4_5_6_7[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6_7=lo_l_0_1_2_3_4_5_6_7,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = [h]
        lo_t_0_1_2_3_4_5_6: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_t_0_1_2_3_4_5_6 = [t]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15, lo_t_0_1_2_3_4_5_6, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lo_t_0_1_2_3_4_5_6,
                    xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
            lo_t_0_1_2_3_4_5_6=lo_t_0_1_2_3_4_5_6,
            h=h,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
        )
        t = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4_5_6: lo_t_0_1_2_3_4_5_6[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4_5_6=lo_t_0_1_2_3_4_5_6,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape, 2.3190468138463e-17, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: list[
            utils.ShapedArray[Shape, Device, utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = [h]
        lo_l_0_1_2_3_4_5_6_7_8: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l_0_1_2_3_4_5_6_7_8 = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16, lo_l_0_1_2_3_4_5_6_7_8, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    lo_l_0_1_2_3_4_5_6_7_8,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
            lo_l_0_1_2_3_4_5_6_7_8=lo_l_0_1_2_3_4_5_6_7_8,
            x=x,
            h=h,
            l=l,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6_7_8: lo_l_0_1_2_3_4_5_6_7_8[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6_7_8=lo_l_0_1_2_3_4_5_6_7_8,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l: (h) + (l),
            out,
            ...,
            shape=shape,
            h=h,
            l=l,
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
    print("not all control flow returned in exp2m1_accurate_tiny\n", end="")
    raise RuntimeError()


def exp2m1_accurate[Shape: tuple[int, ...], Device: utils.Device](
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
    ux: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ux = utils._view_float64_as_uint64(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (ux) & (xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device))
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
            lambda shape, ax: utils._cast_bool(
                xp,
                (ax)
                <= (
                    xp.full(shape, 4593671619917905920, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: exp2m1_accurate_tiny(xp, shape, device, x),
                impure,
                ...,
                shape=shape,
                x=x,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        c: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            a,
            ...,
            shape=shape,
        )
        b = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 93, dtype=xp.int32, device=device),
            b,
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
                    lambda shape, a, b: utils._cast_bool(
                        xp,
                        ((a) + (xp.full(shape, 1, dtype=xp.int32, device=device)))
                        == (b),
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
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
                c = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: (
                        ((a) + (b))
                        // (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    c,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )
                cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, c, x: utils._cast_bool(
                        xp,
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 433, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(c, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        <= (x),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    c=c,
                    x=x,
                )
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_0):
                    a = utils._apply_where_with_out(
                        xp, cond_0_0, lambda shape, c: c, a, ..., shape=shape, c=c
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
                cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_0_1):
                    b = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda shape, c: c, b, ..., shape=shape, c=c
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
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, a: utils._cast_bool(
                xp,
                (x)
                == (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 433, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        ),
                    )
                ),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            x=x,
            a=a,
        )
        if xp.any(cond_0_1_2):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, a: (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (
                                (xp.full(shape, 433, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                            )
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (
                                (xp.full(shape, 433, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                            )
                            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                a=a,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
        hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        hi_h = [h]
        lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        lo_l = [l]
        utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h, lo_l, x: exp_2(xp, shape, device, hi_h, lo_l, x),
            ...,
            shape=shape,
            hi_h=hi_h,
            lo_l=lo_l,
            x=x,
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h: hi_h[0],
            h,
            ...,
            shape=shape,
            hi_h=hi_h,
        )
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l: lo_l[0],
            l,
            ...,
            shape=shape,
            lo_l=lo_l,
        )
        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp, (x) >= (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2):
            hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0 = [h]
            lo_u: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_u = [u]
            utils._apply_where_unit_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, hi_h_0, lo_u, h: fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0,
                    lo_u,
                    h,
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                ),
                ...,
                shape=shape,
                hi_h_0=hi_h_0,
                lo_u=lo_u,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, hi_h_0: hi_h_0[0],
                h,
                ...,
                shape=shape,
                hi_h_0=hi_h_0,
            )
            u = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, lo_u: lo_u[0],
                u,
                ...,
                shape=shape,
                lo_u=lo_u,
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
        cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3):
            hi_h_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            hi_h_0_1 = [h]
            lo_u_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            lo_u_0 = [u]
            utils._apply_where_unit_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, hi_h_0_1, lo_u_0, h: fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1,
                    lo_u_0,
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                    h,
                ),
                ...,
                shape=shape,
                hi_h_0_1=hi_h_0_1,
                lo_u_0=lo_u_0,
                h=h,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, hi_h_0_1: hi_h_0_1[0],
                h,
                ...,
                shape=shape,
                hi_h_0_1=hi_h_0_1,
            )
            u = utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, lo_u_0: lo_u_0[0],
                u,
                ...,
                shape=shape,
                lo_u_0=lo_u_0,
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
        l = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, u: (l) + (u),
            l,
            ...,
            shape=shape,
            l=l,
            u=u,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l: (h) + (l),
            out,
            ...,
            shape=shape,
            h=h,
            l=l,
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
    print("not all control flow returned in exp2m1_accurate\n", end="")
    raise RuntimeError()


def exp2m1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded exp2m1 function for binary64 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp2m1_impl(xp, shape, device, x)
    return out


def exp2m1_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ux: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ux = utils._view_float64_as_uint64(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (ux) & (xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device))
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
            lambda shape, ux: utils._cast_bool(
                xp,
                (ux)
                >= (
                    xp.full(shape, 13856168678535462912, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            ux=ux,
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
                lambda shape, ux: utils._cast_bool(
                    xp,
                    ((ux) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                    == (xp.full(shape, 4095, dtype=xp.uint64, device=device)),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ux, x: xp.where(
                        utils._cast_bool(
                            xp,
                            (ux)
                            > (
                                xp.full(
                                    shape,
                                    18442240474082181120,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        (x) + (x),
                        xp.full(shape, -1.0, dtype=xp.float64, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
                    ux=ux,
                    x=x,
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
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, -1.0, dtype=xp.float64, device=device),
                out,
                ...,
                shape=shape,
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
            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    >= (
                        xp.full(
                            shape, 4652218415073722368, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ux: utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                        == (xp.full(shape, 2047, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                if xp.any(cond_0_1_2):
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

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (
                        (
                            xp.full(
                                shape,
                                1.7976931348623157e308,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x)
                            * (
                                xp.full(
                                    shape,
                                    1.9490628022799996e289,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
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

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ax: utils._cast_bool(
                        xp,
                        (ax)
                        <= (
                            xp.full(
                                shape,
                                4377589537808310861,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2_0):
                    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    cond_0_1_2_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, ax: utils._cast_bool(
                            xp,
                            (ax)
                            <= (
                                xp.full(
                                    shape,
                                    4138808057553485824,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3):
                        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros(shape, dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: utils._cast_bool(
                                xp,
                                (x)
                                == (
                                    xp.full(shape, 0.0, dtype=xp.float64, device=device)
                                ),
                            ),
                            cond_0_1_2_3_4,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        if xp.any(cond_0_1_2_3_4):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, x: x,
                                out,
                                ...,
                                shape=shape,
                                x=x,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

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

                        cond_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        x = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: (
                                (x)
                                * (
                                    xp.full(
                                        shape,
                                        8.112963841460668e31,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            ),
                            x,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        hi_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        hi_h = [h]
                        lo_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        lo_l = [l]
                        utils._apply_where_unit_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, hi_h, lo_l, x: a_mul(
                                xp,
                                shape,
                                device,
                                hi_h,
                                lo_l,
                                xp.full(
                                    shape,
                                    0.6931471805599453,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                            ),
                            ...,
                            shape=shape,
                            hi_h=hi_h,
                            lo_l=lo_l,
                            x=x,
                        )
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, hi_h: hi_h[0],
                            h,
                            ...,
                            shape=shape,
                            hi_h=hi_h,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, lo_l: lo_l[0],
                            l,
                            ...,
                            shape=shape,
                            lo_l=lo_l,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x, l: utils.mul_add_float64(
                                xp,
                                xp.full(
                                    shape,
                                    2.3190468138462996e-17,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                                l,
                            ),
                            l,
                            ...,
                            shape=shape,
                            x=x,
                            l=l,
                        )
                        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        h2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h, l: (h) + (l),
                            h2,
                            ...,
                            shape=shape,
                            h=h,
                            l=l,
                        )
                        h2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h2: (
                                (h2)
                                * (
                                    xp.full(
                                        shape,
                                        1.232595164407831e-32,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            ),
                            h2,
                            ...,
                            shape=shape,
                            h2=h2,
                        )
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h2, h: utils.mul_add_float64(
                                xp,
                                -(h2),
                                xp.full(
                                    shape,
                                    8.112963841460668e31,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                h,
                            ),
                            h,
                            ...,
                            shape=shape,
                            h2=h2,
                            h=h,
                        )
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h, l: (h) + (l),
                            h,
                            ...,
                            shape=shape,
                            h=h,
                            l=l,
                        )
                        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        res = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h, h2: utils.mul_add_float64(
                                xp,
                                h,
                                xp.full(
                                    shape,
                                    1.232595164407831e-32,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                h2,
                            ),
                            res,
                            ...,
                            shape=shape,
                            h=h,
                            h2=h2,
                        )
                        cond_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, res: res,
                            out,
                            ...,
                            shape=shape,
                            res=res,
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

                    cond_0_1_2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            shape, dtype=xp.int32, device=device
                        )
                        b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            shape, dtype=xp.int32, device=device
                        )
                        c: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            shape, dtype=xp.int32, device=device
                        )
                        a = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, 0, dtype=xp.int32, device=device
                            ),
                            a,
                            ...,
                            shape=shape,
                        )
                        b = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, 56, dtype=xp.int32, device=device
                            ),
                            b,
                            ...,
                            shape=shape,
                        )
                        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                            shape, dtype=xp.bool, device=device
                        )
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros(shape, dtype=xp.bool, device=device)
                        )
                        cond_nobreak = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            cond_nobreak,
                            ...,
                            shape=shape,
                        )
                        while True:
                            if xp.any(cond_nobreak):
                                cond_0_1_2_3_4_0_1: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, a, b: utils._cast_bool(
                                        xp,
                                        (
                                            (a)
                                            + (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (b),
                                    ),
                                    cond_0_1_2_3_4_0_1,
                                    ...,
                                    shape=shape,
                                    a=a,
                                    b=b,
                                )
                                if xp.any(cond_0_1_2_3_4_0_1):
                                    r_break = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1,
                                        lambda shape: xp.full(
                                            shape, True, dtype=xp.bool, device=device
                                        ),
                                        r_break,
                                        ...,
                                        shape=shape,
                                    )
                                    if xp.all(r_break):
                                        break

                                    cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_0_1,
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
                                c = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, a, b: (
                                        ((a) + (b))
                                        // (
                                            xp.full(
                                                shape, 2, dtype=xp.int32, device=device
                                            )
                                        )
                                    ),
                                    c,
                                    ...,
                                    shape=shape,
                                    a=a,
                                    b=b,
                                )
                                cond_0_1_2_3_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, c, x: utils._cast_bool(
                                        xp,
                                        (
                                            utils._index_array(
                                                xp,
                                                utils.Constant.eval(xp, device, clut),
                                                (
                                                    xp.full(
                                                        shape,
                                                        712,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(c, xp.uint64))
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
                                        )
                                        <= (x),
                                    ),
                                    cond_0_1_2_3_0_0,
                                    ...,
                                    shape=shape,
                                    c=c,
                                    x=x,
                                )
                                cond_0_1_2_3_4_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, cond_0_1_2_3_0_0: cond_0_1_2_3_0_0,
                                    cond_0_1_2_3_4_0_1_2,
                                    ...,
                                    shape=shape,
                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                )
                                if xp.any(cond_0_1_2_3_4_0_1_2):
                                    a = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1_2,
                                        lambda shape, c: c,
                                        a,
                                        ...,
                                        shape=shape,
                                        c=c,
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
                                cond_0_1_2_3_4_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, cond_0_1_2_3_0_0: ~(cond_0_1_2_3_0_0),
                                    cond_0_1_2_3_4_0_1_2_3,
                                    ...,
                                    shape=shape,
                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                )
                                if xp.any(cond_0_1_2_3_4_0_1_2_3):
                                    b = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1_2_3,
                                        lambda shape, c: c,
                                        b,
                                        ...,
                                        shape=shape,
                                        c=c,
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

                            if xp.all(r_break):
                                break

                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1_2_3_4: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x, a: utils._cast_bool(
                                xp,
                                (x)
                                == (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                shape,
                                                712,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (xp.astype(a, xp.uint64))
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
                            cond_0_1_2_3_4_0_1_2_3_4,
                            ...,
                            shape=shape,
                            x=x,
                            a=a,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape, a: (
                                    (
                                        utils._index_array(
                                            xp,
                                            utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        712,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(a, xp.uint64))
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
                                                        712,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(a, xp.uint64))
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
                                a=a,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0_1_2_3_4,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        hi_h_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        hi_h_0 = [h]
                        lo_l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                        lo_l_0 = [l]
                        utils._apply_where_unit_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, hi_h_0, lo_l_0, x: a_mul(
                                xp,
                                shape,
                                device,
                                hi_h_0,
                                lo_l_0,
                                xp.full(
                                    shape,
                                    0.6931471805599453,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                            ),
                            ...,
                            shape=shape,
                            hi_h_0=hi_h_0,
                            lo_l_0=lo_l_0,
                            x=x,
                        )
                        h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, hi_h_0: hi_h_0[0],
                            h,
                            ...,
                            shape=shape,
                            hi_h_0=hi_h_0,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, lo_l_0: lo_l_0[0],
                            l,
                            ...,
                            shape=shape,
                            lo_l_0=lo_l_0,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x, l: utils.mul_add_float64(
                                xp,
                                xp.full(
                                    shape,
                                    2.3190468138462996e-17,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                                l,
                            ),
                            l,
                            ...,
                            shape=shape,
                            x=x,
                            l=l,
                        )
                        l = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, l, x: (
                                (l)
                                + (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                0.24022650695910072,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        * (x)
                                    )
                                    * (x)
                                )
                            ),
                            l,
                            ...,
                            shape=shape,
                            l=l,
                            x=x,
                        )
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, h, l: (h) + (l),
                            out,
                            ...,
                            shape=shape,
                            h=h,
                            l=l,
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

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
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
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: utils._cast_bool(
                xp,
                ((ux) << (xp.full(shape, 17, dtype=xp.uint64, device=device)))
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0_1_2_3_4_5):
            i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            i = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x: xp.astype(xp.floor(x), xp.int32),
                i,
                ...,
                shape=shape,
                x=x,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x, i: (
                    (
                        (utils._cast_bool(xp, (x) == (xp.astype(i, xp.float64))))
                        & (
                            utils._cast_bool(
                                xp,
                                (xp.full(shape, -53, dtype=xp.int32, device=device))
                                <= (i),
                            )
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (i) <= (xp.full(shape, 53, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                x=x,
                i=i,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, i: xp.where(
                        utils._cast_bool(
                            xp,
                            (i) >= (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        xp.astype(
                            (
                                (xp.full(shape, 1, dtype=xp.uint64, device=device))
                                << (xp.astype(i, xp.uint64))
                            )
                            - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            xp.float64,
                        ),
                        (xp.full(shape, -1.0, dtype=xp.float64, device=device))
                        + (
                            utils._ldexp_float64(
                                xp,
                                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                                i,
                            )
                        ),
                    ),
                    out,
                    ...,
                    shape=shape,
                    i=i,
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

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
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
        err: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h_h: list[utils.ShapedArray[Shape, Device, utils.float64]]
        h_h = [h_0]
        l_l: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_l = [l_0]
        impure = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_h, l_l, x, ax: exp2m1_fast(
                xp,
                shape,
                device,
                h_h,
                l_l,
                x,
                xp.astype(
                    utils._cast_bool(
                        xp,
                        (ax)
                        <= (
                            xp.full(
                                shape,
                                4593671619917905920,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    xp.int32,
                ),
            ),
            impure,
            ...,
            shape=shape,
            h_h=h_h,
            l_l=l_l,
            x=x,
            ax=ax,
        )
        h_0 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h_h: h_h[0], h_0, ..., shape=shape, h_h=h_h
        )
        l_0 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, l_l: l_l[0], l_0, ..., shape=shape, l_l=l_l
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
            lambda shape, h_0, l_0, err: (h_0) + ((l_0) - (err)),
            left,
            ...,
            shape=shape,
            h_0=h_0,
            l_0=l_0,
            err=err,
        )
        right: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        right = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_0, l_0, err: (h_0) + ((l_0) + (err)),
            right,
            ...,
            shape=shape,
            h_0=h_0,
            l_0=l_0,
            err=err,
        )
        cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, left, right: utils._cast_bool(xp, (left) == (right)),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            left=left,
            right=right,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, left: left,
                out,
                ...,
                shape=shape,
                left=left,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6,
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
            lambda shape, x: exp2m1_accurate(xp, shape, device, x),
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
    print("not all control flow returned in cr_exp2m1\n", end="")
    raise RuntimeError()
