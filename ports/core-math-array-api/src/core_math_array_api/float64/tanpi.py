# Correctly-rounded tangent function for binary64 half-revolution arguments
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanpi/tanpi.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[229]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 4.7300152614670414e-17, dtype=xp.float64, device=device),
            xp.full((), 1.4859781196792462e-16, dtype=xp.float64, device=device),
            xp.full((), 6.162975822039155e-33, dtype=xp.float64, device=device),
            xp.full((), 7.053019709321352e-17, dtype=xp.float64, device=device),
            xp.full((), 2.215771490442798e-16, dtype=xp.float64, device=device),
            xp.full((), -6.162975822039155e-33, dtype=xp.float64, device=device),
            xp.full((), 9.292017791417242e-17, dtype=xp.float64, device=device),
            xp.full((), 2.9191734830542063e-16, dtype=xp.float64, device=device),
            xp.full((), 1.232595164407831e-32, dtype=xp.float64, device=device),
            xp.full((), 9.460030522934083e-17, dtype=xp.float64, device=device),
            xp.full((), 2.9719562393584925e-16, dtype=xp.float64, device=device),
            xp.full((), 1.232595164407831e-32, dtype=xp.float64, device=device),
            xp.full((), 3.044756190499533e-16, dtype=xp.float64, device=device),
            xp.full((), 9.565383680045377e-16, dtype=xp.float64, device=device),
            xp.full((), 4.930380657631324e-32, dtype=xp.float64, device=device),
            xp.full((), 5.154596998034989e-15, dtype=xp.float64, device=device),
            xp.full((), 1.6193644061242723e-14, dtype=xp.float64, device=device),
            xp.full((), -7.888609052210118e-31, dtype=xp.float64, device=device),
            xp.full((), 6.324804587121192e-15, dtype=xp.float64, device=device),
            xp.full((), 1.9869959626290963e-14, dtype=xp.float64, device=device),
            xp.full((), 7.888609052210118e-31, dtype=xp.float64, device=device),
            xp.full((), 5.3227224240105025e-14, dtype=xp.float64, device=device),
            xp.full((), 1.672182566436905e-13, dtype=xp.float64, device=device),
            xp.full((), 6.310887241768095e-30, dtype=xp.float64, device=device),
            xp.full((), 6.598483836318183e-14, dtype=xp.float64, device=device),
            xp.full((), 2.07297483450082e-13, dtype=xp.float64, device=device),
            xp.full((), -6.310887241768095e-30, dtype=xp.float64, device=device),
            xp.full((), 7.230876666481243e-14, dtype=xp.float64, device=device),
            xp.full((), 2.2716469014431327e-13, dtype=xp.float64, device=device),
            xp.full((), 6.310887241768095e-30, dtype=xp.float64, device=device),
            xp.full((), 2.152311206172029e-13, dtype=xp.float64, device=device),
            xp.full((), 6.761685073549034e-13, dtype=xp.float64, device=device),
            xp.full((), -2.524354896707238e-29, dtype=xp.float64, device=device),
            xp.full((), 3.683189778661054e-13, dtype=xp.float64, device=device),
            xp.full((), 1.1571081950418585e-12, dtype=xp.float64, device=device),
            xp.full((), 5.048709793414476e-29, dtype=xp.float64, device=device),
            xp.full((), 5.063144104335874e-13, dtype=xp.float64, device=device),
            xp.full((), 1.5906336322248056e-12, dtype=xp.float64, device=device),
            xp.full((), -5.048709793414476e-29, dtype=xp.float64, device=device),
            xp.full((), 3.720782895071451e-12, dtype=xp.float64, device=device),
            xp.full((), 1.1689184208759033e-11, dtype=xp.float64, device=device),
            xp.full((), 4.0389678347315804e-28, dtype=xp.float64, device=device),
            xp.full((), 2.6600735696506734e-11, dtype=xp.float64, device=device),
            xp.full((), 8.356867584422933e-11, dtype=xp.float64, device=device),
            xp.full((), 3.2311742677852644e-27, dtype=xp.float64, device=device),
            xp.full((), 9.416418299130756e-11, dtype=xp.float64, device=device),
            xp.full((), 2.9582550551677683e-10, dtype=xp.float64, device=device),
            xp.full((), 1.2924697071141057e-26, dtype=xp.float64, device=device),
            xp.full((), 2.8415272826066846e-10, dtype=xp.float64, device=device),
            xp.full((), 8.926921236012129e-10, dtype=xp.float64, device=device),
            xp.full((), 2.5849394142282115e-26, dtype=xp.float64, device=device),
            xp.full((), 1.2298183289334222e-9, dtype=xp.float64, device=device),
            xp.full((), 3.863588227427315e-9, dtype=xp.float64, device=device),
            xp.full((), -2.0679515313825692e-25, dtype=xp.float64, device=device),
            xp.full((), 1.9638891552115813e-7, dtype=xp.float64, device=device),
            xp.full((), 6.169739742478152e-7, dtype=xp.float64, device=device),
            xp.full((), 2.6469779601696886e-23, dtype=xp.float64, device=device),
            xp.full((), 2.2980997412817642e-7, dtype=xp.float64, device=device),
            xp.full((), 7.219693264428649e-7, dtype=xp.float64, device=device),
            xp.full((), 2.6469779601696886e-23, dtype=xp.float64, device=device),
            xp.full((), 3.2361236028460906e-7, dtype=xp.float64, device=device),
            xp.full((), 1.0166582136813314e-6, dtype=xp.float64, device=device),
            xp.full((), 5.293955920339377e-23, dtype=xp.float64, device=device),
            xp.full((), 7.924172683468177e-7, dtype=xp.float64, device=device),
            xp.full((), 2.489452268821197e-6, dtype=xp.float64, device=device),
            xp.full((), 1.0587911840678754e-22, dtype=xp.float64, device=device),
            xp.full((), 5.652446997294825e-6, dtype=xp.float64, device=device),
            xp.full((), 1.775768596337365e-5, dtype=xp.float64, device=device),
            xp.full((), 8.470329472543003e-22, dtype=xp.float64, device=device),
            xp.full((), 2.4971583686115285e-5, dtype=xp.float64, device=device),
            xp.full((), 7.845054401774347e-5, dtype=xp.float64, device=device),
            xp.full((), 3.3881317890172014e-21, dtype=xp.float64, device=device),
            xp.full((), 5.889727046057379e-5, dtype=xp.float64, device=device),
            xp.full((), 0.00018503123430704056, dtype=xp.float64, device=device),
            xp.full((), -6.776263578034403e-21, dtype=xp.float64, device=device),
            xp.full((), 5.891887614015306e-5, dtype=xp.float64, device=device),
            xp.full((), 0.0001850991105536073, dtype=xp.float64, device=device),
            xp.full((), 6.776263578034403e-21, dtype=xp.float64, device=device),
            xp.full((), 0.00013550697375431335, dtype=xp.float64, device=device),
            xp.full((), 0.00042570773897332296, dtype=xp.float64, device=device),
            xp.full((), 1.3552527156068805e-20, dtype=xp.float64, device=device),
            xp.full((), 0.00017833292991614478, dtype=xp.float64, device=device),
            xp.full((), 0.0005602494811346317, dtype=xp.float64, device=device),
            xp.full((), -2.710505431213761e-20, dtype=xp.float64, device=device),
            xp.full((), 0.00040192521437566866, dtype=xp.float64, device=device),
            xp.full((), 0.0012626859718398071, dtype=xp.float64, device=device),
            xp.full((), -5.421010862427522e-20, dtype=xp.float64, device=device),
            xp.full((), 0.0008034084128252969, dtype=xp.float64, device=device),
            xp.full((), 0.002523987327240911, dtype=xp.float64, device=device),
            xp.full((), 1.0842021724855044e-19, dtype=xp.float64, device=device),
            xp.full((), 0.0009068602941416568, dtype=xp.float64, device=device),
            xp.full((), 0.0028489933460715097, dtype=xp.float64, device=device),
            xp.full((), 1.0842021724855044e-19, dtype=xp.float64, device=device),
            xp.full((), 0.0013333836111766196, dtype=xp.float64, device=device),
            xp.full((), 0.0041889726590195195, dtype=xp.float64, device=device),
            xp.full((), -2.168404344971009e-19, dtype=xp.float64, device=device),
            xp.full((), 0.010396726272931965, dtype=xp.float64, device=device),
            xp.full((), 0.03267389881171746, dtype=xp.float64, device=device),
            xp.full((), -1.734723475976807e-18, dtype=xp.float64, device=device),
            xp.full((), 0.0118869508517391, dtype=xp.float64, device=device),
            xp.full((), 0.03736132676057837, dtype=xp.float64, device=device),
            xp.full((), 1.734723475976807e-18, dtype=xp.float64, device=device),
            xp.full((), 0.01690579768975447, dtype=xp.float64, device=device),
            xp.full((), 0.05316112472139383, dtype=xp.float64, device=device),
            xp.full((), 1.734723475976807e-18, dtype=xp.float64, device=device),
            xp.full((), 0.03718418268553021, dtype=xp.float64, device=device),
            xp.full((), 0.11735184921280624, dtype=xp.float64, device=device),
            xp.full((), 3.469446951953614e-18, dtype=xp.float64, device=device),
            xp.full((), 0.05412630294955446, dtype=xp.float64, device=device),
            xp.full((), 0.17170087922733931, dtype=xp.float64, device=device),
            xp.full((), 6.938893903907228e-18, dtype=xp.float64, device=device),
            xp.full((), 0.06987851294171177, dtype=xp.float64, device=device),
            xp.full((), 0.2231257847757009, dtype=xp.float64, device=device),
            xp.full((), -6.938893903907228e-18, dtype=xp.float64, device=device),
            xp.full((), 0.09966711869753327, dtype=xp.float64, device=device),
            xp.full((), 0.3237639054241983, dtype=xp.float64, device=device),
            xp.full((), 1.3877787807814457e-17, dtype=xp.float64, device=device),
            xp.full((), 0.10234483371468589, dtype=xp.float64, device=device),
            xp.full((), 0.3330836001897263, dtype=xp.float64, device=device),
            xp.full((), 1.3877787807814457e-17, dtype=xp.float64, device=device),
            xp.full((), 0.1023476186079835, dtype=xp.float64, device=device),
            xp.full((), 0.3330933198734586, dtype=xp.float64, device=device),
            xp.full((), 1.3877787807814457e-17, dtype=xp.float64, device=device),
            xp.full((), 0.10973245167988503, dtype=xp.float64, device=device),
            xp.full((), 0.35907296645266135, dtype=xp.float64, device=device),
            xp.full((), 1.3877787807814457e-17, dtype=xp.float64, device=device),
            xp.full((), 0.22378711739814902, dtype=xp.float64, device=device),
            xp.full((), 0.8475121486047265, dtype=xp.float64, device=device),
            xp.full((), 2.7755575615628914e-17, dtype=xp.float64, device=device),
            xp.full((), 0.23400189847406203, dtype=xp.float64, device=device),
            xp.full((), 0.9042144342912691, dtype=xp.float64, device=device),
            xp.full((), -2.7755575615628914e-17, dtype=xp.float64, device=device),
            xp.full((), 0.24478471169419852, dtype=xp.float64, device=device),
            xp.full((), 0.9677567749487057, dtype=xp.float64, device=device),
            xp.full((), 2.7755575615628914e-17, dtype=xp.float64, device=device),
            xp.full((), 0.3863368970269599, dtype=xp.float64, device=device),
            xp.full((), 2.680416060023711, dtype=xp.float64, device=device),
            xp.full((), 1.1102230246251565e-16, dtype=xp.float64, device=device),
            xp.full((), 0.4280124558427595, dtype=xp.float64, device=device),
            xp.full((), 4.34609210855004, dtype=xp.float64, device=device),
            xp.full((), -2.220446049250313e-16, dtype=xp.float64, device=device),
            xp.full((), 0.4664196791119597, dtype=xp.float64, device=device),
            xp.full((), 9.443868939328663, dtype=xp.float64, device=device),
            xp.full((), 4.440892098500626e-16, dtype=xp.float64, device=device),
            xp.full((), 0.48292704243799284, dtype=xp.float64, device=device),
            xp.full((), 18.62621535668404, dtype=xp.float64, device=device),
            xp.full((), 8.881784197001252e-16, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 9.097765655528944e-20, dtype=xp.float64, device=device),
            xp.full((), 0.049126849769467254, dtype=xp.float64, device=device),
            xp.full((), 5.3100671162822435e-18, dtype=xp.float64, device=device),
            xp.full((), 0.09849140335716425, dtype=xp.float64, device=device),
            xp.full((), 4.079064681800001e-18, dtype=xp.float64, device=device),
            xp.full((), 0.14833598753834742, dtype=xp.float64, device=device),
            xp.full((), 8.391794477636538e-19, dtype=xp.float64, device=device),
            xp.full((), 0.198912367379658, dtype=xp.float64, device=device),
            xp.full((), 9.389934381474096e-18, dtype=xp.float64, device=device),
            xp.full((), 0.25048696019130545, dtype=xp.float64, device=device),
            xp.full((), -1.2766990847826405e-17, dtype=xp.float64, device=device),
            xp.full((), 0.3033466836073424, dtype=xp.float64, device=device),
            xp.full((), 1.0216199149473033e-17, dtype=xp.float64, device=device),
            xp.full((), 0.3578057213145241, dtype=xp.float64, device=device),
            xp.full((), 1.4349369327986523e-17, dtype=xp.float64, device=device),
            xp.full((), 0.41421356237309503, dtype=xp.float64, device=device),
            xp.full((), 1.741884799204787e-17, dtype=xp.float64, device=device),
            xp.full((), 0.4729647758913199, dtype=xp.float64, device=device),
            xp.full((), -5.2626469389262167e-17, dtype=xp.float64, device=device),
            xp.full((), 0.5345111359507917, dtype=xp.float64, device=device),
            xp.full((), -2.9566641441253576e-17, dtype=xp.float64, device=device),
            xp.full((), 0.5993769336819238, dtype=xp.float64, device=device),
            xp.full((), 4.1042270233610004e-17, dtype=xp.float64, device=device),
            xp.full((), 0.6681786379192989, dtype=xp.float64, device=device),
            xp.full((), -4.623665809492506e-17, dtype=xp.float64, device=device),
            xp.full((), 0.7416505462720354, dtype=xp.float64, device=device),
            xp.full((), -2.2923147594675738e-17, dtype=xp.float64, device=device),
            xp.full((), 0.8206787908286604, dtype=xp.float64, device=device),
            xp.full((), 2.1564367263640407e-17, dtype=xp.float64, device=device),
            xp.full((), 0.9063471690191471, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 8.769565272746272e-17, dtype=xp.float64, device=device),
            xp.full((), 1.1033299757334756, dtype=xp.float64, device=device),
            xp.full((), -2.1244788699148428e-17, dtype=xp.float64, device=device),
            xp.full((), 1.2185035255879764, dtype=xp.float64, device=device),
            xp.full((), 3.9251662671937787e-17, dtype=xp.float64, device=device),
            xp.full((), 1.3483439134867201, dtype=xp.float64, device=device),
            xp.full((), 6.974100888958305e-17, dtype=xp.float64, device=device),
            xp.full((), 1.496605762665489, dtype=xp.float64, device=device),
            xp.full((), -2.3797277757262252e-17, dtype=xp.float64, device=device),
            xp.full((), 1.668399205583507, dtype=xp.float64, device=device),
            xp.full((), 2.945807107795785e-17, dtype=xp.float64, device=device),
            xp.full((), 1.8708684117893895, dtype=xp.float64, device=device),
            xp.full((), 8.259485526521204e-17, dtype=xp.float64, device=device),
            xp.full((), 2.1143223575486405, dtype=xp.float64, device=device),
            xp.full((), 1.2537167179050217e-16, dtype=xp.float64, device=device),
            xp.full((), 2.414213562373095, dtype=xp.float64, device=device),
            xp.full((), 2.3237772982434003e-17, dtype=xp.float64, device=device),
            xp.full((), 2.7948127724904768, dtype=xp.float64, device=device),
            xp.full((), -9.53295779936916e-17, dtype=xp.float64, device=device),
            xp.full((), 3.2965582089383205, dtype=xp.float64, device=device),
            xp.full((), -4.271622592512587e-17, dtype=xp.float64, device=device),
            xp.full((), 3.9922237837700845, dtype=xp.float64, device=device),
            xp.full((), 2.95379181037367e-17, dtype=xp.float64, device=device),
            xp.full((), 5.027339492125848, dtype=xp.float64, device=device),
            xp.full((), -1.8658009130558321e-16, dtype=xp.float64, device=device),
            xp.full((), 6.7414524054149885, dtype=xp.float64, device=device),
            xp.full((), 5.362306887894472e-16, dtype=xp.float64, device=device),
            xp.full((), 10.15317038760886, dtype=xp.float64, device=device),
            xp.full((), -2.3792881581892444e-17, dtype=xp.float64, device=device),
            xp.full((), 20.355467624987188, dtype=xp.float64, device=device),
            xp.full((), -1.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 0.02454369260617026, dtype=xp.float64, device=device),
            xp.full((), 9.567553118338697e-19, dtype=xp.float64, device=device),
            xp.full((), 4.928314952897997e-6, dtype=xp.float64, device=device),
            xp.full((), -2.1615622354208456e-22, dtype=xp.float64, device=device),
            xp.full((), 1.1875126696551896e-9, dtype=xp.float64, device=device),
            xp.full((), -3.6931646863639206e-26, dtype=xp.float64, device=device),
            xp.full((), 2.8954607951315737e-13, dtype=xp.float64, device=device),
            xp.full((), 5.3513261844359426e-30, dtype=xp.float64, device=device),
            xp.full((), 7.068019738778885e-17, dtype=xp.float64, device=device),
            xp.full((), 1.2048483746230456e-33, dtype=xp.float64, device=device),
            xp.full((), 10.33542556009994, dtype=xp.float64, device=device),
            xp.full((), -4.533124565157889e-16, dtype=xp.float64, device=device),
            xp.full((), 40.80262463803753, dtype=xp.float64, device=device),
            xp.full((), -1.2689610152651054e-15, dtype=xp.float64, device=device),
            xp.full((), 162.99995197525544, dtype=xp.float64, device=device),
            xp.full((), 2.9213955720341702e-15, dtype=xp.float64, device=device),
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


