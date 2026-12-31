# Correctly-rounded arctangent of binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/cd0b9d9091604338e9ea4f1fcb7bcd92233d6b08/src/binary64/atan/atan.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[300]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.012272462379566276, dtype=xp.float64, device=device),
                xp.full(shape, 3.555765684818314e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.024548622108925444, dtype=xp.float64, device=device),
                xp.full(shape, 5.834854161337051e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.03683218099484564, dtype=xp.float64, device=device),
                xp.full(shape, 2.1067819371007694e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.049126849769467254, dtype=xp.float64, device=device),
                xp.full(shape, -9.075861541377107e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.061436352581593766, dtype=xp.float64, device=device),
                xp.full(shape, 1.7816411675633553e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.07376443152244928, dtype=xp.float64, device=device),
                xp.full(shape, -5.278932630666519e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0861148511976279, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5678193105312258e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.09849140335716425, dtype=xp.float64, device=device),
                xp.full(shape, -5.259051390942549e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.11089791159591303, dtype=xp.float64, device=device),
                xp.full(shape, 4.337394303627698e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.12333823613673868, dtype=xp.float64, device=device),
                xp.full(shape, 1.8297202500785388e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.13581627870938773, dtype=xp.float64, device=device),
                xp.full(shape, 3.4130533520298278e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.14833598753834742, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.9912431039375455e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.16090136245348916, dtype=xp.float64, device=device),
                xp.full(shape, -1.085108372224721e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17351646013785577, dtype=xp.float64, device=device),
                xp.full(shape, 5.445710695806514e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.18618539952758373, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3242042151979862e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.198912367379658, dtype=xp.float64, device=device),
                xp.full(shape, -8.07240081828309e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.21170162402398335, dtype=xp.float64, device=device),
                xp.full(shape, -5.036514114884015e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.2245575093171293, dtype=xp.float64, device=device),
                xp.full(shape, -8.524537892459856e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.23748444881607017, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2885716860577882e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.25048696019130545, dtype=xp.float64, device=device),
                xp.full(shape, -8.83555859166591e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.263569659899918, dtype=xp.float64, device=device),
                xp.full(shape, -9.610855418635516e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.2767372701404143, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1577675320243282e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2899946261126061, dtype=xp.float64, device=device),
                xp.full(shape, -8.101130151610375e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.3033466836073424, dtype=xp.float64, device=device),
                xp.full(shape, 1.1691177889169384e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3167985269526038, dtype=xp.float64, device=device),
                xp.full(shape, 1.285806508222281e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3303553773443339, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1827616435782727e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.3440226015924263, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0384601646900657e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.3578057213145241, dtype=xp.float64, device=device),
                xp.full(shape, -9.056713942825596e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.37171042261274345, dtype=xp.float64, device=device),
                xp.full(shape, 2.354338854400786e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.38574256627112125, dtype=xp.float64, device=device),
                xp.full(shape, 8.757134942172942e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.3999081985145372, dtype=xp.float64, device=device),
                xp.full(shape, -1.485057909629851e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.41421356237309503, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2247952842778023e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4286651096994995, dtype=xp.float64, device=device),
                xp.full(shape, 9.563183748944196e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.44326951389086433, dtype=xp.float64, device=device),
                xp.full(shape, -2.895975402054566e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4580336833706724, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0789951953407575e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4729647758913199, dtype=xp.float64, device=device),
                xp.full(shape, -1.423462408803522e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.48807021372286286, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8748963792094843e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5033576997992942, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3181776247031463e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5188352348999757, dtype=xp.float64, device=device),
                xp.full(shape, 1.7981389592709095e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.5345111359507917, dtype=xp.float64, device=device),
                xp.full(shape, 4.0932084625426755e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5503940555372641, dtype=xp.float64, device=device),
                xp.full(shape, 2.781630117382078e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.566493002730344, dtype=xp.float64, device=device),
                xp.full(shape, -4.42039855975346e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.5828173653349761, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4827496899423528e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5993769336819238, dtype=xp.float64, device=device),
                xp.full(shape, 2.175212986778241e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6161819260948661, dtype=xp.float64, device=device),
                xp.full(shape, 3.557374281725727e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6332430161775692, dtype=xp.float64, device=device),
                xp.full(shape, 3.279927931291694e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6505713620801533, dtype=xp.float64, device=device),
                xp.full(shape, 1.4944554437080147e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6681786379192989, dtype=xp.float64, device=device),
                xp.full(shape, -2.837423353933172e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6860770675448629, dtype=xp.float64, device=device),
                xp.full(shape, -3.709036277500186e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7042794608650442, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1726428260896895e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7227992529642059, dtype=xp.float64, device=device),
                xp.full(shape, -3.057415347618549e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7416505462720354, dtype=xp.float64, device=device),
                xp.full(shape, 2.982922573366765e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7608481560702512, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1210538940343614e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7804076596539437, dtype=xp.float64, device=device),
                xp.full(shape, 1.2693028137126565e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8003454494993201, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8667355083286445e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8206787908286604, dtype=xp.float64, device=device),
                xp.full(shape, 1.3697615920272132e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8414258840072548, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3781600473511285e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8626059322567399, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1431434768209771e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8842392152253499, dtype=xp.float64, device=device),
                xp.full(shape, 2.3060634500897344e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9063471690191471, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1839022437919416e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9289524733703675, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0486446058344625e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9520791467009253, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2825930096084175e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9757526499323765, dtype=xp.float64, device=device),
                xp.full(shape, 2.2758940764856317e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0248498941502273, dtype=xp.float64, device=device),
                xp.full(shape, -5.192502513549596e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0503328462398598, dtype=xp.float64, device=device),
                xp.full(shape, -3.397402228340294e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.076481336415266, dtype=xp.float64, device=device),
                xp.full(shape, 3.330404344066333e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1033299757334756, dtype=xp.float64, device=device),
                xp.full(shape, -3.95499878138913e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1309156874988273, dtype=xp.float64, device=device),
                xp.full(shape, 3.997022789196374e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1592779073334347, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1986546386526189e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1884588042829662, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.2345963685969836e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2185035255879764, dtype=xp.float64, device=device),
                xp.full(shape, 8.55006801533348e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2494604681335788, dtype=xp.float64, device=device),
                xp.full(shape, 2.439868444909347e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2813815800365544, dtype=xp.float64, device=device),
                xp.full(shape, -4.140089560728253e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.31432269635108, dtype=xp.float64, device=device),
                xp.full(shape, -2.720740369445052e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3483439134867201, dtype=xp.float64, device=device),
                xp.full(shape, -1.392875322075665e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3835100076528737, dtype=xp.float64, device=device),
                xp.full(shape, -3.258872748382433e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4198909034940925, dtype=xp.float64, device=device),
                xp.full(shape, 2.421912180525479e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4575622000871054, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1018931582399467e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.496605762665489, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1526140115556586e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5371103898618819, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8751398359022675e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5791725679602089, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8596003249434097e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6228973256934547, dtype=xp.float64, device=device),
                xp.full(shape, 2.8067634844374685e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.668399205583507, dtype=xp.float64, device=device),
                xp.full(shape, 6.289659338573465e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.7158033707956641, dtype=xp.float64, device=device),
                xp.full(shape, 2.015230798772186e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7652468700941915, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4024935317617867e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.8168800878924023, dtype=xp.float64, device=device),
                xp.full(shape, 3.981317068068186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.8708684117893895, dtype=xp.float64, device=device),
                xp.full(shape, -6.5460218324344e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.9273941566300643, dtype=xp.float64, device=device),
                xp.full(shape, 1.6589883917528817e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.986658792343365, dtype=xp.float64, device=device),
                xp.full(shape, -9.623226887484272e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.04888553303075, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3947227916996688e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.1143223575486405, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5098616889246607e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.183245547884152, dtype=xp.float64, device=device),
                xp.full(shape, -9.178521891131575e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.2559638519291587, dtype=xp.float64, device=device),
                xp.full(shape, 1.0580493190911606e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.3328234031013504, dtype=xp.float64, device=device),
                xp.full(shape, 3.1332035083654735e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.414213562373095, dtype=xp.float64, device=device),
                xp.full(shape, -1.836025624937195e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.5005738909942568, dtype=xp.float64, device=device),
                xp.full(shape, -2.207868765763124e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.5924025177380727, dtype=xp.float64, device=device),
                xp.full(shape, 2.172588189518176e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.690266237279613, dtype=xp.float64, device=device),
                xp.full(shape, 2.3386835224767844e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.7948127724904768, dtype=xp.float64, device=device),
                xp.full(shape, -2.637365777071167e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.9067857616655353, dtype=xp.float64, device=device),
                xp.full(shape, -1.850484486824546e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.027043204317774, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.6444931832965504e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.1565803339407887, dtype=xp.float64, device=device),
                xp.full(shape, 4.4892674471274045e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.2965582089383205, dtype=xp.float64, device=device),
                xp.full(shape, 8.0329653691558e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.448339762033024, dtype=xp.float64, device=device),
                xp.full(shape, -2.650011172948169e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.6135356813074284, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4498116294014568e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.794063400088301, dtype=xp.float64, device=device),
                xp.full(shape, 6.2559686487820676e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.9922237837700845, dtype=xp.float64, device=device),
                xp.full(shape, 2.5219389745244403e-18, dtype=xp.float64, device=device),
                xp.full(shape, 4.2108020335028, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0627827669039212e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.453202224414411, dtype=xp.float64, device=device),
                xp.full(shape, 1.0293977616949511e-17, dtype=xp.float64, device=device),
                xp.full(shape, 4.723629327882301, dtype=xp.float64, device=device),
                xp.full(shape, 2.9204606579431894e-18, dtype=xp.float64, device=device),
                xp.full(shape, 5.027339492125848, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1242200673498819e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.370990435003729, dtype=xp.float64, device=device),
                xp.full(shape, 3.684977524078479e-18, dtype=xp.float64, device=device),
                xp.full(shape, 5.76314200511881, dtype=xp.float64, device=device),
                xp.full(shape, 6.917964102580692e-18, dtype=xp.float64, device=device),
                xp.full(shape, 6.214987771089038, dtype=xp.float64, device=device),
                xp.full(shape, 3.640640587118668e-18, dtype=xp.float64, device=device),
                xp.full(shape, 6.7414524054149885, dtype=xp.float64, device=device),
                xp.full(shape, 4.0170380453361145e-18, dtype=xp.float64, device=device),
                xp.full(shape, 7.362887641324245, dtype=xp.float64, device=device),
                xp.full(shape, 7.368009079543718e-18, dtype=xp.float64, device=device),
                xp.full(shape, 8.107785803676908, dtype=xp.float64, device=device),
                xp.full(shape, 6.09083500396278e-18, dtype=xp.float64, device=device),
                xp.full(shape, 9.017302360424734, dtype=xp.float64, device=device),
                xp.full(shape, 4.926430357629524e-18, dtype=xp.float64, device=device),
                xp.full(shape, 10.15317038760886, dtype=xp.float64, device=device),
                xp.full(shape, -5.151761162135913e-18, dtype=xp.float64, device=device),
                xp.full(shape, 11.612398861435247, dtype=xp.float64, device=device),
                xp.full(shape, 5.516144024233879e-18, dtype=xp.float64, device=device),
                xp.full(shape, 13.556669242352426, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6893253257870288e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 16.27700795993541, dtype=xp.float64, device=device),
                xp.full(shape, 6.325118845392731e-18, dtype=xp.float64, device=device),
                xp.full(shape, 20.355467624987188, dtype=xp.float64, device=device),
                xp.full(shape, 5.728461403643232e-20, dtype=xp.float64, device=device),
                xp.full(shape, 27.150170665699697, dtype=xp.float64, device=device),
                xp.full(shape, -9.090111443989645e-20, dtype=xp.float64, device=device),
                xp.full(shape, 40.7354838720833, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0077222670348913e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 81.48324020654617, dtype=xp.float64, device=device),
                xp.full(shape, 1.277782632177919e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.3333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, -1.850371707708594e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246265417e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.14285714285714285, dtype=xp.float64, device=device),
                xp.full(shape, -7.930161522310759e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.008233142193297766, dtype=xp.float64, device=device),
                xp.full(shape, 0.008232956174029788, dtype=xp.float64, device=device),
                xp.full(shape, 4.336808689942018e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.007384971208758445, dtype=xp.float64, device=device),
                xp.full(shape, 0.007384836959791079, dtype=xp.float64, device=device),
                xp.full(shape, 2.168404344971009e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.7414903477293427, dtype=xp.float64, device=device),
                xp.full(shape, 0.6380326489758434, dtype=xp.float64, device=device),
                xp.full(shape, 1.5407439555097887e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.2076186991593222, dtype=xp.float64, device=device),
                xp.full(shape, 0.20471038425931956, dtype=xp.float64, device=device),
                xp.full(shape, -1.925929944387236e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.006759920994341059, dtype=xp.float64, device=device),
                xp.full(shape, 0.006759818028849137, dtype=xp.float64, device=device),
                xp.full(shape, -2.407412430484045e-35, dtype=xp.float64, device=device),
                xp.full(shape, 0.007037202196066859, dtype=xp.float64, device=device),
                xp.full(shape, 0.007037086033572287, dtype=xp.float64, device=device),
                xp.full(shape, -1.925929944387236e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.015267686677464106, dtype=xp.float64, device=device),
                xp.full(shape, 0.015266500532616923, dtype=xp.float64, device=device),
                xp.full(shape, -1.925929944387236e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.0077692739126573535, dtype=xp.float64, device=device),
                xp.full(shape, 0.00776911759633952, dtype=xp.float64, device=device),
                xp.full(shape, -1.925929944387236e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.021734483175341882, dtype=xp.float64, device=device),
                xp.full(shape, 0.021731061777092855, dtype=xp.float64, device=device),
                xp.full(shape, 4.81482486096809e-35, dtype=xp.float64, device=device),
                xp.full(shape, 0.7414903477293427, dtype=xp.float64, device=device),
                xp.full(shape, 0.6380326489758434, dtype=xp.float64, device=device),
                xp.full(shape, 7.703719777548943e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.23017978867661545, dtype=xp.float64, device=device),
                xp.full(shape, 0.22623913698634193, dtype=xp.float64, device=device),
                xp.full(shape, -7.703719777548943e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.006759920994341059, dtype=xp.float64, device=device),
                xp.full(shape, 0.006759818028849137, dtype=xp.float64, device=device),
                xp.full(shape, -2.407412430484045e-35, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[93]], _utils.uint16]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 419, dtype=xp.uint16, device=device),
                xp.full(shape, 81, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 500, dtype=xp.uint16, device=device),
                xp.full(shape, 81, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 582, dtype=xp.uint16, device=device),
                xp.full(shape, 163, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 745, dtype=xp.uint16, device=device),
                xp.full(shape, 163, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 908, dtype=xp.uint16, device=device),
                xp.full(shape, 326, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 1234, dtype=xp.uint16, device=device),
                xp.full(shape, 326, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 1559, dtype=xp.uint16, device=device),
                xp.full(shape, 651, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 2210, dtype=xp.uint16, device=device),
                xp.full(shape, 650, dtype=xp.uint16, device=device),
                xp.full(shape, 1, dtype=xp.uint16, device=device),
                xp.full(shape, 2860, dtype=xp.uint16, device=device),
                xp.full(shape, 1299, dtype=xp.uint16, device=device),
                xp.full(shape, 3, dtype=xp.uint16, device=device),
                xp.full(shape, 4156, dtype=xp.uint16, device=device),
                xp.full(shape, 1293, dtype=xp.uint16, device=device),
                xp.full(shape, 4, dtype=xp.uint16, device=device),
                xp.full(shape, 5444, dtype=xp.uint16, device=device),
                xp.full(shape, 2569, dtype=xp.uint16, device=device),
                xp.full(shape, 24, dtype=xp.uint16, device=device),
                xp.full(shape, 7989, dtype=xp.uint16, device=device),
                xp.full(shape, 2520, dtype=xp.uint16, device=device),
                xp.full(shape, 32, dtype=xp.uint16, device=device),
                xp.full(shape, 10476, dtype=xp.uint16, device=device),
                xp.full(shape, 4917, dtype=xp.uint16, device=device),
                xp.full(shape, 168, dtype=xp.uint16, device=device),
                xp.full(shape, 15224, dtype=xp.uint16, device=device),
                xp.full(shape, 4576, dtype=xp.uint16, device=device),
                xp.full(shape, 200, dtype=xp.uint16, device=device),
                xp.full(shape, 19601, dtype=xp.uint16, device=device),
                xp.full(shape, 8341, dtype=xp.uint16, device=device),
                xp.full(shape, 838, dtype=xp.uint16, device=device),
                xp.full(shape, 27105, dtype=xp.uint16, device=device),
                xp.full(shape, 6648, dtype=xp.uint16, device=device),
                xp.full(shape, 731, dtype=xp.uint16, device=device),
                xp.full(shape, 33036, dtype=xp.uint16, device=device),
                xp.full(shape, 10210, dtype=xp.uint16, device=device),
                xp.full(shape, 1998, dtype=xp.uint16, device=device),
                xp.full(shape, 41266, dtype=xp.uint16, device=device),
                xp.full(shape, 6292, dtype=xp.uint16, device=device),
                xp.full(shape, 1117, dtype=xp.uint16, device=device),
                xp.full(shape, 46469, dtype=xp.uint16, device=device),
                xp.full(shape, 7926, dtype=xp.uint16, device=device),
                xp.full(shape, 2048, dtype=xp.uint16, device=device),
                xp.full(shape, 52375, dtype=xp.uint16, device=device),
                xp.full(shape, 4038, dtype=xp.uint16, device=device),
                xp.full(shape, 849, dtype=xp.uint16, device=device),
                xp.full(shape, 55587, dtype=xp.uint16, device=device),
                xp.full(shape, 4591, dtype=xp.uint16, device=device),
                xp.full(shape, 1291, dtype=xp.uint16, device=device),
                xp.full(shape, 58906, dtype=xp.uint16, device=device),
                xp.full(shape, 2172, dtype=xp.uint16, device=device),
                xp.full(shape, 479, dtype=xp.uint16, device=device),
                xp.full(shape, 60612, dtype=xp.uint16, device=device),
                xp.full(shape, 2390, dtype=xp.uint16, device=device),
                xp.full(shape, 688, dtype=xp.uint16, device=device),
                xp.full(shape, 62325, dtype=xp.uint16, device=device),
                xp.full(shape, 1107, dtype=xp.uint16, device=device),
                xp.full(shape, 247, dtype=xp.uint16, device=device),
                xp.full(shape, 63192, dtype=xp.uint16, device=device),
                xp.full(shape, 1207, dtype=xp.uint16, device=device),
                xp.full(shape, 349, dtype=xp.uint16, device=device),
                xp.full(shape, 64056, dtype=xp.uint16, device=device),
                xp.full(shape, 556, dtype=xp.uint16, device=device),
                xp.full(shape, 124, dtype=xp.uint16, device=device),
                xp.full(shape, 64491, dtype=xp.uint16, device=device),
                xp.full(shape, 605, dtype=xp.uint16, device=device),
                xp.full(shape, 175, dtype=xp.uint16, device=device),
                xp.full(shape, 64923, dtype=xp.uint16, device=device),
                xp.full(shape, 278, dtype=xp.uint16, device=device),
                xp.full(shape, 62, dtype=xp.uint16, device=device),
                xp.full(shape, 65141, dtype=xp.uint16, device=device),
                xp.full(shape, 303, dtype=xp.uint16, device=device),
                xp.full(shape, 88, dtype=xp.uint16, device=device),
                xp.full(shape, 65358, dtype=xp.uint16, device=device),
                xp.full(shape, 139, dtype=xp.uint16, device=device),
                xp.full(shape, 31, dtype=xp.uint16, device=device),
                xp.full(shape, 65467, dtype=xp.uint16, device=device),
                xp.full(shape, 151, dtype=xp.uint16, device=device),
                xp.full(shape, 44, dtype=xp.uint16, device=device),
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


