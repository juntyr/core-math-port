# Correctly-rounded binary64 arcsine function.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/7f0987882e2412620af1da1f9dc9b909fdc88aed/src/binary64/asin/asin.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["asin"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[431]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -6.79610372051828e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, -1.634582362244256e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, 3.726947147046568e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, -7.991079068461731e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -8.751431529719663e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -1.892797870777425e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -4.200094003347509e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0050772696461588e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, 9.411189816295473e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 6.516678136069013e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5712707523615624e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, 4.709410940561677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3438641936579467e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, 1.0420901929280035e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, -4.048903774929669e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4708616952297345e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, -3.256590703364977e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -3.306060980481491e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, 1.4073856984728024e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, -4.818344793633662e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9843248405890562e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, -6.609754468748431e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, 1.7645047084336677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, -2.789637954769834e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, 4.05538698618757e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 1.8365300348428844e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 1.8546939997825006e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, -4.098730993704711e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -4.248691367830441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2291693337075465e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -6.116918166452386e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.251858539842912e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.075, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755122382264164e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.044642857142857144, dtype=xp.float64, device=device),
                xp.full(shape, -3.892844186564838e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.030381944444440517, dtype=xp.float64, device=device),
                xp.full(shape, 1.4675605165000499e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.149119332890821e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.1491193328908213e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6543612251060552e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.7077206862451724e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.7077206862451727e-8, dtype=xp.float64, device=device),
                xp.full(shape, -6.374746099410145e-41, dtype=xp.float64, device=device),
                xp.full(shape, 1.5728569292736223e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.5728569292736287e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.3234889800848441e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.952153011168167e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.95215301116821e-7, dtype=xp.float64, device=device),
                xp.full(shape, -4.109769340539622e-40, dtype=xp.float64, device=device),
                xp.full(shape, 4.280976477120543e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.2809764771206737e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.272035621321839e-39, dtype=xp.float64, device=device),
                xp.full(shape, 1.5975474262748178e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.5975474262754973e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.9876285236124217e-38, dtype=xp.float64, device=device),
                xp.full(shape, 1.7881393431759567e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.788139343271248e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.087620150684472e-37, dtype=xp.float64, device=device),
                xp.full(shape, 3.046150971890029e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.046150972361118e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6940658945086003e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.297794305487601e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.297794311965344e-5, dtype=xp.float64, device=device),
                xp.full(shape, -6.776263578034402e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.00010763481001671434, dtype=xp.float64, device=device),
                xp.full(shape, 0.00010763481022454375, dtype=xp.float64, device=device),
                xp.full(shape, -6.776263578034402e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.0033260143335575236, dtype=xp.float64, device=device),
                xp.full(shape, 0.003326020465855661, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3907958395387223e-35, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.014693647353325203, dtype=xp.float64, device=device),
                xp.full(shape, 0.014694176139126642, dtype=xp.float64, device=device),
                xp.full(shape, -2.088670860122526e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.019643316477075002, dtype=xp.float64, device=device),
                xp.full(shape, 0.019644579957771267, dtype=xp.float64, device=device),
                xp.full(shape, -9.012863259990004e-35, dtype=xp.float64, device=device),
                xp.full(shape, 0.02454281786240139, dtype=xp.float64, device=device),
                xp.full(shape, 0.02454528242451394, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7663990512802885e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.02515936880750056, dtype=xp.float64, device=device),
                xp.full(shape, 0.025162023851425852, dtype=xp.float64, device=device),
                xp.full(shape, 8.632495344096942e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.02869829488520104, dtype=xp.float64, device=device),
                xp.full(shape, 0.02870223562751182, dtype=xp.float64, device=device),
                xp.full(shape, -2.596947303706955e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.02993389623219942, dtype=xp.float64, device=device),
                xp.full(shape, 0.029938368354472628, dtype=xp.float64, device=device),
                xp.full(shape, -3.005337275887711e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.03604596164296301, dtype=xp.float64, device=device),
                xp.full(shape, 0.03605377203166768, dtype=xp.float64, device=device),
                xp.full(shape, 9.920636807864318e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.04412391368975044, dtype=xp.float64, device=device),
                xp.full(shape, 0.04413824386807564, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0409160373485304e-34, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.05133124278218131, dtype=xp.float64, device=device),
                xp.full(shape, 0.051353811637605475, dtype=xp.float64, device=device),
                xp.full(shape, 3.4694469519536138e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.05755380074796938, dtype=xp.float64, device=device),
                xp.full(shape, 0.05758562212214113, dtype=xp.float64, device=device),
                xp.full(shape, 8.030697779203957e-35, dtype=xp.float64, device=device),
                xp.full(shape, 0.06206990721934187, dtype=xp.float64, device=device),
                xp.full(shape, 0.06210983232298361, dtype=xp.float64, device=device),
                xp.full(shape, -2.864891108246544e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.07371552337036429, dtype=xp.float64, device=device),
                xp.full(shape, 0.07378244857821148, dtype=xp.float64, device=device),
                xp.full(shape, -4.281228767365796e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.0824731502462773, dtype=xp.float64, device=device),
                xp.full(shape, 0.08256693217450291, dtype=xp.float64, device=device),
                xp.full(shape, -5.800545266499361e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.22701926203464254, dtype=xp.float64, device=device),
                xp.full(shape, 0.22901593474400364, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3395611233825316e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.32280770822479904, dtype=xp.float64, device=device),
                xp.full(shape, 0.32869451468275884, dtype=xp.float64, device=device),
                xp.full(shape, -5.320031207286819e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.45208132390987693, dtype=xp.float64, device=device),
                xp.full(shape, 0.46909734667874736, dtype=xp.float64, device=device),
                xp.full(shape, 6.584030156802473e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.4631883863152047, dtype=xp.float64, device=device),
                xp.full(shape, 0.48158940553834506, dtype=xp.float64, device=device),
                xp.full(shape, -2.37057545857783e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.47810755953933304, dtype=xp.float64, device=device),
                xp.full(shape, 0.49849878588087543, dtype=xp.float64, device=device),
                xp.full(shape, 8.176045348519162e-37, dtype=xp.float64, device=device),
                xp.full(shape, 1.5707963267948966, dtype=xp.float64, device=device),
                xp.full(shape, 6.123233995736766e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.5707963267948966, dtype=xp.float64, device=device),
                xp.full(shape, -6.123233995736766e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 0.07500000000000245, dtype=xp.float64, device=device),
                xp.full(shape, 0.04464285713908024, dtype=xp.float64, device=device),
                xp.full(shape, 0.030381947204790895, dtype=xp.float64, device=device),
                xp.full(shape, 0.022371123953315995, dtype=xp.float64, device=device),
                xp.full(shape, 0.017545030634765875, dtype=xp.float64, device=device),
                xp.full(shape, 1.001306682371262, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0272312753221834e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.16784677438667686, dtype=xp.float64, device=device),
                xp.full(shape, 0.07605755082168193, dtype=xp.float64, device=device),
                xp.full(shape, 0.04560611511468846, dtype=xp.float64, device=device),
                xp.full(shape, 0.03127197994665597, dtype=xp.float64, device=device),
                xp.full(shape, 0.023204175080719345, dtype=xp.float64, device=device),
                xp.full(shape, 0.01813702727720864, dtype=xp.float64, device=device),
                xp.full(shape, 1.0026226493445232, dtype=xp.float64, device=device),
                xp.full(shape, 1.0324808391048493e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.16904358442931514, dtype=xp.float64, device=device),
                xp.full(shape, 0.07713800795263458, dtype=xp.float64, device=device),
                xp.full(shape, 0.04659770185494099, dtype=xp.float64, device=device),
                xp.full(shape, 0.032195230967127425, dtype=xp.float64, device=device),
                xp.full(shape, 0.02407353478002872, dtype=xp.float64, device=device),
                xp.full(shape, 0.018962819849856524, dtype=xp.float64, device=device),
                xp.full(shape, 1.0039480328184027, dtype=xp.float64, device=device),
                xp.full(shape, -4.880658832674078e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17025745995687916, dtype=xp.float64, device=device),
                xp.full(shape, 0.07824204769439795, dtype=xp.float64, device=device),
                xp.full(shape, 0.04761867877111798, dtype=xp.float64, device=device),
                xp.full(shape, 0.033153209921377505, dtype=xp.float64, device=device),
                xp.full(shape, 0.02498263659298405, dtype=xp.float64, device=device),
                xp.full(shape, 0.019833136635432416, dtype=xp.float64, device=device),
                xp.full(shape, 1.0052829675705146, dtype=xp.float64, device=device),
                xp.full(shape, -5.363981194877168e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1714887748961512, dtype=xp.float64, device=device),
                xp.full(shape, 0.07937037178898688, dtype=xp.float64, device=device),
                xp.full(shape, 0.04867015579810387, dtype=xp.float64, device=device),
                xp.full(shape, 0.03414751078016791, dtype=xp.float64, device=device),
                xp.full(shape, 0.025933632038683794, dtype=xp.float64, device=device),
                xp.full(shape, 0.02075075895904277, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066275913431422, dtype=xp.float64, device=device),
                xp.full(shape, 2.5043560802184795e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.1727379143449484, dtype=xp.float64, device=device),
                xp.full(shape, 0.08052370858666096, dtype=xp.float64, device=device),
                xp.full(shape, 0.049753294022480216, dtype=xp.float64, device=device),
                xp.full(shape, 0.03517981415984476, dtype=xp.float64, device=device),
                xp.full(shape, 0.026928807591782303, dtype=xp.float64, device=device),
                xp.full(shape, 0.02171866611847143, dtype=xp.float64, device=device),
                xp.full(shape, 1.0079820449321606, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1752227787916015e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.17400527499741067, dtype=xp.float64, device=device),
                xp.full(shape, 0.08170281427717771, dtype=xp.float64, device=device),
                xp.full(shape, 0.050869308474490754, dtype=xp.float64, device=device),
                xp.full(shape, 0.03625189277972148, dtype=xp.float64, device=device),
                xp.full(shape, 0.02797059432865489, dtype=xp.float64, device=device),
                xp.full(shape, 0.02274005123199257, dtype=xp.float64, device=device),
                xp.full(shape, 1.009346472279358, dtype=xp.float64, device=device),
                xp.full(shape, -7.629540267778587e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17529126558904862, dtype=xp.float64, device=device),
                xp.full(shape, 0.08290847418852791, dtype=xp.float64, device=device),
                xp.full(shape, 0.05201947109659118, dtype=xp.float64, device=device),
                xp.full(shape, 0.03736561731116814, dtype=xp.float64, device=device),
                xp.full(shape, 0.02906157834900464, dtype=xp.float64, device=device),
                xp.full(shape, 0.02381833849793686, dtype=xp.float64, device=device),
                xp.full(shape, 1.0107210205683146, dtype=xp.float64, device=device),
                xp.full(shape, 2.633607878967623e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17659630736263912, dtype=xp.float64, device=device),
                xp.full(shape, 0.08414150415743897, dtype=xp.float64, device=device),
                xp.full(shape, 0.053205113901311565, dtype=xp.float64, device=device),
                xp.full(shape, 0.03852296265002882, dtype=xp.float64, device=device),
                xp.full(shape, 0.030204512042283655, dtype=xp.float64, device=device),
                xp.full(shape, 0.024957202004750934, dtype=xp.float64, device=device),
                xp.full(shape, 1.012105840324008, dtype=xp.float64, device=device),
                xp.full(shape, -7.582727232984953e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1779208345561254, dtype=xp.float64, device=device),
                xp.full(shape, 0.08540275197624252, dtype=xp.float64, device=device),
                xp.full(shape, 0.054427632332191146, dtype=xp.float64, device=device),
                xp.full(shape, 0.03972601464683018, dtype=xp.float64, device=device),
                xp.full(shape, 0.031402326275148516, dtype=xp.float64, device=device),
                xp.full(shape, 0.02616058624522311, dtype=xp.float64, device=device),
                xp.full(shape, 1.0135010855163171, dtype=xp.float64, device=device),
                xp.full(shape, -8.705804407322068e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17926529491375298, dtype=xp.float64, device=device),
                xp.full(shape, 0.08669309892103778, dtype=xp.float64, device=device),
                xp.full(shape, 0.05568848884267018, dtype=xp.float64, device=device),
                xp.full(shape, 0.04097697733236641, dtype=xp.float64, device=device),
                xp.full(shape, 0.032658143583756905, dtype=xp.float64, device=device),
                xp.full(shape, 0.027432728505230583, dtype=xp.float64, device=device),
                xp.full(shape, 1.0149069136676179, dtype=xp.float64, device=device),
                xp.full(shape, -5.584635415072094e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18063015022175238, dtype=xp.float64, device=device),
                xp.full(shape, 0.08801346136644568, dtype=xp.float64, device=device),
                xp.full(shape, 0.05698921670905097, dtype=xp.float64, device=device),
                xp.full(shape, 0.04227818067968124, dtype=xp.float64, device=device),
                xp.full(shape, 0.03397529246312682, dtype=xp.float64, device=device),
                xp.full(shape, 0.028778183316017197, dtype=xp.float64, device=device),
                xp.full(shape, 1.016323485964662, dtype=xp.float64, device=device),
                xp.full(shape, -4.943036930497581e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18201587686996573, dtype=xp.float64, device=device),
                xp.full(shape, 0.08936479249264101, dtype=xp.float64, device=device),
                xp.full(shape, 0.05833142409498014, dtype=xp.float64, device=device),
                xp.full(shape, 0.043632088947248356, dtype=xp.float64, device=device),
                xp.full(shape, 0.03535732285511971, dtype=xp.float64, device=device),
                xp.full(shape, 0.030201849179888156, dtype=xp.float64, device=device),
                xp.full(shape, 1.01775096737495, dtype=xp.float64, device=device),
                xp.full(shape, 7.704611664224385e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1834229664409061, dtype=xp.float64, device=device),
                xp.full(shape, 0.0907480840907769, dtype=xp.float64, device=device),
                xp.full(shape, 0.05971679838636836, dtype=xp.float64, device=device),
                xp.full(shape, 0.04504130965231789, dtype=xp.float64, device=device),
                xp.full(shape, 0.03680802294698516, dtype=xp.float64, device=device),
                xp.full(shape, 0.03170899780259637, dtype=xp.float64, device=device),
                xp.full(shape, 1.0191895267678206, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0613869097246791e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.18485192632783798, dtype=xp.float64, device=device),
                xp.full(shape, 0.09216436847337668, dtype=xp.float64, device=device),
                xp.full(shape, 0.06114711081726455, dtype=xp.float64, device=device),
                xp.full(shape, 0.04650860322798978, dtype=xp.float64, device=device),
                xp.full(shape, 0.03833143740394233, dtype=xp.float64, device=device),
                xp.full(shape, 0.03330530609192075, dtype=xp.float64, device=device),
                xp.full(shape, 1.020639337040483, dtype=xp.float64, device=device),
                xp.full(shape, 5.046596408196905e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18630328038357294, dtype=xp.float64, device=device),
                xp.full(shape, 0.09361472049676994, dtype=xp.float64, device=device),
                xp.full(shape, 0.06262422140895323, dtype=xp.float64, device=device),
                xp.full(shape, 0.04803689342264397, dtype=xp.float64, device=device),
                xp.full(shape, 0.0399318871721141, dtype=xp.float64, device=device),
                xp.full(shape, 0.034996891211373504, dtype=xp.float64, device=device),
                xp.full(shape, 1.0221005752492498, dtype=xp.float64, device=device),
                xp.full(shape, -2.632985627554085e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18777756960179107, dtype=xp.float64, device=device),
                xp.full(shape, 0.09510025970319369, dtype=xp.float64, device=device),
                xp.full(shape, 0.06415008424646194, dtype=xp.float64, device=device),
                xp.full(shape, 0.04962927850595579, dtype=xp.float64, device=device),
                xp.full(shape, 0.041613991002434146, dtype=xp.float64, device=device),
                xp.full(shape, 0.03679034901104606, dtype=xp.float64, device=device),
                xp.full(shape, 1.023573422746221, dtype=xp.float64, device=device),
                xp.full(shape, 4.986625487259925e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1892753528328202, dtype=xp.float64, device=device),
                xp.full(shape, 0.09662215259076998, dtype=xp.float64, device=device),
                xp.full(shape, 0.06572675311876787, dtype=xp.float64, device=device),
                xp.full(shape, 0.05128904335191378, dtype=xp.float64, device=device),
                xp.full(shape, 0.04338268886209552, dtype=xp.float64, device=device),
                xp.full(shape, 0.03869279619479937, dtype=xp.float64, device=device),
                xp.full(shape, 1.0250580653217043, dtype=xp.float64, device=device),
                xp.full(shape, -7.113659424223031e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19079720753593998, dtype=xp.float64, device=device),
                xp.full(shape, 0.098181615020215, dtype=xp.float64, device=device),
                xp.full(shape, 0.06735638755129844, dtype=xp.float64, device=device),
                xp.full(shape, 0.05301967247610405, dtype=xp.float64, device=device),
                xp.full(shape, 0.045243267417909905, dtype=xp.float64, device=device),
                xp.full(shape, 0.040711916624879975, dtype=xp.float64, device=device),
                xp.full(shape, 1.0265546933526606, dtype=xp.float64, device=device),
                xp.full(shape, -4.741503323356409e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19234373057042067, dtype=xp.float64, device=device),
                xp.full(shape, 0.09977991476783336, dtype=xp.float64, device=device),
                xp.full(shape, 0.06904125926185173, dtype=xp.float64, device=device),
                xp.full(shape, 0.05482486411210767, dtype=xp.float64, device=device),
                xp.full(shape, 0.047201387795830774, dtype=xp.float64, device=device),
                xp.full(shape, 0.04285601221223663, dtype=xp.float64, device=device),
                xp.full(shape, 1.0280635019574904, dtype=xp.float64, device=device),
                xp.full(shape, -6.544150189403774e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19391553902766198, dtype=xp.float64, device=device),
                xp.full(shape, 0.10141837423511331, dtype=xp.float64, device=device),
                xp.full(shape, 0.07078375907384295, dtype=xp.float64, device=device),
                xp.full(shape, 0.05670854542026126, dtype=xp.float64, device=device),
                xp.full(shape, 0.04926311584312992, dtype=xp.float64, device=device),
                xp.full(shape, 0.04513405889405559, dtype=xp.float64, device=device),
                xp.full(shape, 1.0295846911574884, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8862205210991434e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.19551327110696476, dtype=xp.float64, device=device),
                xp.full(shape, 0.10309837332606804, dtype=xp.float64, device=device),
                xp.full(shape, 0.07258640432384057, dtype=xp.float64, device=device),
                xp.full(shape, 0.058674888931353975, dtype=xp.float64, device=device),
                xp.full(shape, 0.051434955144605846, dtype=xp.float64, device=device),
                xp.full(shape, 0.047555768260165374, dtype=xp.float64, device=device),
                xp.full(shape, 1.03111846604532, dtype=xp.float64, device=device),
                xp.full(shape, 1.0973504492523829e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.19713758703764944, dtype=xp.float64, device=device),
                xp.full(shape, 0.10482135250437417, dtype=xp.float64, device=device),
                xp.full(shape, 0.07445184680371966, dtype=xp.float64, device=device),
                xp.full(shape, 0.060728330338186684, dtype=xp.float64, device=device),
                xp.full(shape, 0.05372388307209112, dtype=xp.float64, device=device),
                xp.full(shape, 0.0501316554579512, dtype=xp.float64, device=device),
                xp.full(shape, 1.032665036960893, dtype=xp.float64, device=device),
                xp.full(shape, 5.777325521136841e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19878917005043129, dtype=xp.float64, device=device),
                xp.full(shape, 0.1065888160433455, dtype=xp.float64, device=device),
                xp.full(shape, 0.07638288128146625, dtype=xp.float64, device=device),
                xp.full(shape, 0.06287358775942568, dtype=xp.float64, device=device),
                xp.full(shape, 0.05613739017780643, dtype=xp.float64, device=device),
                xp.full(shape, 0.05287311408237694, dtype=xp.float64, device=device),
                xp.full(shape, 1.034224619675018, dtype=xp.float64, device=device),
                xp.full(shape, 2.3661883234451118e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20046872740117394, dtype=xp.float64, device=device),
                xp.full(shape, 0.10840233548285985, dtype=xp.float64, device=device),
                xp.full(shape, 0.07838245464875056, dtype=xp.float64, device=device),
                xp.full(shape, 0.06511568261298507, dtype=xp.float64, device=device),
                xp.full(shape, 0.05868352327723228, dtype=xp.float64, device=device),
                xp.full(shape, 0.05579249884492122, dtype=xp.float64, device=device),
                xp.full(shape, 1.0357974355812862, dtype=xp.float64, device=device),
                xp.full(shape, -6.5788579651732e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20217699145037338, dtype=xp.float64, device=device),
                xp.full(shape, 0.11026355330853643, dtype=xp.float64, device=device),
                xp.full(shape, 0.08045367574789515, dtype=xp.float64, device=device),
                xp.full(shape, 0.06745996225042895, dtype=xp.float64, device=device),
                xp.full(shape, 0.061370932606649074, dtype=xp.float64, device=device),
                xp.full(shape, 0.058903216914174855, dtype=xp.float64, device=device),
                xp.full(shape, 1.0373837118966067, dtype=xp.float64, device=device),
                xp.full(shape, -6.207970775472474e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.20391472080197204, dtype=xp.float64, device=device),
                xp.full(shape, 0.11217418686975172, dtype=xp.float64, device=device),
                xp.full(shape, 0.08259982593584134, dtype=xp.float64, device=device),
                xp.full(shape, 0.06991212451977759, dtype=xp.float64, device=device),
                xp.full(shape, 0.06420892348492202, dtype=xp.float64, device=device),
                xp.full(shape, 0.06221982893322902, dtype=xp.float64, device=device),
                xp.full(shape, 1.038983681870887, dtype=xp.float64, device=device),
                xp.full(shape, 2.310007649575221e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20568270150537454, dtype=xp.float64, device=device),
                xp.full(shape, 0.11413603255449556, dtype=xp.float64, device=device),
                xp.full(shape, 0.08482437044822028, dtype=xp.float64, device=device),
                xp.full(shape, 0.07247824444183808, dtype=xp.float64, device=device),
                xp.full(shape, 0.06720751295915377, dtype=xp.float64, device=device),
                xp.full(shape, 0.06575816084678915, dtype=xp.float64, device=device),
                xp.full(shape, 1.0405975850063638, dtype=xp.float64, device=device),
                xp.full(shape, 4.0405187993459635e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20748174832482794, dtype=xp.float64, device=device),
                xp.full(shape, 0.11615097024061834, dtype=xp.float64, device=device),
                xp.full(shape, 0.08713097063272394, dtype=xp.float64, device=device),
                xp.full(shape, 0.07516480320499243, dtype=xp.float64, device=device),
                xp.full(shape, 0.07037749197027102, dtype=xp.float64, device=device),
                xp.full(shape, 0.06953542781647264, dtype=xp.float64, device=device),
                xp.full(shape, 1.042225667287128, dtype=xp.float64, device=device),
                xp.full(shape, 1.0289845986206202e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.20931270608064942, dtype=xp.float64, device=device),
                xp.full(shape, 0.11822096804471938, dtype=xp.float64, device=device),
                xp.full(shape, 0.08952349712771514, dtype=xp.float64, device=device),
                xp.full(shape, 0.07797871970553213, dtype=xp.float64, device=device),
                xp.full(shape, 0.07373049363834269, dtype=xp.float64, device=device),
                xp.full(shape, 0.07357037166865335, dtype=xp.float64, device=device),
                xp.full(shape, 1.0438681814194257, dtype=xp.float64, device=device),
                xp.full(shape, 2.7122202983822705e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.21117645106712987, dtype=xp.float64, device=device),
                xp.full(shape, 0.12034808739179302, dtype=xp.float64, device=device),
                xp.full(shape, 0.09200604406949214, dtype=xp.float64, device=device),
                xp.full(shape, 0.08092738488543313, dtype=xp.float64, device=device),
                xp.full(shape, 0.07727906833947219, dtype=xp.float64, device=device),
                xp.full(shape, 0.0778834135085991, dtype=xp.float64, device=device),
                xp.full(shape, 1.0455253870833516, dtype=xp.float64, device=device),
                xp.full(shape, -7.452575137576243e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.21307389255231884, dtype=xp.float64, device=device),
                xp.full(shape, 0.1225344884307988, dtype=xp.float64, device=device),
                xp.full(shape, 0.09458294441992197, dtype=xp.float64, device=device),
                xp.full(shape, 0.08401869914726391, dtype=xp.float64, device=device),
                xp.full(shape, 0.08103676632764859, dtype=xp.float64, device=device),
                xp.full(shape, 0.08249682335111362, dtype=xp.float64, device=device),
                xp.full(shape, 1.0471975511965979, dtype=xp.float64, device=device),
                xp.full(shape, -1.072081766451091e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.2150059743653076, dtype=xp.float64, device=device),
                xp.full(shape, 0.12478243582357847, dtype=xp.float64, device=device),
                xp.full(shape, 0.09725878651537391, dtype=xp.float64, device=device),
                xp.full(shape, 0.08726111315711081, dtype=xp.float64, device=device),
                xp.full(shape, 0.08501822874734656, dtype=xp.float64, device=device),
                xp.full(shape, 0.08743490886564396, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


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


def fastsum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    yh: _utils.ShapedArray[Shape, Device, _utils.float64],
    yl: _utils.ShapedArray[Shape, Device, _utils.float64],
    e: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    yh = _utils._copy_array(xp, yh)
    yl = _utils._copy_array(xp, yl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_sl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_sl = [sl]
    impure = fasttwosum(xp, shape, device, xh, yh, e_sl)
    sl = e_sl[0]
    sh = impure
    e[0] = ((xl) + (yl)) + (sl)
    out = sh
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
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = (((cl) * (xh)) + ((ch) * (xl))) + (
        _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    out = ahhh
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
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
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
        l,
    )
    ch = impure
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = (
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
    ) + (l[0])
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
            e_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_cl = [cl]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, cl, e_cl: fastsum(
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
                    ),
                    ch,
                    cl,
                    e_cl,
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                cl=cl,
                e_cl=e_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_cl: e_cl[0],
                cl,
                ...,
                shape=shape,
                e_cl=e_cl,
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

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_asin_refine[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    phi: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    phi = _utils._copy_array(xp, phi)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s2 = (x) * (x)
    dx2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx2 = _utils.mul_add_float64(xp, x, x, -(s2))
    c2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_c2l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_c2l = [c2l]
    impure = fasttwosum(
        xp,
        shape,
        device,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        -(s2),
        e_c2l,
    )
    c2l = e_c2l[0]
    c2h = impure
    c2l = (c2l) - (dx2)
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_c2l_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_c2l_0 = [c2l]
    impure_0 = fasttwosum(xp, shape, device, c2h, c2l, e_c2l_0)
    c2l = e_c2l_0[0]
    c2h = impure_0
    ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = xp.sqrt(c2h)
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = ((c2l) - (_utils.mul_add_float64(xp, ch, ch, -(c2h)))) * (
        (xp.full(shape, 0.5, dtype=xp.float64, device=device)) / (ch)
    )
    jf: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    jf = xp.round(
        (xp.abs(phi))
        * (xp.full(shape, 20.371832715762604, dtype=xp.float64, device=device))
    )
    j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    j = xp.astype(jf, xp.int64)
    Ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Ch = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (
                xp.astype(
                    (xp.full(shape, 32, dtype=xp.int64, device=device)) - (j), xp.uint64
                )
            )
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    Cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Cl = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            xp.astype(
                (xp.full(shape, 32, dtype=xp.int64, device=device)) - (j), xp.uint64
            )
        )
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    Sh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sh = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.astype(j, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    Sl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sl = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.astype(j, xp.uint64)) * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    dsh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dsh = (ax) - (Sh)
    dsl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dsl = -(Sl)
    dch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dch = (ch) - (Ch)
    dcl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dcl = (cl) - (Cl)
    Sc: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sc = (
        _utils.mul_add_float64(
            xp, Sh, dch, xp.full(shape, 0.09375, dtype=xp.float64, device=device)
        )
    ) - (xp.full(shape, 0.09375, dtype=xp.float64, device=device))
    dSc: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dSc = _utils.mul_add_float64(xp, Sh, dch, -(Sc))
    Cs: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Cs = (
        _utils.mul_add_float64(
            xp, Ch, dsh, xp.full(shape, 0.09375, dtype=xp.float64, device=device)
        )
    ) - (xp.full(shape, 0.09375, dtype=xp.float64, device=device))
    dCs: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dCs = _utils.mul_add_float64(xp, Ch, dsh, -(Cs))
    v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = (Cs) - (Sc)
    dv: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dv = ((((Ch) * (dsl)) + ((Cl) * (dsh))) - (((Sh) * (dcl)) + ((Sl) * (dch)))) - (
        (dSc) - (dCs)
    )
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_dv: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_dv = [dv]
    impure_0_1 = fasttwosum(xp, shape, device, v, dv, e_dv)
    dv = e_dv[0]
    v = impure_0_1
    sgn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sgn = xp.copysign(xp.full(shape, 1.0, dtype=xp.float64, device=device), x)
    jt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    jt = (jf) * (sgn)
    dv2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_dv2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_dv2 = [dv2]
    impure_0_1_2 = muldd(xp, shape, device, v, dv, v, dv, l_dv2)
    dv2 = l_dv2[0]
    v2 = impure_0_1_2
    v = (v) * (sgn)
    dv = (dv) * (sgn)
    fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = (v2) * (
        (xp.full(shape, 0.022372159104814857, dtype=xp.float64, device=device))
        + (
            (v2)
            * (
                (xp.full(shape, 0.017352737142070387, dtype=xp.float64, device=device))
                + (
                    (v2)
                    * (
                        xp.full(
                            shape, 0.013992707164303743, dtype=xp.float64, device=device
                        )
                    )
                )
            )
        )
    )
    fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl = [fl]
    impure_0_1_2_3 = polydd(
        xp,
        shape,
        device,
        v2,
        dv2,
        xp.full(shape, 5, dtype=xp.int32, device=device),
        xp.full(shape, 66, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = impure_0_1_2_3
    impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0 = [fl]
    impure_0_1_2_3_4 = muldd(xp, shape, device, v, dv, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = impure_0_1_2_3_4
    ph: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ph = (jt) * (xp.full(shape, 0.04908738521234035, dtype=xp.float64, device=device))
    pl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    pl = (jt) * (xp.full(shape, 1.684469643174416e-16, dtype=xp.float64, device=device))
    ps: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ps = (jt) * (
        xp.full(shape, -3.917809439666406e-31, dtype=xp.float64, device=device)
    )
    impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_ps: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_ps = [ps]
    impure_0_1_2_3_4_5 = fastsum(xp, shape, device, fh, fl, pl, ps, e_ps)
    ps = e_ps[0]
    pl = impure_0_1_2_3_4_5
    impure_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_pl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_pl = [pl]
    impure_0_1_2_3_4_5_6 = fasttwosum(xp, shape, device, ph, pl, e_pl)
    pl = e_pl[0]
    ph = impure_0_1_2_3_4_5_6
    impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    e_ps_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_ps_0 = [ps]
    impure_0_1_2_3_4_5_6_7 = fasttwosum(xp, shape, device, pl, ps, e_ps_0)
    ps = e_ps_0[0]
    pl = impure_0_1_2_3_4_5_6_7
    impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    e_pl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_pl_0 = [pl]
    impure_0_1_2_3_4_5_6_7_8 = fasttwosum(xp, shape, device, ph, pl, e_pl_0)
    pl = e_pl_0[0]
    ph = impure_0_1_2_3_4_5_6_7_8
    impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    e_ps_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_ps_0_1 = [ps]
    impure_0_1_2_3_4_5_6_7_8_9 = fasttwosum(xp, shape, device, pl, ps, e_ps_0_1)
    ps = e_ps_0_1[0]
    pl = impure_0_1_2_3_4_5_6_7_8_9
    th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    th = ph
    tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl = pl
    tn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tn = _utils._view_uint64_as_float64(
        xp,
        (
            (_utils._view_float64_as_uint64(xp, th))
            & (xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 238690780250636288, dtype=xp.uint64, device=device)),
    )
    tl = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, tl))
        & (xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)),
    )
    gap: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    gap = (_utils._view_float64_as_uint64(xp, tn)) - (
        _utils._view_float64_as_uint64(xp, tl)
    )
    hard: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    hard = xp.astype(
        (
            _utils._cast_bool(
                xp, (gap) <= (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        | (
            _utils._cast_bool(
                xp,
                ((gap) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                > (xp.full(shape, 47, dtype=xp.uint64, device=device)),
            )
        ),
        xp.int32,
    )
    res: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    res = (ph) + (pl)
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (hard) != (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond):
        impure_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
            Shape, Device, _utils.float64
        ] = xp.zeros(shape, dtype=xp.float64, device=device)
        impure_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, x, res: as_asin_database(xp, shape, device, x, res),
            impure_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            x=x,
            res=res,
        )
        res = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10: impure_0_1_2_3_4_5_6_7_8_9_10,
            res,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
        )

    out = res
    return out
    return out


def as_asin_database[Shape: tuple[int, ...], Device: _utils.Device](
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
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b = xp.full(shape, 29, dtype=xp.int32, device=device)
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
                lambda shape, a, b: _utils._cast_bool(
                    xp,
                    ((a) + (xp.full(shape, 1, dtype=xp.int32, device=device))) >= (b),
                ),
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
            m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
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
                            (xp.full(shape, 76, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(m, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                    <= (ax),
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
                    xp, cond_0_0, lambda shape, m: m, a, ..., shape=shape, m=m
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
                b = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, m: m, b, ..., shape=shape, m=m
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

        if xp.all(r_break):
            break

    out = xp.where(
        _utils._cast_bool(
            xp,
            (
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 76, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(a, xp.uint64))
                        * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                    ),
                )
            )
            == (ax),
        ),
        xp.where(
            _utils._cast_bool(
                xp, (x) > (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            (
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 76, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                )
            )
            + (
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 76, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                )
            ),
            (
                -(
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full(shape, 76, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(a, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    )
                )
            )
            - (
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 76, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                )
            ),
        ),
        f,
    )
    return out
    return out


def asin[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly-rounded binary64 arcsine function."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = asin_impl(xp, shape, device, x)
    return out


def asin_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ax: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (_utils._view_float64_as_uint64(xp, ix)) << (
        xp.full(shape, 1, dtype=xp.uint64, device=device)
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    jd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    f0h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    f0l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    eps: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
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
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp,
                (ax)
                > (xp.full(shape, 9205357638345293824, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            k: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            k = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ix: xp.astype(
                    (_utils._view_float64_as_uint64(xp, ix))
                    >> (xp.full(shape, 63, dtype=xp.uint64, device=device)),
                    xp.int64,
                ),
                k,
                ...,
                shape=shape,
                ix=ix,
            )
            f0h = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, k: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 163, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(k, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                f0h,
                ...,
                shape=shape,
                k=k,
            )
            f0l = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, k: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 163, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(k, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                f0l,
                ...,
                shape=shape,
                k=k,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    >= (
                        xp.full(
                            shape, 9214364837600034816, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        == (
                            xp.full(
                                shape,
                                9214364837600034816,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, f0h, f0l: (f0h) + (f0l),
                        out,
                        ...,
                        shape=shape,
                        f0h=f0h,
                        f0l=f0l,
                    )
                    r_return = _utils._apply_where_with_out(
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

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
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
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        > (
                            xp.full(
                                shape,
                                18437736874454810624,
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
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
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
                        shape, float("nan"), dtype=xp.float64, device=device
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

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                    - (
                        (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                        * (xp.abs(x))
                    )
                ),
                t,
                ...,
                shape=shape,
                x=x,
            )
            jd = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t: xp.round(
                    (t) * (xp.full(shape, 32.0, dtype=xp.float64, device=device))
                ),
                jd,
                ...,
                shape=shape,
                t=t,
            )
            z = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t, x: xp.copysign(xp.sqrt(t), -(x)),
                z,
                ...,
                shape=shape,
                t=t,
                x=x,
            )
            zl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, t: (
                    (_utils.mul_add_float64(xp, z, z, -(t)))
                    * (
                        ((xp.full(shape, -0.5, dtype=xp.float64, device=device)) / (t))
                        * (z)
                    )
                ),
                zl,
                ...,
                shape=shape,
                z=z,
                t=t,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t, jd: (
                    ((xp.full(shape, 0.25, dtype=xp.float64, device=device)) * (t))
                    - (
                        (jd)
                        * (xp.full(shape, 0.0078125, dtype=xp.float64, device=device))
                    )
                ),
                t,
                ...,
                shape=shape,
                t=t,
                jd=jd,
            )
            eps = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, t: (
                    (xp.abs((z) * (t)))
                    * (
                        xp.full(
                            shape,
                            3.5475095083725705e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                eps,
                ...,
                shape=shape,
                z=z,
                t=t,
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
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full(
                            shape, 8984161086976851436, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: _utils.mul_add_float64(
                        xp,
                        xp.full(
                            shape,
                            2.7755575615628914e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        x,
                        x,
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            f0h = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                f0h,
                ...,
                shape=shape,
            )
            f0l = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                f0l,
                ...,
                shape=shape,
            )
            t = _utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, x: (x) * (x), t, ..., shape=shape, x=x
            )
            jd = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t: xp.round(
                    (t) * (xp.full(shape, 128.0, dtype=xp.float64, device=device))
                ),
                jd,
                ...,
                shape=shape,
                t=t,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x, jd: _utils.mul_add_float64(
                    xp,
                    x,
                    x,
                    (xp.full(shape, -0.0078125, dtype=xp.float64, device=device))
                    * (jd),
                ),
                t,
                ...,
                shape=shape,
                x=x,
                jd=jd,
            )
            z = _utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, x: x, z, ..., shape=shape, x=x
            )
            zl = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                zl,
                ...,
                shape=shape,
            )
            eps = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, z, t: (
                    (xp.abs((z) * (t)))
                    * (
                        xp.full(
                            shape,
                            3.2526065174565133e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                eps,
                ...,
                shape=shape,
                z=z,
                t=t,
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
        j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        j = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jd: xp.astype(jd, xp.int64),
            j,
            ...,
            shape=shape,
            jd=jd,
        )
        c: _utils.ShapedArray[Shape, Device, _utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        c = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j: (
                (xp.full(shape, 167, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(j, xp.uint64))
                    * (xp.full(shape, 8, dtype=xp.uint64, device=device))
                )
            ),
            c,
            ...,
            shape=shape,
            j=j,
        )
        t2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), t2, ..., shape=shape, t=t
        )
        d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t, c, t2: (
                (t)
                * (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (c)
                                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                            )
                        )
                        + (
                            (t)
                            * (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut),
                                    (c)
                                    + (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    ),
                                )
                            )
                        )
                    )
                    + (
                        (t2)
                        * (
                            (
                                (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (c)
                                        + (
                                            xp.full(
                                                shape, 4, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                                + (
                                    (t)
                                    * (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut),
                                            (c)
                                            + (
                                                xp.full(
                                                    shape,
                                                    5,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                )
                            )
                            + (
                                (t2)
                                * (
                                    (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut),
                                            (c)
                                            + (
                                                xp.full(
                                                    shape,
                                                    6,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    + (
                                        (t)
                                        * (
                                            _utils._index_array(
                                                xp,
                                                _utils.Constant.eval(xp, device, clut),
                                                (c)
                                                + (
                                                    xp.full(
                                                        shape,
                                                        7,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            ),
            d,
            ...,
            shape=shape,
            t=t,
            c=c,
            t2=t2,
        )
        fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c: _utils._index_array(
                xp, _utils.Constant.eval(xp, device, clut), c
            ),
            fh,
            ...,
            shape=shape,
            c=c,
        )
        fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c, d: (
                (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    )
                )
                + (d)
            ),
            fl,
            ...,
            shape=shape,
            c=c,
            d=d,
        )
        impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_fl = [fl]
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, zl, fh, fl, l_fl: muldd(
                xp, shape, device, z, zl, fh, fl, l_fl
            ),
            impure,
            ...,
            shape=shape,
            z=z,
            zl=zl,
            fh=fh,
            fl=fl,
            l_fl=l_fl,
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l_fl: l_fl[0],
            fl,
            ...,
            shape=shape,
            l_fl=l_fl,
        )
        fh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure: impure,
            fh,
            ...,
            shape=shape,
            impure=impure,
        )
        impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        e_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_fl = [fl]
        impure_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f0h, f0l, fh, fl, e_fl: fastsum(
                xp, shape, device, f0h, f0l, fh, fl, e_fl
            ),
            impure_0,
            ...,
            shape=shape,
            f0h=f0h,
            f0l=f0l,
            fh=fh,
            fl=fl,
            e_fl=e_fl,
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_fl: e_fl[0],
            fl,
            ...,
            shape=shape,
            e_fl=e_fl,
        )
        fh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0: impure_0,
            fh,
            ...,
            shape=shape,
            impure_0=impure_0,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        lb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fh, fl, eps: (fh) + ((fl) - (eps)),
            lb,
            ...,
            shape=shape,
            fh=fh,
            fl=fl,
            eps=eps,
        )
        ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fh, fl, eps: (fh) + ((fl) + (eps)),
            ub,
            ...,
            shape=shape,
            fh=fh,
            fl=fl,
            eps=eps,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lb, ub: _utils._cast_bool(xp, (lb) != (ub)),
            cond_0_1_2_3,
            ...,
            shape=shape,
            lb=lb,
            ub=ub,
        )
        if xp.any(cond_0_1_2_3):
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x, lb: as_asin_refine(xp, shape, device, x, lb),
                impure_0_1,
                ...,
                shape=shape,
                x=x,
                lb=lb,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, impure_0_1: impure_0_1,
                out,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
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
            xp, cond_noreturn, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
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