def fasttwosub[Shape: tuple[int, ...], Device: utils.Device](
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
    s = (x) - (y)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (x) - (s)
    e[0] = (z) - (y)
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
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp = fasttwosum(xp, device, ahhh, ahhl, l)
    out = tmp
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
    ahlh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhl = utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + (ahlh)
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def fastsumddd[Shape: tuple[int, ...], Device: utils.Device](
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
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_tl = [tl]
    tmp = fasttwosum(xp, device, xh, ch, e_tl)
    tl = e_tl[0]
    th = tmp
    l[0] = (xl) + (tl)
    out = th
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
    ch = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full((), 2, dtype=xp.uint64, device=device))
            ),
        )
    ) + (l[0])
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = (
        (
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
            - (ch)
        )
        + (l[0])
    ) + (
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
        tmp_0 = muldd_acc(xp, device, xh, xl, ch, cl, l_cl)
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


def as_tanpi_database[Shape: tuple[int, ...], Device: utils.Device](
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
    aix: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    aix = (utils._view_float64_as_uint64(xp, ix)) & (
        xp.full((), 9223372036854775807, dtype=xp.uint64, device=device)
    )
    p: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    p = xp.full((), 0, dtype=xp.uint64, device=device)
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        ((aix) >> (xp.full((), 52, dtype=xp.uint64, device=device)))
        - (xp.full((), 1022, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(xp, (e) >= (xp.full((), 0, dtype=xp.int32, device=device)))
    if xp.any(cond):
        t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        t = utils._apply_where_with_out(
            xp,
            cond,
            lambda aix, e: utils._view_uint64_as_float64(
                xp,
                (aix)
                & (
                    ~(
                        (
                            xp.full(
                                (), 18446744073709551615, dtype=xp.uint64, device=device
                            )
                        )
                        >> (
                            xp.astype(
                                (xp.full((), 12, dtype=xp.int32, device=device)) + (e),
                                xp.uint64,
                            )
                        )
                    )
                ),
            ),
            t,
            ...,
            aix=aix,
            e=e,
        )
        ax = utils._apply_where_with_out(
            xp, cond, lambda ax, t: (ax) - (t), ax, ..., ax=ax, t=t
        )
        p = utils._apply_where_with_out(
            xp,
            cond,
            lambda aix, e: (
                (
                    (
                        (aix)
                        | (
                            xp.full(
                                (), 4503599627370496, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    >> (
                        xp.astype(
                            (xp.full((), 52, dtype=xp.int32, device=device)) - (e),
                            xp.uint64,
                        )
                    )
                )
                & (xp.full((), 1, dtype=xp.uint64, device=device))
            ),
            p,
            ...,
            aix=aix,
            e=e,
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda p: utils._cast_bool(
                xp, (p) != (xp.full((), 0, dtype=xp.uint64, device=device))
            ),
            cond_0,
            ...,
            p=p,
        )
        if xp.any(cond_0):
            ax = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda ax: (xp.full((), 0.5, dtype=xp.float64, device=device)) - (ax),
                ax,
                ...,
                ax=ax,
            )

    sgn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sgn = xp.full((), 1.0, dtype=xp.float64, device=device)
    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_0 = utils._cast_bool(
        xp,
        (
            (p)
            ^ (
                (utils._view_float64_as_uint64(xp, ix))
                >> (xp.full((), 63, dtype=xp.uint64, device=device))
            )
        )
        != (xp.full((), 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond_0_0):
        sgn = utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda: xp.full((), -1.0, dtype=xp.float64, device=device),
            sgn,
            ...,
        )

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
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        (), dtype=xp.bool, device=device
    )
    r_break = xp.full((), False, dtype=xp.bool, device=device)
    while True:
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(xp, (a) > (b))
        if xp.any(cond_0_1):
            r_break = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_break,
                ...,
            )
            if xp.all(r_break):
                break

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
            )

        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(
            xp,
            (
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.astype(m, xp.uint64))
                    * (xp.full((), 3, dtype=xp.uint64, device=device)),
                )
            )
            < (ax),
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = cond_0_1_2
        if xp.any(cond_0_1_2_3):
            a = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m: (m) + (xp.full((), 1, dtype=xp.int32, device=device)),
                a,
                ...,
                m=m,
            )

        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = ~(cond_0_1_2)
        if xp.any(cond_0_1_2_3_4):
            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda m, ax: utils._cast_bool(
                    xp,
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.astype(m, xp.uint64))
                            * (xp.full((), 3, dtype=xp.uint64, device=device)),
                        )
                    )
                    == (ax),
                ),
                cond_0_0_0,
                ...,
                m=m,
                ax=ax,
            )
            cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda cond_0_0_0: cond_0_0_0,
                cond_0_1_2_3_4_5,
                ...,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5):
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda sgn, m: (
                        (
                            (sgn)
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        (xp.astype(m, xp.uint64))
                                        * (
                                            xp.full(
                                                (), 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                                )
                            )
                        )
                        + (
                            (sgn)
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (
                                        (xp.astype(m, xp.uint64))
                                        * (
                                            xp.full(
                                                (), 3, dtype=xp.uint64, device=device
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
                    sgn=sgn,
                    m=m,
                )
                r_break = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                )
                if xp.all(r_break):
                    break

                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5,
                    ...,
                )

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda r_break: ~(r_break),
                cond_0_1_2_3_4,
                ...,
                r_break=r_break,
            )
            cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_2_3_4_5_6,
                ...,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6):
                b = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda m: (m) - (xp.full((), 1, dtype=xp.int32, device=device)),
                    b,
                    ...,
                    m=m,
                )

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda r_break: ~(r_break),
                cond_0_1_2_3_4,
                ...,
                r_break=r_break,
            )

        m = ((a) + (b)) // (xp.full((), 2, dtype=xp.int32, device=device))
        if xp.all(r_break):
            break

    out = f
    return out
    return out