def adddd[Shape: tuple[int, ...], Device: _utils.Device](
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
    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (xh) + (ch)
    d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    d = (s) - (xh)
    l[0] = (((ch) - (d)) + ((xh) + ((d) - (s)))) + ((xl) + (cl))
    out = s
    return out
    return out


def muldd_acc[Shape: tuple[int, ...], Device: _utils.Device](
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
    ahlh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    alhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    alhh = (cl) * (xh)
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhl = _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = fasttwosum(xp, shape, device, ahhh, ahhl, l)
    out = impure
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c_0: _utils.ShapedArray[Shape, Device, _utils.usize],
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
    ch = (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (c_0)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            ),
        )
    ) + (l[0])
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = (
        (
            (
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (c_0)
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                )
            )
            - (ch)
        )
        + (l[0])
    ) + (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (
                (c_0)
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
            impure: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure: _utils._cast_bool(
                    xp, (impure) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure=impure,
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
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd_acc(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0,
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
                lambda shape, impure_0: impure_0,
                ch,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, ch, c_0, i: (
                    (ch)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (c_0)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                ),
                th,
                ...,
                shape=shape,
                ch=ch,
                c_0=c_0,
                i=i,
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c_0, i, th, ch: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (c_0)
                                + (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        - (th)
                    )
                    + (ch)
                ),
                tl,
                ...,
                shape=shape,
                c_0=c_0,
                i=i,
                th=th,
                ch=ch,
            )
            ch = _utils._apply_where_with_out(
                xp, cond_nobreak, lambda shape, th: th, ch, ..., shape=shape, th=th
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cl, tl, c_0, i: (
                    (cl)
                    + (
                        (tl)
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (c_0)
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
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                tl=tl,
                c_0=c_0,
                i=i,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_atan_refine2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    a = _utils._copy_array(xp, a)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    phi: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    phi = (
        (xp.abs(a))
        * (xp.full(shape, 81.48733086305042, dtype=xp.float64, device=device))
    ) + (xp.full(shape, 256.5, dtype=xp.float64, device=device))
    i: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, phi))
            >> (xp.full(shape, 44, dtype=xp.uint64, device=device))
        )
        & (xp.full(shape, 255, dtype=xp.uint64, device=device)),
        xp.int64,
    )
    h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (i) == (xp.full(shape, 128, dtype=xp.int64, device=device))
    )
    cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = cond
    if xp.any(cond_0):
        h = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, x: (
                (xp.full(shape, -1.0, dtype=xp.float64, device=device)) / (x)
            ),
            h,
            ...,
            shape=shape,
            x=x,
        )
        hl = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, h, x: (
                (
                    _utils.mul_add_float64(
                        xp, h, x, xp.full(shape, 1.0, dtype=xp.float64, device=device)
                    )
                )
                * (h)
            ),
            hl,
            ...,
            shape=shape,
            h=h,
            x=x,
        )

    cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0 = ~(cond)
    if xp.any(cond_0_0):
        ta: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ta = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, i, x: xp.copysign(
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                ),
                x,
            ),
            ta,
            ...,
            shape=shape,
            i=i,
            x=x,
        )
        zta: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zta = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, x, ta: (x) * (ta),
            zta,
            ...,
            shape=shape,
            x=x,
            ta=ta,
        )
        ztal: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ztal = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, x, ta, zta: _utils.mul_add_float64(xp, x, ta, -(zta)),
            ztal,
            ...,
            shape=shape,
            x=x,
            ta=ta,
            zta=zta,
        )
        zmta: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zmta = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, x, ta: (x) - (ta),
            zmta,
            ...,
            shape=shape,
            x=x,
            ta=ta,
        )
        v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, zta: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + (zta)
            ),
            v,
            ...,
            shape=shape,
            zta=zta,
        )
        d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, v: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) - (v)
            ),
            d,
            ...,
            shape=shape,
            v=v,
        )
        ev: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ev = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, d, zta, v, ztal: (
                (
                    ((d) + (zta))
                    - (
                        ((d) + (v))
                        - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    )
                )
                + (ztal)
            ),
            ev,
            ...,
            shape=shape,
            d=d,
            zta=zta,
            v=v,
            ztal=ztal,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, v: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (v)
            ),
            r,
            ...,
            shape=shape,
            v=v,
        )
        rl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rl = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, r, v, ev: (
                (
                    (
                        _utils.mul_add_float64(
                            xp,
                            r,
                            -(v),
                            xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        )
                    )
                    - ((ev) * (r))
                )
                * (r)
            ),
            rl,
            ...,
            shape=shape,
            r=r,
            v=v,
            ev=ev,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, r, zmta: (r) * (zmta),
            h,
            ...,
            shape=shape,
            r=r,
            zmta=zmta,
        )
        hl = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, r, zmta, h, rl: (
                (_utils.mul_add_float64(xp, r, zmta, -(h))) + ((rl) * (zmta))
            ),
            hl,
            ...,
            shape=shape,
            r=r,
            zmta=zmta,
            h=h,
            rl=rl,
        )

    h2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_h2l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_h2l = [h2l]
    impure = muldd_acc(xp, shape, device, h, hl, h, hl, l_h2l)
    h2l = l_h2l[0]
    h2 = impure
    h4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h4 = (h2) * (h2)
    h3l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_h3l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_h3l = [h3l]
    impure_0 = muldd_acc(xp, shape, device, h, hl, h2, h2l, l_h3l)
    h3l = l_h3l[0]
    h3 = impure_0
    fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = (h2) * (
        (
            (xp.full(shape, 0.1111111111111111, dtype=xp.float64, device=device))
            + (
                (h2)
                * (
                    xp.full(
                        shape, -0.09090909090907358, dtype=xp.float64, device=device
                    )
                )
            )
        )
        + (
            (h4)
            * (
                (xp.full(shape, 0.07692307637971313, dtype=xp.float64, device=device))
                + (
                    (h2)
                    * (
                        xp.full(
                            shape, -0.06665779689246536, dtype=xp.float64, device=device
                        )
                    )
                )
            )
        )
    )
    f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl = [fl]
    impure_0_1 = polydd(
        xp,
        shape,
        device,
        h2,
        h2l,
        xp.full(shape, 3, dtype=xp.int32, device=device),
        xp.full(shape, 258, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    f = impure_0_1
    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0 = [fl]
    impure_0_1_2 = muldd_acc(xp, shape, device, h3, h3l, f, fl, l_fl_0)
    fl = l_fl_0[0]
    f = impure_0_1_2
    ah: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    al: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    at: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1 = _utils._cast_bool(
        xp, (i) == (xp.full(shape, 0, dtype=xp.int64, device=device))
    )
    cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1 = cond_0_1
    if xp.any(cond_0_0_1):
        ah = _utils._apply_where_with_out(
            xp, cond_0_0_1, lambda shape, h: h, ah, ..., shape=shape, h=h
        )
        al = _utils._apply_where_with_out(
            xp, cond_0_0_1, lambda shape, f: f, al, ..., shape=shape, f=f
        )
        at = _utils._apply_where_with_out(
            xp, cond_0_0_1, lambda shape, fl: fl, at, ..., shape=shape, fl=fl
        )

    cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1_2 = ~(cond_0_1)
    if xp.any(cond_0_0_1_2):
        df: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        df = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
            df,
            ...,
            shape=shape,
        )
        cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, i: _utils._cast_bool(
                xp, (i) < (xp.full(shape, 128, dtype=xp.int64, device=device))
            ),
            cond_0_1_0,
            ...,
            shape=shape,
            i=i,
        )
        if xp.any(cond_0_1_0):
            df = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, x, i: (
                    (
                        xp.copysign(
                            xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                df,
                ...,
                shape=shape,
                x=x,
                i=i,
            )

        id: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        id = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, i, x: xp.copysign(xp.astype(i, xp.float64), x),
            id,
            ...,
            shape=shape,
            i=i,
            x=x,
        )
        ah = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, id: (
                (xp.full(shape, 0.012271846303085088, dtype=xp.float64, device=device))
                * (id)
            ),
            ah,
            ...,
            shape=shape,
            id=id,
        )
        al = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, id: (
                (xp.full(shape, 4.21117410793604e-17, dtype=xp.float64, device=device))
                * (id)
            ),
            al,
            ...,
            shape=shape,
            id=id,
        )
        at = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, id: (
                (
                    xp.full(
                        shape, -9.794523599166037e-32, dtype=xp.float64, device=device
                    )
                )
                * (id)
            ),
            at,
            ...,
            shape=shape,
            id=id,
        )
        impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_at: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_at = [at]
        impure_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, al, at, df, l_at: adddd(
                xp,
                shape,
                device,
                al,
                at,
                df,
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                l_at,
            ),
            impure_0_1_2_3,
            ...,
            shape=shape,
            al=al,
            at=at,
            df=df,
            l_at=l_at,
        )
        at = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, l_at: l_at[0],
            at,
            ...,
            shape=shape,
            l_at=l_at,
        )
        al = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, impure_0_1_2_3: impure_0_1_2_3,
            al,
            ...,
            shape=shape,
            impure_0_1_2_3=impure_0_1_2_3,
        )
        impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_at_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_at_0 = [at]
        impure_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, al, at, h, hl, l_at_0: adddd(
                xp, shape, device, al, at, h, hl, l_at_0
            ),
            impure_0_1_2_3_4,
            ...,
            shape=shape,
            al=al,
            at=at,
            h=h,
            hl=hl,
            l_at_0=l_at_0,
        )
        at = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, l_at_0: l_at_0[0],
            at,
            ...,
            shape=shape,
            l_at_0=l_at_0,
        )
        al = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
            al,
            ...,
            shape=shape,
            impure_0_1_2_3_4=impure_0_1_2_3_4,
        )
        impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        l_at_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_at_0_1 = [at]
        impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, al, at, f, fl, l_at_0_1: adddd(
                xp, shape, device, al, at, f, fl, l_at_0_1
            ),
            impure_0_1_2_3_4_5,
            ...,
            shape=shape,
            al=al,
            at=at,
            f=f,
            fl=fl,
            l_at_0_1=l_at_0_1,
        )
        at = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, l_at_0_1: l_at_0_1[0],
            at,
            ...,
            shape=shape,
            l_at_0_1=l_at_0_1,
        )
        al = _utils._apply_where_with_out(
            xp,
            cond_0_0_1_2,
            lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
            al,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
        )

    v2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_v2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_v2 = [v2]
    impure_0_1_2_3_4_5_6 = fasttwosum(xp, shape, device, ah, al, e_v2)
    v2 = e_v2[0]
    v0 = impure_0_1_2_3_4_5_6
    v1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    e_v2_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_v2_0 = [v2]
    impure_0_1_2_3_4_5_6_7 = fasttwosum(xp, shape, device, v2, at, e_v2_0)
    v2 = e_v2_0[0]
    v1 = impure_0_1_2_3_4_5_6_7
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    t0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t0 = v0
    t1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1 = v1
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
            lambda shape, t1, t0: (
                (
                    _utils._cast_bool(
                        xp,
                        (
                            (
                                (_utils._view_float64_as_uint64(xp, t1))
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device))
                            )
                            & (
                                xp.full(
                                    shape,
                                    4503599627370495,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            )
                        )
                        <= (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (
                            (
                                (
                                    (_utils._view_float64_as_uint64(xp, t0))
                                    >> (
                                        xp.full(
                                            shape, 52, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                                & (xp.full(shape, 2047, dtype=xp.uint64, device=device))
                            )
                            - (
                                (
                                    (_utils._view_float64_as_uint64(xp, t1))
                                    >> (
                                        xp.full(
                                            shape, 52, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                                & (xp.full(shape, 2047, dtype=xp.uint64, device=device))
                            )
                        )
                        > (xp.full(shape, 103, dtype=xp.uint64, device=device)),
                    )
                )
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            t1=t1,
            t0=t0,
        )
        if xp.any(cond_0_1_2):
            j: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            j = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, 0, dtype=xp.uint32, device=device),
                j,
                ...,
                shape=shape,
            )
            r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
                shape, dtype=xp.bool, device=device
            )
            r_break = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                r_break,
                ...,
                shape=shape,
            )
            cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                cond_nobreak,
                ...,
                shape=shape,
            )
            while True:
                if xp.any(cond_nobreak):
                    cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, j: _utils._cast_bool(
                            xp,
                            (j) >= (xp.full(shape, 12, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_0_1_2_3,
                        ...,
                        shape=shape,
                        j=j,
                    )
                    if xp.any(cond_0_0_1_2_3):
                        r_break = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_0_1_2_3,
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
                    cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, ax, j: _utils._cast_bool(
                            xp,
                            (ax)
                            == (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut),
                                    (
                                        xp.full(
                                            shape, 264, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (xp.astype(j, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    ),
                                )
                            ),
                        ),
                        cond_0_0_1_2_3_4,
                        ...,
                        shape=shape,
                        ax=ax,
                        j=j,
                    )
                    if xp.any(cond_0_0_1_2_3_4):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda shape, j, x: (
                                (
                                    xp.copysign(
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        264,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(j, xp.uint64))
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
                                        ),
                                        x,
                                    )
                                )
                                + (
                                    (
                                        xp.copysign(
                                            xp.full(
                                                shape,
                                                1.0,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            x,
                                        )
                                    )
                                    * (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        264,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(j, xp.uint64))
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
                                )
                            ),
                            out,
                            ...,
                            shape=shape,
                            j=j,
                            x=x,
                        )
                        r_break = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                    cond_nobreak = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, r_break: ~(r_break),
                        cond_nobreak,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )
                    j = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, j: (
                            (j) + (xp.full(shape, 1, dtype=xp.uint32, device=device))
                        ),
                        j,
                        ...,
                        shape=shape,
                        j=j,
                    )

                if xp.all(r_break):
                    break

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, t1: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, t1))
                        & (
                            xp.full(
                                shape, 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                t1=t1,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                w = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, v2: v2,
                    w,
                    ...,
                    shape=shape,
                    v2=v2,
                )
                cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, w, t1: _utils._cast_bool(
                        xp,
                        (
                            (
                                (_utils._view_float64_as_uint64(xp, w))
                                ^ (_utils._view_float64_as_uint64(xp, t1))
                            )
                            >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    w=w,
                    t1=t1,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, cond_0_1_0_1: cond_0_1_0_1,
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    t1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, t1: _utils._view_uint64_as_float64(
                            xp,
                            (_utils._view_float64_as_uint64(xp, t1))
                            - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        ),
                        t1,
                        ...,
                        shape=shape,
                        t1=t1,
                    )

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, cond_0_1_0_1: ~(cond_0_1_0_1),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0_1):
                    t1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, t1: _utils._view_uint64_as_float64(
                            xp,
                            (_utils._view_float64_as_uint64(xp, t1))
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        ),
                        t1,
                        ...,
                        shape=shape,
                        t1=t1,
                    )

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                v1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, t1: t1,
                    v1,
                    ...,
                    shape=shape,
                    t1=t1,
                )

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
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
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v1, v0: (v1) + (v0),
            out,
            ...,
            shape=shape,
            v1=v1,
            v0=v0,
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


def atan[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly-rounded arctangent of binary64 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = atan_impl(xp, shape, device, x)
    return out


def atan_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    at: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    at = (_utils._view_float64_as_uint64(xp, t)) & (
        xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i = xp.astype(
        ((at) >> (xp.full(shape, 51, dtype=xp.uint64, device=device)))
        - (xp.full(shape, 2030, dtype=xp.uint64, device=device)),
        xp.int64,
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
            lambda shape, at: _utils._cast_bool(
                xp,
                (at)
                < (xp.full(shape, 4574286974200198698, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            at=at,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, at: _utils._cast_bool(
                    xp, (at) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                at=at,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0, lambda shape, x: x, out, ..., shape=shape, x=x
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
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, at: _utils._cast_bool(
                    xp,
                    (at)
                    < (
                        xp.full(
                            shape, 4485585228861014016, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                at=at,
            )
            if xp.any(cond_0_0):
                res: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                res = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: _utils.mul_add_float64(
                        xp,
                        xp.full(
                            shape,
                            -5.551115123125783e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        x,
                        x,
                    ),
                    res,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, res: res, out, ..., shape=shape, res=res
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
            x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2 = _utils._apply_where_with_out(
                xp, cond, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
            )
            x3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x3 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x, x2: (x) * (x2),
                x3,
                ...,
                shape=shape,
                x=x,
                x2=x2,
            )
            x4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x4 = _utils._apply_where_with_out(
                xp, cond, lambda shape, x2: (x2) * (x2), x4, ..., shape=shape, x2=x2
            )
            f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x3, x2, x4: (
                    (x3)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    -0.3333333333333333,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        shape,
                                        0.199999999999994,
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
                                    xp.full(
                                        shape,
                                        -0.1428571424743179,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x2)
                                    * (
                                        xp.full(
                                            shape,
                                            0.11110113960028833,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                f,
                ...,
                shape=shape,
                x3=x3,
                x2=x2,
                x4=x4,
            )
            epsp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            epsp = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, f: (
                    (f)
                    * (
                        xp.full(
                            shape,
                            1.2212453270876722e-15,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                epsp,
                ...,
                shape=shape,
                f=f,
            )
            epsm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            epsm = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, f: (
                    (f)
                    * (
                        xp.full(
                            shape,
                            6.106226635438361e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                epsm,
                ...,
                shape=shape,
                f=f,
            )
            ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, f, epsp, x: ((f) + (epsp)) + (x),
                ub,
                ...,
                shape=shape,
                f=f,
                epsp=epsp,
                x=x,
            )
            lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, f, epsm, x: ((f) - (epsm)) + (x),
                lb,
                ...,
                shape=shape,
                f=f,
                epsm=epsm,
                x=x,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ub, lb: _utils._cast_bool(xp, (ub) == (lb)),
                cond_0_0_1,
                ...,
                shape=shape,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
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
                lambda shape, x, ub: as_atan_refine2(xp, shape, device, x, ub),
                impure,
                ...,
                shape=shape,
                x=x,
                ub=ub,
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
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ah: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        al: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, at: _utils._cast_bool(
                xp,
                (at)
                > (xp.full(shape, 4639515589252649013, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            at=at,
        )
        cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1_2):
            ah = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, x: xp.copysign(
                    xp.full(shape, 1.5707963267948966, dtype=xp.float64, device=device),
                    x,
                ),
                ah,
                ...,
                shape=shape,
                x=x,
            )
            al = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, x: xp.copysign(
                    xp.full(
                        shape, 6.123233995736766e-17, dtype=xp.float64, device=device
                    ),
                    x,
                ),
                al,
                ...,
                shape=shape,
                x=x,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, at: _utils._cast_bool(
                    xp,
                    (at)
                    >= (
                        xp.full(
                            shape, 4849535219099880885, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                at=at,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, at: _utils._cast_bool(
                        xp,
                        (at)
                        > (
                            xp.full(
                                shape,
                                9218868437227405312,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    at=at,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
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
                    xp,
                    cond_0_1_0,
                    lambda shape, ah, al: (ah) + (al),
                    out,
                    ...,
                    shape=shape,
                    ah=ah,
                    al=al,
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

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            h = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, x: (
                    (xp.full(shape, -1.0, dtype=xp.float64, device=device)) / (x)
                ),
                h,
                ...,
                shape=shape,
                x=x,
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
        cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1_2_3):
            u: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            u = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, t: (
                    (_utils._view_float64_as_uint64(xp, t))
                    & (xp.full(shape, 2251799813685247, dtype=xp.uint64, device=device))
                ),
                u,
                ...,
                shape=shape,
                t=t,
            )
            ut: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            ut = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, u: (
                    (u) >> (xp.full(shape, 35, dtype=xp.uint64, device=device))
                ),
                ut,
                ...,
                shape=shape,
                u=u,
            )
            ut2: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            ut2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, ut: (
                    ((ut) * (ut))
                    >> (xp.full(shape, 16, dtype=xp.uint64, device=device))
                ),
                ut2,
                ...,
                shape=shape,
                ut=ut,
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, i, ut, ut2: xp.astype(
                    (
                        (
                            (
                                (
                                    xp.astype(
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (xp.astype(i, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        xp.uint64,
                                    )
                                )
                                << (xp.full(shape, 16, dtype=xp.uint64, device=device))
                            )
                            + (
                                (ut)
                                * (
                                    xp.astype(
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
                                            (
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
                                            + (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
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
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut_0),
                                        (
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
                                        + (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    ),
                                    xp.uint64,
                                )
                            )
                        )
                    )
                    >> (xp.full(shape, 25, dtype=xp.uint64, device=device)),
                    xp.int64,
                ),
                i,
                ...,
                shape=shape,
                i=i,
                ut=ut,
                ut2=ut2,
            )
            ta: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ta = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, x, i: (
                    (
                        xp.copysign(
                            xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                ta,
                ...,
                shape=shape,
                x=x,
                i=i,
            )
            id: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            id = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, x, i: (
                    (
                        xp.copysign(
                            xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                        )
                    )
                    * (xp.astype(i, xp.float64))
                ),
                id,
                ...,
                shape=shape,
                x=x,
                i=i,
            )
            al = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, x, i, id: (
                    (
                        (
                            xp.copysign(
                                xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                    + (
                        (
                            xp.full(
                                shape,
                                4.2111741079360304e-17,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (id)
                    )
                ),
                al,
                ...,
                shape=shape,
                x=x,
                i=i,
                id=id,
            )
            h = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, x, ta: (
                    ((x) - (ta))
                    / (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + ((x) * (ta))
                    )
                ),
                h,
                ...,
                shape=shape,
                x=x,
                ta=ta,
            )
            ah = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, id: (
                    (
                        xp.full(
                            shape, 0.012271846303085088, dtype=xp.float64, device=device
                        )
                    )
                    * (id)
                ),
                ah,
                ...,
                shape=shape,
                id=id,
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
        h2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        h4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h2: (h2) * (h2),
            h4,
            ...,
            shape=shape,
            h2=h2,
        )
        f_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        f_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h2, h4: (
                (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + (
                        (h2)
                        * (
                            xp.full(
                                shape,
                                -0.333333333333331,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                )
                + (
                    (h4)
                    * (
                        (
                            xp.full(
                                shape,
                                0.1999999997326265,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (h2)
                            * (
                                xp.full(
                                    shape,
                                    -0.1428473928322857,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            ),
            f_0,
            ...,
            shape=shape,
            h2=h2,
            h4=h4,
        )
        al = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, f_0, al: _utils.mul_add_float64(xp, h, f_0, al),
            al,
            ...,
            shape=shape,
            h=h,
            f_0=f_0,
            al=al,
        )
        e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (h)
                * (
                    xp.full(
                        shape, 8.743006318923108e-16, dtype=xp.float64, device=device
                    )
                )
            ),
            e,
            ...,
            shape=shape,
            h=h,
        )
        ub_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ub_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, al, e, ah: ((al) + (e)) + (ah),
            ub_0,
            ...,
            shape=shape,
            al=al,
            e=e,
            ah=ah,
        )
        lb_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        lb_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, al, e, ah: ((al) - (e)) + (ah),
            lb_0,
            ...,
            shape=shape,
            al=al,
            e=e,
            ah=ah,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub_0, lb_0: _utils._cast_bool(xp, (ub_0) == (lb_0)),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ub_0=ub_0,
            lb_0=lb_0,
        )
        if xp.any(cond_0_1_2_3):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ub_0: ub_0,
                out,
                ...,
                shape=shape,
                ub_0=ub_0,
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
        impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, ub_0: as_atan_refine2(xp, shape, device, x, ub_0),
            impure_0,
            ...,
            shape=shape,
            x=x,
            ub_0=ub_0,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0: impure_0,
            out,
            ...,
            shape=shape,
            impure_0=impure_0,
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