def divdd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    nh: utils.ShapedArray[Shape, Device, utils.float64],
    nl: utils.ShapedArray[Shape, Device, utils.float64],
    mh: utils.ShapedArray[Shape, Device, utils.float64],
    ml: utils.ShapedArray[Shape, Device, utils.float64],
    tl: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    nh = xp.asarray(nh, copy=True)
    nl = xp.asarray(nl, copy=True)
    mh = xp.asarray(mh, copy=True)
    ml = xp.asarray(ml, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    imh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    imh = (xp.full((), 1.0, dtype=xp.float64, device=device)) / (mh)
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th = (nh) * (imh)
    tl[0] = (utils.mul_add_float64(xp, nh, imh, -(th))) + (
        (
            (nl)
            + (
                (nh)
                * (
                    (
                        utils.mul_add_float64(
                            xp,
                            -(mh),
                            imh,
                            xp.full((), 1.0, dtype=xp.float64, device=device),
                        )
                    )
                    - ((ml) * (imh))
                )
            )
        )
        * (imh)
    )
    out = th
    return out
    return out


def tanpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded tangent function for binary64 half-revolution arguments"""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = tanpi_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def tanpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ix = x
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    ax = (utils._view_float64_as_uint64(xp, ix)) & (
        xp.full((), 9223372036854775807, dtype=xp.uint64, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_1_2 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0_1_2):
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda ax: utils._cast_bool(
                xp,
                (ax)
                >= (xp.full((), 4553139223271571456, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3,
            ...,
            ax=ax,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda cond_0_1_2_3: cond_0_1_2_3,
            cond,
            ...,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond):
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    >= (
                        xp.full((), 4814348001659060224, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2_3_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3_0):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda ax: utils._cast_bool(
                        xp,
                        (ax)
                        >= (
                            xp.full(
                                (), 9218868437227405312, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    ax=ax,
                )
                if xp.any(cond_0_1_2_3_4):
                    cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            > (
                                xp.full(
                                    (),
                                    9218868437227405312,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_3_4_5,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_2_3_4_5):
                        out = utils._apply_where_with_out(
                            xp, cond_0_1_2_3_4_5, lambda x: (x) + (x), out, ..., x=x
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

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4,
                        ...,
                        r_return=r_return,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full(
                            (), float("nan"), dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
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

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0,
                    ...,
                    r_return=r_return,
                )
                e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda ax: xp.astype(
                        (ax) >> (xp.full((), 52, dtype=xp.uint64, device=device)),
                        xp.int32,
                    ),
                    e,
                    ...,
                    ax=ax,
                )
                s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                s = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda e: (e) - (xp.full((), 1069, dtype=xp.int32, device=device)),
                    s,
                    ...,
                    e=e,
                )
                cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda s: utils._cast_bool(
                        xp, (s) > (xp.full((), 6, dtype=xp.int32, device=device))
                    ),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    s=s,
                )
                if xp.any(cond_0_1_2_3_4_5_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0,
                        lambda x: xp.copysign(
                            xp.full((), 0.0, dtype=xp.float64, device=device), x
                        ),
                        out,
                        ...,
                        x=x,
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

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0,
                    ...,
                    r_return=r_return,
                )
                m: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                    (), dtype=xp.int64, device=device
                )
                m = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda ax: xp.astype(ax, xp.int64),
                    m,
                    ...,
                    ax=ax,
                )
                sgn: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                    (), dtype=xp.int64, device=device
                )
                sgn = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda ix: (
                        (xp.astype(utils._view_float64_as_uint64(xp, ix), xp.int64))
                        >> (xp.full((), 63, dtype=xp.int64, device=device))
                    ),
                    sgn,
                    ...,
                    ix=ix,
                )
                iq: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                    (), dtype=xp.uint64, device=device
                )
                iq = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda m, sgn, s: (
                        (
                            (xp.astype(((m) ^ (sgn)) - (sgn), xp.uint64))
                            << (xp.astype(s, xp.uint64))
                        )
                        & (xp.full((), 127, dtype=xp.uint64, device=device))
                    ),
                    iq,
                    ...,
                    m=m,
                    sgn=sgn,
                    s=s,
                )
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda iq: utils._cast_bool(
                        xp,
                        ((iq) & (xp.full((), 31, dtype=xp.uint64, device=device)))
                        == (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_0,
                    ...,
                    iq=iq,
                )
                cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_2_3_4_5_6,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    jq: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        (), dtype=xp.int64, device=device
                    )
                    jq = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda iq: xp.astype(
                            (iq) >> (xp.full((), 5, dtype=xp.uint64, device=device)),
                            xp.int64,
                        ),
                        jq,
                        ...,
                        iq=iq,
                    )
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda jq: utils._cast_bool(
                            xp,
                            ((jq) & (xp.full((), 1, dtype=xp.int64, device=device)))
                            != (xp.full((), 0, dtype=xp.int64, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        jq=jq,
                    )
                    cond_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda cond_0_1_0: cond_0_1_0,
                        cond_0_1_2_3_4_5_6_7,
                        ...,
                        cond_0_1_0=cond_0_1_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7):
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda jq: utils._cast_bool(
                                xp,
                                ((jq) & (xp.full((), 2, dtype=xp.int64, device=device)))
                                != (xp.full((), 0, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2_0,
                            ...,
                            jq=jq,
                        )
                        cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda cond_0_1_2_0: cond_0_1_2_0,
                            cond_0_1_2_3_4_5_6_7_8,
                            ...,
                            cond_0_1_2_0=cond_0_1_2_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full(
                                    (), float("-inf"), dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6_7_8,
                                ...,
                            )

                        cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_7,
                            ...,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda cond_0_1_2_0: ~(cond_0_1_2_0),
                            cond_0_1_2_3_4_5_6_7_8_9,
                            ...,
                            cond_0_1_2_0=cond_0_1_2_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full(
                                    (), float("inf"), dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6_7_8_9,
                                ...,
                            )

                        cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_7,
                            ...,
                            r_return=r_return,
                        )

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6,
                        ...,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda cond_0_1_0: ~(cond_0_1_0),
                        cond_0_1_2_3_4_5_6_7_8_0,
                        ...,
                        cond_0_1_0=cond_0_1_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_0):
                        cond_0_1_2_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0,
                            lambda jq, sgn: utils._cast_bool(
                                xp,
                                (
                                    ((jq) ^ (sgn))
                                    & (xp.full((), 2, dtype=xp.int64, device=device))
                                )
                                != (xp.full((), 0, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2_0_0,
                            ...,
                            jq=jq,
                            sgn=sgn,
                        )
                        cond_0_1_2_3_4_5_6_7_8_9_0: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0,
                            lambda cond_0_1_2_0_0: cond_0_1_2_0_0,
                            cond_0_1_2_3_4_5_6_7_8_9_0,
                            ...,
                            cond_0_1_2_0_0=cond_0_1_2_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_0,
                                lambda: xp.full(
                                    (), -0.0, dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_0,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_0,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6_7_8_9_0,
                                ...,
                            )

                        cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_7_8_0,
                            ...,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0,
                            lambda cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                            cond_0_1_2_3_4_5_6_7_8_9_10,
                            ...,
                            cond_0_1_2_0_0=cond_0_1_2_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_10,
                                lambda: xp.full(
                                    (), 0.0, dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                            )
                            r_return = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_10,
                                lambda: xp.full((), True, dtype=xp.bool, device=device),
                                r_return,
                                ...,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_10,
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_5_6_7_8_9_10,
                                ...,
                            )

                        cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_7_8_0,
                            ...,
                            r_return=r_return,
                        )

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6,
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
                cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_2_3_4_5_6_7_0,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_0):
                    nl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    nh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    cond_0_1_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda iq: utils._cast_bool(
                            xp,
                            ((iq) & (xp.full((), 32, dtype=xp.uint64, device=device)))
                            != (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_0_0,
                        ...,
                        iq=iq,
                    )
                    cond_0_1_2_3_4_5_6_7_8_0_1: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda cond_0_1_0_0: cond_0_1_0_0,
                        cond_0_1_2_3_4_5_6_7_8_0_1,
                        ...,
                        cond_0_1_0_0=cond_0_1_0_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1):
                        nl = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0_1,
                            lambda iq: (
                                -(
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                (), 147, dtype=xp.uint64, device=device
                                            )
                                        )
                                        + (
                                            (
                                                (
                                                    xp.full(
                                                        (),
                                                        32,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                - (
                                                    (iq)
                                                    & (
                                                        xp.full(
                                                            (),
                                                            31,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            * (
                                                xp.full(
                                                    (),
                                                    2,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        ),
                                    )
                                )
                            ),
                            nl,
                            ...,
                            iq=iq,
                        )
                        nh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0_1,
                            lambda iq: (
                                -(
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    147,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (
                                                    (
                                                        xp.full(
                                                            (),
                                                            32,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                    - (
                                                        (iq)
                                                        & (
                                                            xp.full(
                                                                (),
                                                                31,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                                * (
                                                    xp.full(
                                                        (),
                                                        2,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                            ),
                            nh,
                            ...,
                            iq=iq,
                        )

                    cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6_7_0,
                        ...,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4_5_6_7_8_9_0_1: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda cond_0_1_0_0: ~(cond_0_1_0_0),
                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                        ...,
                        cond_0_1_0_0=cond_0_1_0_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1):
                        nl = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_0_1,
                            lambda iq: utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 147, dtype=xp.uint64, device=device))
                                + (
                                    (
                                        (iq)
                                        & (
                                            xp.full(
                                                (), 31, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                                ),
                            ),
                            nl,
                            ...,
                            iq=iq,
                        )
                        nh = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_0_1,
                            lambda iq: utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (
                                    (xp.full((), 147, dtype=xp.uint64, device=device))
                                    + (
                                        (
                                            (iq)
                                            & (
                                                xp.full(
                                                    (),
                                                    31,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        * (
                                            xp.full(
                                                (), 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full((), 1, dtype=xp.uint64, device=device)),
                            ),
                            nh,
                            ...,
                            iq=iq,
                        )

                    cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6_7_0,
                        ...,
                        r_return=r_return,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda nh, nl: (nh) + (nl),
                        out,
                        ...,
                        nh=nh,
                        nl=nl,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_0,
                        ...,
                    )

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_0,
                    ...,
                    r_return=r_return,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            e_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            e_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: xp.astype(
                    (ax) >> (xp.full((), 52, dtype=xp.uint64, device=device)), xp.int32
                ),
                e_0,
                ...,
                ax=ax,
            )
            s_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            s_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda e_0: (xp.full((), 1068, dtype=xp.int32, device=device)) - (e_0),
                s_0,
                ...,
                e_0=e_0,
            )
            s1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            s1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda e_0: (e_0) - (xp.full((), 1011, dtype=xp.int32, device=device)),
                s1,
                ...,
                e_0=e_0,
            )
            m_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                (), dtype=xp.int64, device=device
            )
            m_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: xp.astype(
                    (
                        (ax)
                        & (
                            xp.full(
                                (), 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    | (xp.full((), 4503599627370496, dtype=xp.uint64, device=device)),
                    xp.int64,
                ),
                m_0,
                ...,
                ax=ax,
            )
            ms: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                (), dtype=xp.int64, device=device
            )
            ms = utils._apply_where_with_out(
                xp,
                cond,
                lambda m_0, s1: (
                    (
                        xp.astype(
                            (xp.astype(m_0, xp.uint64)) << (xp.astype(s1, xp.uint64)),
                            xp.int64,
                        )
                    )
                    >> (xp.full((), 63, dtype=xp.int64, device=device))
                ),
                ms,
                ...,
                m_0=m_0,
                s1=s1,
            )
            sgn_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                (), dtype=xp.int64, device=device
            )
            sgn_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ix: (
                    (xp.astype(utils._view_float64_as_uint64(xp, ix), xp.int64))
                    >> (xp.full((), 63, dtype=xp.int64, device=device))
                ),
                sgn_0,
                ...,
                ix=ix,
            )
            iq_0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                (), dtype=xp.uint64, device=device
            )
            iq_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda m_0, ms, s_0: xp.astype(
                    (((m_0) ^ (ms)) >> (xp.astype(s_0, xp.int64)))
                    & (xp.full((), 63, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
                iq_0,
                ...,
                m_0=m_0,
                ms=ms,
                s_0=s_0,
            )
            iq_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda iq_0: (
                    ((iq_0) + (xp.full((), 1, dtype=xp.uint64, device=device)))
                    >> (xp.full((), 1, dtype=xp.uint64, device=device))
                ),
                iq_0,
                ...,
                iq_0=iq_0,
            )
            ms = utils._apply_where_with_out(
                xp, cond, lambda ms, sgn_0: (ms) ^ (sgn_0), ms, ..., ms=ms, sgn_0=sgn_0
            )
            sm: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                (), dtype=xp.int64, device=device
            )
            sm = utils._apply_where_with_out(
                xp,
                cond,
                lambda m_0, sgn_0: ((m_0) ^ (sgn_0)) - (sgn_0),
                sm,
                ...,
                m_0=m_0,
                sgn_0=sgn_0,
            )
            k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                (), dtype=xp.int64, device=device
            )
            k = utils._apply_where_with_out(
                xp,
                cond,
                lambda sm, e_0: xp.astype(
                    (xp.astype(sm, xp.uint64))
                    << (
                        xp.astype(
                            (e_0) - (xp.full((), 1005, dtype=xp.int32, device=device)),
                            xp.uint64,
                        )
                    ),
                    xp.int64,
                ),
                k,
                ...,
                sm=sm,
                e_0=e_0,
            )
            z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z = utils._apply_where_with_out(
                xp, cond, lambda k: xp.astype(k, xp.float64), z, ..., k=k
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda k: utils._cast_bool(
                    xp,
                    (
                        (xp.astype(k, xp.uint64))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                k=k,
            )
            if xp.any(cond_0_1_2_3_4_0):
                cond_0_1_2_3_4_5_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda k: utils._cast_bool(
                        xp, (k) == (xp.full((), 0, dtype=xp.int64, device=device))
                    ),
                    cond_0_1_2_3_4_5_0_1,
                    ...,
                    k=k,
                )
                if xp.any(cond_0_1_2_3_4_5_0_1):
                    cond_0_1_2_3_4_5_6_0: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda iq_0: utils._cast_bool(
                            xp,
                            ((iq_0) & (xp.full((), 31, dtype=xp.uint64, device=device)))
                            == (xp.full((), 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3_4_5_6_0,
                        ...,
                        iq_0=iq_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_0):
                        jq_0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                            (), dtype=xp.int64, device=device
                        )
                        jq_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_0,
                            lambda sm, s_0: (
                                (sm)
                                >> (
                                    xp.astype(
                                        (s_0)
                                        + (
                                            xp.full(
                                                (), 6, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.int64,
                                    )
                                )
                            ),
                            jq_0,
                            ...,
                            sm=sm,
                            s_0=s_0,
                        )
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_0,
                            lambda jq_0: utils._cast_bool(
                                xp,
                                (
                                    (jq_0)
                                    & (xp.full((), 1, dtype=xp.int64, device=device))
                                )
                                != (xp.full((), 0, dtype=xp.int64, device=device)),
                            ),
                            cond_0_0_0,
                            ...,
                            jq_0=jq_0,
                        )
                        cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_0,
                            lambda cond_0_0_0: cond_0_0_0,
                            cond_0_1_2_3_4_5_6_7_0_1,
                            ...,
                            cond_0_0_0=cond_0_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
                            cond_0_1_0_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_0_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_0_1,
                                lambda jq_0: utils._cast_bool(
                                    xp,
                                    (
                                        (jq_0)
                                        & (
                                            xp.full(
                                                (), 2, dtype=xp.int64, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.int64, device=device)),
                                ),
                                cond_0_1_0_0_1,
                                ...,
                                jq_0=jq_0,
                            )
                            cond_0_1_2_3_4_5_6_7_8_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_7_8_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_0_1,
                                lambda cond_0_1_0_0_1: cond_0_1_0_0_1,
                                cond_0_1_2_3_4_5_6_7_8_0_1_2,
                                ...,
                                cond_0_1_0_0_1=cond_0_1_0_0_1,
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2):
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                                    lambda: xp.full(
                                        (),
                                        float("-inf"),
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                )
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_6_7_8_0_1_2 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_0_1_2,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_6_7_8_0_1_2,
                                        ...,
                                    )
                                )

                            cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_0_1,
                                lambda r_return: ~(r_return),
                                cond_0_1_2_3_4_5_6_7_0_1,
                                ...,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_6_7_8_9_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_0_1,
                                    lambda cond_0_1_0_0_1: ~(cond_0_1_0_0_1),
                                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                                    ...,
                                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                                )
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2):
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                                    lambda: xp.full(
                                        (),
                                        float("inf"),
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                )
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                                        ...,
                                    )
                                )

                            cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_0_1,
                                lambda r_return: ~(r_return),
                                cond_0_1_2_3_4_5_6_7_0_1,
                                ...,
                                r_return=r_return,
                            )

                        cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_0,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_0,
                            ...,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_5_6_7_8_0_1_2_3: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros((), dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_0,
                            lambda cond_0_0_0: ~(cond_0_0_0),
                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                            ...,
                            cond_0_0_0=cond_0_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2_3):
                            cond_0_1_0_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_0_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                lambda jq_0, sgn_0: utils._cast_bool(
                                    xp,
                                    (
                                        ((jq_0) ^ (sgn_0))
                                        & (
                                            xp.full(
                                                (), 2, dtype=xp.int64, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.int64, device=device)),
                                ),
                                cond_0_1_0_0_1_2,
                                ...,
                                jq_0=jq_0,
                                sgn_0=sgn_0,
                            )
                            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                    lambda cond_0_1_0_0_1_2: cond_0_1_0_0_1_2,
                                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                                    ...,
                                    cond_0_1_0_0_1_2=cond_0_1_0_0_1_2,
                                )
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3):
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                                    lambda: xp.full(
                                        (), -0.0, dtype=xp.float64, device=device
                                    ),
                                    out,
                                    ...,
                                )
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                                        ...,
                                    )
                                )

                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                    lambda r_return: ~(r_return),
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                    ...,
                                    r_return=r_return,
                                )
                            )
                            cond_0_1_2_3_4_5_6_7_8_9_10_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                lambda cond_0_1_0_0_1_2: ~(cond_0_1_0_0_1_2),
                                cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                ...,
                                cond_0_1_0_0_1_2=cond_0_1_0_0_1_2,
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0):
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                    lambda: xp.full(
                                        (), 0.0, dtype=xp.float64, device=device
                                    ),
                                    out,
                                    ...,
                                )
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_6_7_8_9_10_0 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                        ...,
                                    )
                                )

                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3 = (
                                utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                    lambda r_return: ~(r_return),
                                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                                    ...,
                                    r_return=r_return,
                                )
                            )

                        cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_0,
                            lambda r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_0,
                            ...,
                            r_return=r_return,
                        )

                    cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_0_1,
                        ...,
                        r_return=r_return,
                    )
                    kq: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                        (), dtype=xp.uint64, device=device
                    )
                    kq = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda m_0, s1: (
                            ((xp.astype(m_0, xp.uint64)) << (xp.astype(s1, xp.uint64)))
                            >> (xp.full((), 58, dtype=xp.uint64, device=device))
                        ),
                        kq,
                        ...,
                        m_0=m_0,
                        s1=s1,
                    )
                    cond_0_1_2_3_4_5_6_7_0_1_2: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda kq: utils._cast_bool(
                            xp,
                            (kq) == (xp.full((), 16, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3_4_5_6_7_0_1_2,
                        ...,
                        kq=kq,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2,
                            lambda x: xp.copysign(
                                xp.full((), 1.0, dtype=xp.float64, device=device), x
                            ),
                            out,
                            ...,
                            x=x,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2_3_4_5_6_7_0_1_2,
                            ...,
                        )

                    cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_0_1,
                        ...,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda kq: utils._cast_bool(
                            xp,
                            (kq) == (xp.full((), 48, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                        ...,
                        kq=kq,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                            lambda x: (
                                -(
                                    xp.copysign(
                                        xp.full(
                                            (), 1.0, dtype=xp.float64, device=device
                                        ),
                                        x,
                                    )
                                )
                            ),
                            out,
                            ...,
                            x=x,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                            ...,
                        )

                    cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_0_1,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_0_1,
                        ...,
                        r_return=r_return,
                    )

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_0,
                    ...,
                    r_return=r_return,
                )
                z = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda x, z: (
                        (
                            xp.copysign(
                                xp.full((), 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                        * (z)
                    ),
                    z,
                    ...,
                    x=x,
                    z=z,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp, cond, lambda z: (z) * (z), z2, ..., z=z
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp, cond, lambda z2: (z2) * (z2), z4, ..., z2=z2
            )
            z3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z3 = utils._apply_where_with_out(
                xp, cond, lambda z, z2: (z) * (z2), z3, ..., z=z, z2=z2
            )
            f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            f = utils._apply_where_with_out(
                xp,
                cond,
                lambda z3, z2, z4: (
                    (z3)
                    * (
                        (
                            (
                                xp.full(
                                    (),
                                    6.281006949579927e-63,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        (),
                                        1.779055995675284e-104,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z4)
                            * (
                                (
                                    xp.full(
                                        (),
                                        5.099053215602634e-146,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            (),
                                            1.4640479742404237e-187,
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
                z3=z3,
                z2=z2,
                z4=z4,
            )
            eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            eps = utils._apply_where_with_out(
                xp,
                cond,
                lambda z3, z: (
                    (
                        (z3)
                        * (
                            xp.full(
                                (),
                                8.636168555094445e-78,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full(
                                (),
                                4.930380657631324e-32,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z,
                        )
                    )
                ),
                eps,
                ...,
                z3=z3,
                z=z,
            )
            tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl = [tl]
            tmp = utils._apply_where_with_out(
                xp,
                cond,
                lambda z, l_tl: mulddd(
                    xp,
                    device,
                    xp.full(
                        (), 2.6610324844426207e-21, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 1.0373161876273278e-37, dtype=xp.float64, device=device
                    ),
                    z,
                    l_tl,
                ),
                tmp,
                ...,
                z=z,
                l_tl=l_tl,
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda l_tl: l_tl[0], tl, ..., l_tl=l_tl
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda tmp: tmp, th, ..., tmp=tmp
            )
            tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl_0 = [tl]
            tmp_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda th, tl, f, l_tl_0: fastsumddd(xp, device, th, tl, f, l_tl_0),
                tmp_0,
                ...,
                th=th,
                tl=tl,
                f=f,
                l_tl_0=l_tl_0,
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda l_tl_0: l_tl_0[0], tl, ..., l_tl_0=l_tl_0
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda tmp_0: tmp_0, th, ..., tmp_0=tmp_0
            )
            cond_0_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda iq_0: utils._cast_bool(
                    xp, (iq_0) == (xp.full((), 32, dtype=xp.uint64, device=device))
                ),
                cond_0_0_0_1,
                ...,
                iq_0=iq_0,
            )
            cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_0_0_1: cond_0_0_0_1,
                cond_0_1_2_3_4_5_0_1_2,
                ...,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1_2):
                ith: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ith = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda th: (
                        (xp.full((), -1.0, dtype=xp.float64, device=device)) / (th)
                    ),
                    ith,
                    ...,
                    th=th,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda ith, th, tl: (
                        (
                            (
                                utils.mul_add_float64(
                                    xp,
                                    ith,
                                    th,
                                    xp.full((), 1.0, dtype=xp.float64, device=device),
                                )
                            )
                            + ((tl) * (ith))
                        )
                        * (ith)
                    ),
                    tl,
                    ...,
                    ith=ith,
                    th=th,
                    tl=tl,
                )
                th = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_0_1_2, lambda ith: ith, th, ..., ith=ith
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            cond_0_1_2_3_4_5_6_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_0_0_1: ~(cond_0_0_0_1),
                cond_0_1_2_3_4_5_6_0_1,
                ...,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0_1):
                nl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                nl_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda iq_0: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full((), 147, dtype=xp.uint64, device=device))
                        + ((iq_0) * (xp.full((), 2, dtype=xp.uint64, device=device))),
                    ),
                    nl_0,
                    ...,
                    iq_0=iq_0,
                )
                nh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                nh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda iq_0: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full((), 147, dtype=xp.uint64, device=device))
                            + (
                                (iq_0)
                                * (xp.full((), 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full((), 1, dtype=xp.uint64, device=device)),
                    ),
                    nh_0,
                    ...,
                    iq_0=iq_0,
                )
                nh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda nh_0, ms: (
                        (nh_0)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    ),
                    nh_0,
                    ...,
                    nh_0=nh_0,
                    ms=ms,
                )
                nl_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda nl_0, ms: (
                        (nl_0)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    ),
                    nl_0,
                    ...,
                    nl_0=nl_0,
                    ms=ms,
                )
                ml: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                mh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_ml: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_ml = [ml]
                tmp_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda th, tl, nh_0, nl_0, l_ml: muldd_acc(
                        xp, device, th, tl, nh_0, nl_0, l_ml
                    ),
                    tmp_0_1,
                    ...,
                    th=th,
                    tl=tl,
                    nh_0=nh_0,
                    nl_0=nl_0,
                    l_ml=l_ml,
                )
                ml = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_0_1, lambda l_ml: l_ml[0], ml, ..., l_ml=l_ml
                )
                mh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda tmp_0_1: tmp_0_1,
                    mh,
                    ...,
                    tmp_0_1=tmp_0_1,
                )
                dm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                dn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                e_dm: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_dm = [dm]
                tmp_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda mh, e_dm: fasttwosub(
                        xp,
                        device,
                        xp.full((), 1.0, dtype=xp.float64, device=device),
                        mh,
                        e_dm,
                    ),
                    tmp_0_1_2,
                    ...,
                    mh=mh,
                    e_dm=e_dm,
                )
                dm = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_0_1, lambda e_dm: e_dm[0], dm, ..., e_dm=e_dm
                )
                mh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda tmp_0_1_2: tmp_0_1_2,
                    mh,
                    ...,
                    tmp_0_1_2=tmp_0_1_2,
                )
                ml = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda dm, ml: (dm) - (ml),
                    ml,
                    ...,
                    dm=dm,
                    ml=ml,
                )
                tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                e_dn: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_dn = [dn]
                tmp_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda nh_0, th, e_dn: fasttwosum(xp, device, nh_0, th, e_dn),
                    tmp_0_1_2_3,
                    ...,
                    nh_0=nh_0,
                    th=th,
                    e_dn=e_dn,
                )
                dn = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_0_1, lambda e_dn: e_dn[0], dn, ..., e_dn=e_dn
                )
                nh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda tmp_0_1_2_3: tmp_0_1_2_3,
                    nh_0,
                    ...,
                    tmp_0_1_2_3=tmp_0_1_2_3,
                )
                nl_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda nl_0, dn, tl: (nl_0) + ((dn) + (tl)),
                    nl_0,
                    ...,
                    nl_0=nl_0,
                    dn=dn,
                    tl=tl,
                )
                imh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                imh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda mh: (
                        (xp.full((), 1.0, dtype=xp.float64, device=device)) / (mh)
                    ),
                    imh,
                    ...,
                    mh=mh,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda nh_0, imh: (nh_0) * (imh),
                    th,
                    ...,
                    nh_0=nh_0,
                    imh=imh,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda nh_0, imh, th, nl_0, mh, ml: (
                        (utils.mul_add_float64(xp, nh_0, imh, -(th)))
                        + (
                            (
                                (nl_0)
                                + (
                                    (nh_0)
                                    * (
                                        (
                                            utils.mul_add_float64(
                                                xp,
                                                -(mh),
                                                imh,
                                                xp.full(
                                                    (),
                                                    1.0,
                                                    dtype=xp.float64,
                                                    device=device,
                                                ),
                                            )
                                        )
                                        - ((ml) * (imh))
                                    )
                                )
                            )
                            * (imh)
                        )
                    ),
                    tl,
                    ...,
                    nh_0=nh_0,
                    imh=imh,
                    th=th,
                    nl_0=nl_0,
                    mh=mh,
                    ml=ml,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            eps = utils._apply_where_with_out(
                xp,
                cond,
                lambda eps, th: (eps) + ((eps) * ((th) * (th))),
                eps,
                ...,
                eps=eps,
                th=th,
            )
            lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            lb = utils._apply_where_with_out(
                xp,
                cond,
                lambda th, tl, eps: (th) + ((tl) - (eps)),
                lb,
                ...,
                th=th,
                tl=tl,
                eps=eps,
            )
            ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            ub = utils._apply_where_with_out(
                xp,
                cond,
                lambda th, tl, eps: (th) + ((tl) + (eps)),
                ub,
                ...,
                th=th,
                tl=tl,
                eps=eps,
            )
            cond_0_1_2_3_4_5_6_7_0_1_2_3: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda lb, ub: utils._cast_bool(xp, (lb) == (ub)),
                cond_0_1_2_3_4_5_6_7_0_1_2_3,
                ...,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_7_0_1_2_3, lambda lb: lb, out, ..., lb=lb
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_0_1_2_3,
                    ...,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            z = utils._apply_where_with_out(
                xp,
                cond,
                lambda z: (
                    (z)
                    * (
                        xp.full(
                            (), 1.0842021724855044e-19, dtype=xp.float64, device=device
                        )
                    )
                ),
                z,
                ...,
                z=z,
            )
            z2 = utils._apply_where_with_out(
                xp, cond, lambda z: (z) * (z), z2, ..., z=z
            )
            dz2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            dz2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda z, z2: utils.mul_add_float64(xp, z, z, -(z2)),
                dz2,
                ...,
                z=z,
                z2=z2,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda z2: (
                    (z2)
                    * (
                        (
                            xp.full(
                                (),
                                1.7255646049060546e-20,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z2)
                            * (
                                (
                                    xp.full(
                                        (),
                                        4.212795514202248e-24,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            (),
                                            1.0295197365311714e-27,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                tl,
                ...,
                z2=z2,
            )
            tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_tl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl_0_1 = [tl]
            tmp_0_1_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda z2, dz2, l_tl_0_1: polydd(
                    xp,
                    device,
                    z2,
                    dz2,
                    xp.full((), 5, dtype=xp.int32, device=device),
                    xp.full((), 213, dtype=xp.uint64, device=device),
                    l_tl_0_1,
                ),
                tmp_0_1_0,
                ...,
                z2=z2,
                dz2=dz2,
                l_tl_0_1=l_tl_0_1,
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda l_tl_0_1: l_tl_0_1[0], tl, ..., l_tl_0_1=l_tl_0_1
            )
            th = utils._apply_where_with_out(
                xp, cond, lambda tmp_0_1_0: tmp_0_1_0, th, ..., tmp_0_1_0=tmp_0_1_0
            )
            tmp_0_1_2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            l_tl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl_0_1_2 = [tl]
            tmp_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda th, tl, z, l_tl_0_1_2: mulddd(xp, device, th, tl, z, l_tl_0_1_2),
                tmp_0_1_2_0,
                ...,
                th=th,
                tl=tl,
                z=z,
                l_tl_0_1_2=l_tl_0_1_2,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond,
                lambda l_tl_0_1_2: l_tl_0_1_2[0],
                tl,
                ...,
                l_tl_0_1_2=l_tl_0_1_2,
            )
            th = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_0: tmp_0_1_2_0,
                th,
                ...,
                tmp_0_1_2_0=tmp_0_1_2_0,
            )
            cond_0_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda iq_0: utils._cast_bool(
                    xp, (iq_0) == (xp.full((), 32, dtype=xp.uint64, device=device))
                ),
                cond_0_0_0_0,
                ...,
                iq_0=iq_0,
            )
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_0_0_0: cond_0_0_0_0,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5,
                ...,
                cond_0_0_0_0=cond_0_0_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5):
                ith_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ith_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5,
                    lambda th: (
                        (xp.full((), -1.0, dtype=xp.float64, device=device)) / (th)
                    ),
                    ith_0,
                    ...,
                    th=th,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5,
                    lambda ith_0, th, tl: (
                        (
                            (
                                utils.mul_add_float64(
                                    xp,
                                    ith_0,
                                    th,
                                    xp.full((), 1.0, dtype=xp.float64, device=device),
                                )
                            )
                            + ((tl) * (ith_0))
                        )
                        * (ith_0)
                    ),
                    tl,
                    ...,
                    ith_0=ith_0,
                    th=th,
                    tl=tl,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4_5,
                    lambda ith_0: ith_0,
                    th,
                    ...,
                    ith_0=ith_0,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond_0_0_0_0: ~(cond_0_0_0_0),
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                ...,
                cond_0_0_0_0=cond_0_0_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4):
                nl_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                nl_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda iq_0: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full((), 147, dtype=xp.uint64, device=device))
                        + ((iq_0) * (xp.full((), 2, dtype=xp.uint64, device=device))),
                    ),
                    nl_0_1,
                    ...,
                    iq_0=iq_0,
                )
                nh_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                nh_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda iq_0: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full((), 147, dtype=xp.uint64, device=device))
                            + (
                                (iq_0)
                                * (xp.full((), 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full((), 1, dtype=xp.uint64, device=device)),
                    ),
                    nh_0_1,
                    ...,
                    iq_0=iq_0,
                )
                nh_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda nh_0_1, ms: (
                        (nh_0_1)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    ),
                    nh_0_1,
                    ...,
                    nh_0_1=nh_0_1,
                    ms=ms,
                )
                nl_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda nl_0_1, ms: (
                        (nl_0_1)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                (), 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    ),
                    nl_0_1,
                    ...,
                    nl_0_1=nl_0_1,
                    ms=ms,
                )
                ml_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                mh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                l_ml_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_ml_0 = [ml_0]
                tmp_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda th, tl, nh_0_1, nl_0_1, l_ml_0: muldd_acc(
                        xp, device, th, tl, nh_0_1, nl_0_1, l_ml_0
                    ),
                    tmp_0_1_2_3_0,
                    ...,
                    th=th,
                    tl=tl,
                    nh_0_1=nh_0_1,
                    nl_0_1=nl_0_1,
                    l_ml_0=l_ml_0,
                )
                ml_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda l_ml_0: l_ml_0[0],
                    ml_0,
                    ...,
                    l_ml_0=l_ml_0,
                )
                mh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda tmp_0_1_2_3_0: tmp_0_1_2_3_0,
                    mh_0,
                    ...,
                    tmp_0_1_2_3_0=tmp_0_1_2_3_0,
                )
                dm_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                dn_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                e_dm_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_dm_0 = [dm_0]
                tmp_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda mh_0, e_dm_0: fasttwosub(
                        xp,
                        device,
                        xp.full((), 1.0, dtype=xp.float64, device=device),
                        mh_0,
                        e_dm_0,
                    ),
                    tmp_0_1_2_3_4,
                    ...,
                    mh_0=mh_0,
                    e_dm_0=e_dm_0,
                )
                dm_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda e_dm_0: e_dm_0[0],
                    dm_0,
                    ...,
                    e_dm_0=e_dm_0,
                )
                mh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                    mh_0,
                    ...,
                    tmp_0_1_2_3_4=tmp_0_1_2_3_4,
                )
                ml_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda dm_0, ml_0: (dm_0) - (ml_0),
                    ml_0,
                    ...,
                    dm_0=dm_0,
                    ml_0=ml_0,
                )
                tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                e_dn_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_dn_0 = [dn_0]
                tmp_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda nh_0_1, th, e_dn_0: fasttwosum(
                        xp, device, nh_0_1, th, e_dn_0
                    ),
                    tmp_0_1_2_3_4_5,
                    ...,
                    nh_0_1=nh_0_1,
                    th=th,
                    e_dn_0=e_dn_0,
                )
                dn_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda e_dn_0: e_dn_0[0],
                    dn_0,
                    ...,
                    e_dn_0=e_dn_0,
                )
                nh_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda tmp_0_1_2_3_4_5: tmp_0_1_2_3_4_5,
                    nh_0_1,
                    ...,
                    tmp_0_1_2_3_4_5=tmp_0_1_2_3_4_5,
                )
                nl_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda nl_0_1, dn_0, tl: (nl_0_1) + ((dn_0) + (tl)),
                    nl_0_1,
                    ...,
                    nl_0_1=nl_0_1,
                    dn_0=dn_0,
                    tl=tl,
                )
                tmp_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                tl_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                tl_tl = [tl]
                tmp_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda nh_0_1, nl_0_1, mh_0, ml_0, tl_tl: divdd(
                        xp, device, nh_0_1, nl_0_1, mh_0, ml_0, tl_tl
                    ),
                    tmp_0_1_2_3_4_5_6,
                    ...,
                    nh_0_1=nh_0_1,
                    nl_0_1=nl_0_1,
                    mh_0=mh_0,
                    ml_0=ml_0,
                    tl_tl=tl_tl,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda tl_tl: tl_tl[0],
                    tl,
                    ...,
                    tl_tl=tl_tl,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda tmp_0_1_2_3_4_5_6: tmp_0_1_2_3_4_5_6,
                    th,
                    ...,
                    tmp_0_1_2_3_4_5_6=tmp_0_1_2_3_4_5_6,
                )

            cond = utils._apply_where_with_out(
                xp, cond, lambda r_return: ~(r_return), cond, ..., r_return=r_return
            )
            tmp_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            e_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_tl = [tl]
            tmp_0_1_2_3_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda th, tl, e_tl: fasttwosum(xp, device, th, tl, e_tl),
                tmp_0_1_2_3_0_1,
                ...,
                th=th,
                tl=tl,
                e_tl=e_tl,
            )
            tl = utils._apply_where_with_out(
                xp, cond, lambda e_tl: e_tl[0], tl, ..., e_tl=e_tl
            )
            th = utils._apply_where_with_out(
                xp,
                cond,
                lambda tmp_0_1_2_3_0_1: tmp_0_1_2_3_0_1,
                th,
                ...,
                tmp_0_1_2_3_0_1=tmp_0_1_2_3_0_1,
            )
            res = utils._apply_where_with_out(xp, cond, lambda th: th, res, ..., th=th)

        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda r_return: ~(r_return),
            cond_0_1_2,
            ...,
            r_return=r_return,
        )
        cond_0_1_2_3_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_0 = utils._apply_where_with_out(
            xp, cond_0_1_2, lambda cond: ~(cond), cond_0_1_2_3_0_0, ..., cond=cond
        )
        if xp.any(cond_0_1_2_3_0_0):
            cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda ax: utils._cast_bool(
                    xp, (ax) == (xp.full((), 0, dtype=xp.uint64, device=device))
                ),
                cond_0_1_2_3_4_0_1,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3_4_0_1):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_0_1, lambda x: x, out, ..., x=x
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

            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0,
                ...,
                r_return=r_return,
            )
            cond_0_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full((), 4368491638549381120, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_0_0_1_2,
                ...,
                ax=ax,
            )
            cond_0_1_2_3_4_5_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda cond_0_0_0_1_2: cond_0_0_0_1_2,
                cond_0_1_2_3_4_5_0_1_2_3,
                ...,
                cond_0_0_0_1_2=cond_0_0_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1_2_3):
                cond_0_1_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda ax: utils._cast_bool(
                        xp,
                        (ax)
                        < (
                            xp.full(
                                (), 481885160128643072, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_1_0_0_1_2_3,
                    ...,
                    ax=ax,
                )
                cond_0_1_2_3_4_5_6_0_1_2: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda cond_0_1_0_0_1_2_3: cond_0_1_0_0_1_2_3,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    ...,
                    cond_0_1_0_0_1_2_3=cond_0_1_0_0_1_2_3,
                )
                if xp.any(cond_0_1_2_3_4_5_6_0_1_2):
                    e_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    e_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda ax: xp.astype(
                            (ax) >> (xp.full((), 52, dtype=xp.uint64, device=device)),
                            xp.int32,
                        ),
                        e_0_1,
                        ...,
                        ax=ax,
                    )
                    sc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    sc = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda e_0_1: utils._view_uint64_as_float64(
                            xp,
                            (
                                xp.astype(
                                    (xp.full((), 2045, dtype=xp.int64, device=device))
                                    - (xp.astype(e_0_1, xp.int64)),
                                    xp.uint64,
                                )
                            )
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                        ),
                        sc,
                        ...,
                        e_0_1=e_0_1,
                    )
                    isc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    isc = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda e_0_1: utils._view_uint64_as_float64(
                            xp,
                            (
                                xp.astype(
                                    (xp.full((), 1, dtype=xp.int64, device=device))
                                    + (xp.astype(e_0_1, xp.int64)),
                                    xp.uint64,
                                )
                            )
                            << (xp.full((), 52, dtype=xp.uint64, device=device)),
                        ),
                        isc,
                        ...,
                        e_0_1=e_0_1,
                    )
                    z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda x, sc: (x) * (sc),
                        z_0,
                        ...,
                        x=x,
                        sc=sc,
                    )
                    tmp_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    l_tl_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    l_tl_0_1_2_3 = [tl]
                    tmp_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda z_0, l_tl_0_1_2_3: mulddd(
                            xp,
                            device,
                            xp.full(
                                (), 3.141592653589793, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (),
                                1.2246467991473532e-16,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z_0,
                            l_tl_0_1_2_3,
                        ),
                        tmp_0_1_2_3_4_5_6_7,
                        ...,
                        z_0=z_0,
                        l_tl_0_1_2_3=l_tl_0_1_2_3,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda l_tl_0_1_2_3: l_tl_0_1_2_3[0],
                        tl,
                        ...,
                        l_tl_0_1_2_3=l_tl_0_1_2_3,
                    )
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda tmp_0_1_2_3_4_5_6_7: tmp_0_1_2_3_4_5_6_7,
                        th,
                        ...,
                        tmp_0_1_2_3_4_5_6_7=tmp_0_1_2_3_4_5_6_7,
                    )
                    res = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda th, isc: (th) * (isc),
                        res,
                        ...,
                        th=th,
                        isc=isc,
                    )
                    cond_0_1_2_3_4_5_6_7_0_1_2_3_4: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda res: utils._cast_bool(
                            xp,
                            (xp.abs(res))
                            < (
                                xp.full(
                                    (),
                                    2.2250738585072014e-308,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                        ...,
                        res=res,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2_3_4):
                        o: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        o = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda x: xp.copysign(
                                xp.full(
                                    (),
                                    2.2250738585072014e-308,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                            ),
                            o,
                            ...,
                            x=x,
                        )
                        v0b: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        v0b = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda o, res, sc: ((o) + (res)) * (sc),
                            v0b,
                            ...,
                            o=o,
                            res=res,
                            sc=sc,
                        )
                        v0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        v0h = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda res, sc: (res) * (sc),
                            v0h,
                            ...,
                            res=res,
                            sc=sc,
                        )
                        tl = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda tl, th, v0h: (tl) + ((th) - (v0h)),
                            tl,
                            ...,
                            tl=tl,
                            th=th,
                            v0h=v0h,
                        )
                        v0b = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda v0b, tl: (v0b) + (tl),
                            v0b,
                            ...,
                            v0b=v0b,
                            tl=tl,
                        )
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda v0b, isc, o: ((v0b) * (isc)) - (o),
                            out,
                            ...,
                            v0b=v0b,
                            isc=isc,
                            o=o,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                            ...,
                        )

                    cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_0_1_2,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6_0_1_2,
                        ...,
                        r_return=r_return,
                    )

                cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0_1_2_3,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda cond_0_1_0_0_1_2_3: ~(cond_0_1_0_0_1_2_3),
                    cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5,
                    ...,
                    cond_0_1_0_0_1_2_3=cond_0_1_0_0_1_2_3,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5):
                    tmp_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros((), dtype=xp.float64, device=device)
                    l_tl_0_1_2_3_4: list[
                        utils.ShapedArray[Shape, Device, utils.float64]
                    ]
                    l_tl_0_1_2_3_4 = [tl]
                    tmp_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5,
                        lambda x, l_tl_0_1_2_3_4: mulddd(
                            xp,
                            device,
                            xp.full(
                                (), 3.141592653589793, dtype=xp.float64, device=device
                            ),
                            xp.full(
                                (),
                                1.2246467991473532e-16,
                                dtype=xp.float64,
                                device=device,
                            ),
                            x,
                            l_tl_0_1_2_3_4,
                        ),
                        tmp_0_1_2_3_4_5_6_7_8,
                        ...,
                        x=x,
                        l_tl_0_1_2_3_4=l_tl_0_1_2_3_4,
                    )
                    tl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5,
                        lambda l_tl_0_1_2_3_4: l_tl_0_1_2_3_4[0],
                        tl,
                        ...,
                        l_tl_0_1_2_3_4=l_tl_0_1_2_3_4,
                    )
                    th = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5,
                        lambda tmp_0_1_2_3_4_5_6_7_8: tmp_0_1_2_3_4_5_6_7_8,
                        th,
                        ...,
                        tmp_0_1_2_3_4_5_6_7_8=tmp_0_1_2_3_4_5_6_7_8,
                    )
                    res = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5,
                        lambda th: th,
                        res,
                        ...,
                        th=th,
                    )

                cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0_1_2_3,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda cond_0_0_0_1_2: ~(cond_0_0_0_1_2),
                cond_0_1_2_3_4_5_6_0_1_2_3,
                ...,
                cond_0_0_0_1_2=cond_0_0_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0_1_2_3):
                x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x2 = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_0_1_2_3, lambda x: (x) * (x), x2, ..., x=x
                )
                x3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x, x2: (x) * (x2),
                    x3,
                    ...,
                    x=x,
                    x2=x2,
                )
                f_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x3, x2: (
                        (x3)
                        * (
                            (
                                xp.full(
                                    (),
                                    10.33542556009994,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    (
                                        xp.full(
                                            (),
                                            40.80262463803622,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (x2)
                                        * (
                                            xp.full(
                                                (),
                                                163.0000102605464,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    f_0,
                    ...,
                    x3=x3,
                    x2=x2,
                )
                px1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                px0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                    Shape, Device, utils.float64
                ] = xp.zeros((), dtype=xp.float64, device=device)
                l_px1: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_px1 = [px1]
                tmp_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x, l_px1: mulddd(
                        xp,
                        device,
                        xp.full((), 3.141592653589793, dtype=xp.float64, device=device),
                        xp.full(
                            (), 1.2246467991473532e-16, dtype=xp.float64, device=device
                        ),
                        x,
                        l_px1,
                    ),
                    tmp_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    x=x,
                    l_px1=l_px1,
                )
                px1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda l_px1: l_px1[0],
                    px1,
                    ...,
                    l_px1=l_px1,
                )
                px0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tmp_0_1_2_3_4_5_6_7_8_9: tmp_0_1_2_3_4_5_6_7_8_9,
                    px0,
                    ...,
                    tmp_0_1_2_3_4_5_6_7_8_9=tmp_0_1_2_3_4_5_6_7_8_9,
                )
                tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_tl_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_tl_0_1_2_3_4_5 = [tl]
                tmp_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda px0, px1, f_0, l_tl_0_1_2_3_4_5: fastsumddd(
                        xp, device, px0, px1, f_0, l_tl_0_1_2_3_4_5
                    ),
                    tmp_0_0,
                    ...,
                    px0=px0,
                    px1=px1,
                    f_0=f_0,
                    l_tl_0_1_2_3_4_5=l_tl_0_1_2_3_4_5,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda l_tl_0_1_2_3_4_5: l_tl_0_1_2_3_4_5[0],
                    tl,
                    ...,
                    l_tl_0_1_2_3_4_5=l_tl_0_1_2_3_4_5,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tmp_0_0: tmp_0_0,
                    th,
                    ...,
                    tmp_0_0=tmp_0_0,
                )
                eps_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                eps_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x, x2: (
                        (x)
                        * (
                            (
                                (x2)
                                * (
                                    xp.full(
                                        (),
                                        7.549516567451064e-15,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            + (
                                xp.full(
                                    (),
                                    3.944304526105059e-31,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    eps_0,
                    ...,
                    x=x,
                    x2=x2,
                )
                lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                lb_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda th, tl, eps_0: (th) + ((tl) - (eps_0)),
                    lb_0,
                    ...,
                    th=th,
                    tl=tl,
                    eps_0=eps_0,
                )
                ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ub_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda th, tl, eps_0: (th) + ((tl) + (eps_0)),
                    ub_0,
                    ...,
                    th=th,
                    tl=tl,
                    eps_0=eps_0,
                )
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda lb_0, ub_0: utils._cast_bool(xp, (lb_0) == (ub_0)),
                    cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6,
                    ...,
                    lb_0=lb_0,
                    ub_0=ub_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6,
                        lambda lb_0: lb_0,
                        out,
                        ...,
                        lb_0=lb_0,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_0_1_2_3_4_5_6,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    ...,
                    r_return=r_return,
                )
                dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                dx2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x, x2: utils.mul_add_float64(xp, x, x, -(x2)),
                    dx2,
                    ...,
                    x=x,
                    x2=x2,
                )
                dx3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                dx3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x2, x, x3, dx2: (
                        (utils.mul_add_float64(xp, x2, x, -(x3))) + ((dx2) * (x))
                    ),
                    dx3,
                    ...,
                    x2=x2,
                    x=x,
                    x3=x3,
                    dx2=dx2,
                )
                dv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x2: (
                        (x2)
                        * (
                            (
                                xp.full(
                                    (),
                                    651.9097561458326,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        (),
                                        2607.6010593946085,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    ),
                    tl,
                    ...,
                    x2=x2,
                )
                tmp_0_1_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_tl_0_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_tl_0_0 = [tl]
                tmp_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x2, dx2, l_tl_0_0: polydd(
                        xp,
                        device,
                        x2,
                        dx2,
                        xp.full((), 3, dtype=xp.int32, device=device),
                        xp.full((), 223, dtype=xp.uint64, device=device),
                        l_tl_0_0,
                    ),
                    tmp_0_1_0_1,
                    ...,
                    x2=x2,
                    dx2=dx2,
                    l_tl_0_0=l_tl_0_0,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda l_tl_0_0: l_tl_0_0[0],
                    tl,
                    ...,
                    l_tl_0_0=l_tl_0_0,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tmp_0_1_0_1: tmp_0_1_0_1,
                    th,
                    ...,
                    tmp_0_1_0_1=tmp_0_1_0_1,
                )
                tmp_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                l_tl_0_1_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_tl_0_1_0 = [tl]
                tmp_0_1_2_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda x3, dx3, th, tl, l_tl_0_1_0: muldd_acc(
                        xp, device, x3, dx3, th, tl, l_tl_0_1_0
                    ),
                    tmp_0_1_2_0_1,
                    ...,
                    x3=x3,
                    dx3=dx3,
                    th=th,
                    tl=tl,
                    l_tl_0_1_0=l_tl_0_1_0,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda l_tl_0_1_0: l_tl_0_1_0[0],
                    tl,
                    ...,
                    l_tl_0_1_0=l_tl_0_1_0,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tmp_0_1_2_0_1: tmp_0_1_2_0_1,
                    th,
                    ...,
                    tmp_0_1_2_0_1=tmp_0_1_2_0_1,
                )
                tmp_0_1_2_3_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                e_dv: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_dv = [dv]
                tmp_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda px0, th, e_dv: fasttwosum(xp, device, px0, th, e_dv),
                    tmp_0_1_2_3_0_1_2,
                    ...,
                    px0=px0,
                    th=th,
                    e_dv=e_dv,
                )
                dv = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda e_dv: e_dv[0],
                    dv,
                    ...,
                    e_dv=e_dv,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tmp_0_1_2_3_0_1_2: tmp_0_1_2_3_0_1_2,
                    th,
                    ...,
                    tmp_0_1_2_3_0_1_2=tmp_0_1_2_3_0_1_2,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tl, px1, dv: ((tl) + (px1)) + (dv),
                    tl,
                    ...,
                    tl=tl,
                    px1=px1,
                    dv=dv,
                )
                tmp_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros((), dtype=xp.float64, device=device)
                )
                e_tl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_tl_0 = [tl]
                tmp_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda th, tl, e_tl_0: fasttwosum(xp, device, th, tl, e_tl_0),
                    tmp_0_1_2_3_4_0,
                    ...,
                    th=th,
                    tl=tl,
                    e_tl_0=e_tl_0,
                )
                tl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda e_tl_0: e_tl_0[0],
                    tl,
                    ...,
                    e_tl_0=e_tl_0,
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2_3,
                    lambda tmp_0_1_2_3_4_0: tmp_0_1_2_3_4_0,
                    th,
                    ...,
                    tmp_0_1_2_3_4_0=tmp_0_1_2_3_4_0,
                )
                res = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_0_1_2_3, lambda th: th, res, ..., th=th
                )

            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_0,
                ...,
                r_return=r_return,
            )

        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda r_return: ~(r_return),
            cond_0_1_2,
            ...,
            r_return=r_return,
        )
        ul: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ul = utils._apply_where_with_out(xp, cond_0_1_2, lambda tl: tl, ul, ..., tl=tl)
        uh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        uh = utils._apply_where_with_out(xp, cond_0_1_2, lambda th: th, uh, ..., th=th)
        er: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        er = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda ul: (
                (
                    (utils._view_float64_as_uint64(xp, ul))
                    + (xp.full((), 6, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
            ),
            er,
            ...,
            ul=ul,
        )
        de: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        de = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda uh, ul: (
                (
                    (
                        (utils._view_float64_as_uint64(xp, uh))
                        - (utils._view_float64_as_uint64(xp, ul))
                    )
                    >> (xp.full((), 52, dtype=xp.uint64, device=device))
                )
                & (xp.full((), 2047, dtype=xp.uint64, device=device))
            ),
            de,
            ...,
            uh=uh,
            ul=ul,
        )
        cond_0_1_2_3_4_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda er, de: (
                (
                    utils._cast_bool(
                        xp, (er) <= (xp.full((), 12, dtype=xp.uint64, device=device))
                    )
                )
                | (
                    utils._cast_bool(
                        xp, (de) > (xp.full((), 102, dtype=xp.uint64, device=device))
                    )
                )
            ),
            cond_0_1_2_3_4_0_1_2,
            ...,
            er=er,
            de=de,
        )
        if xp.any(cond_0_1_2_3_4_0_1_2):
            tmp_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros((), dtype=xp.float64, device=device)
            tmp_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda x, res: as_tanpi_database(xp, device, x, res),
                tmp_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                x=x,
                res=res,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2,
                lambda tmp_0_1_2_3_4_5_6_7_8_9_10: tmp_0_1_2_3_4_5_6_7_8_9_10,
                out,
                ...,
                tmp_0_1_2_3_4_5_6_7_8_9_10=tmp_0_1_2_3_4_5_6_7_8_9_10,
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

        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda r_return: ~(r_return),
            cond_0_1_2,
            ...,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp, cond_0_1_2, lambda res: res, out, ..., res=res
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

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
