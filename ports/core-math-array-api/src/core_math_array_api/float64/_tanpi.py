# Correctly-rounded tangent function for binary64 half-revolution arguments
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanpi/tanpi.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tanpi"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[229]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 4.7300152614670414e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4859781196792462e-16, dtype=xp.float64, device=device),
                xp.full(shape, 6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 7.053019709321352e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.215771490442798e-16, dtype=xp.float64, device=device),
                xp.full(shape, -6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 9.292017791417242e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.9191734830542063e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.232595164407831e-32, dtype=xp.float64, device=device),
                xp.full(shape, 9.460030522934083e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.9719562393584925e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.232595164407831e-32, dtype=xp.float64, device=device),
                xp.full(shape, 3.044756190499533e-16, dtype=xp.float64, device=device),
                xp.full(shape, 9.565383680045377e-16, dtype=xp.float64, device=device),
                xp.full(shape, 4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 5.154596998034989e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.6193644061242723e-14, dtype=xp.float64, device=device),
                xp.full(shape, -7.888609052210118e-31, dtype=xp.float64, device=device),
                xp.full(shape, 6.324804587121192e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.9869959626290963e-14, dtype=xp.float64, device=device),
                xp.full(shape, 7.888609052210118e-31, dtype=xp.float64, device=device),
                xp.full(shape, 5.3227224240105025e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.672182566436905e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.310887241768095e-30, dtype=xp.float64, device=device),
                xp.full(shape, 6.598483836318183e-14, dtype=xp.float64, device=device),
                xp.full(shape, 2.07297483450082e-13, dtype=xp.float64, device=device),
                xp.full(shape, -6.310887241768095e-30, dtype=xp.float64, device=device),
                xp.full(shape, 7.230876666481243e-14, dtype=xp.float64, device=device),
                xp.full(shape, 2.2716469014431327e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.310887241768095e-30, dtype=xp.float64, device=device),
                xp.full(shape, 2.152311206172029e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.761685073549034e-13, dtype=xp.float64, device=device),
                xp.full(shape, -2.524354896707238e-29, dtype=xp.float64, device=device),
                xp.full(shape, 3.683189778661054e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.1571081950418585e-12, dtype=xp.float64, device=device),
                xp.full(shape, 5.048709793414476e-29, dtype=xp.float64, device=device),
                xp.full(shape, 5.063144104335874e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.5906336322248056e-12, dtype=xp.float64, device=device),
                xp.full(shape, -5.048709793414476e-29, dtype=xp.float64, device=device),
                xp.full(shape, 3.720782895071451e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.1689184208759033e-11, dtype=xp.float64, device=device),
                xp.full(shape, 4.0389678347315804e-28, dtype=xp.float64, device=device),
                xp.full(shape, 2.6600735696506734e-11, dtype=xp.float64, device=device),
                xp.full(shape, 8.356867584422933e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.2311742677852644e-27, dtype=xp.float64, device=device),
                xp.full(shape, 9.416418299130756e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.9582550551677683e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.2924697071141057e-26, dtype=xp.float64, device=device),
                xp.full(shape, 2.8415272826066846e-10, dtype=xp.float64, device=device),
                xp.full(shape, 8.926921236012129e-10, dtype=xp.float64, device=device),
                xp.full(shape, 2.5849394142282115e-26, dtype=xp.float64, device=device),
                xp.full(shape, 1.2298183289334222e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.863588227427315e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0679515313825692e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9638891552115813e-7, dtype=xp.float64, device=device),
                xp.full(shape, 6.169739742478152e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.6469779601696886e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.2980997412817642e-7, dtype=xp.float64, device=device),
                xp.full(shape, 7.219693264428649e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.6469779601696886e-23, dtype=xp.float64, device=device),
                xp.full(shape, 3.2361236028460906e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.0166582136813314e-6, dtype=xp.float64, device=device),
                xp.full(shape, 5.293955920339377e-23, dtype=xp.float64, device=device),
                xp.full(shape, 7.924172683468177e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.489452268821197e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.0587911840678754e-22, dtype=xp.float64, device=device),
                xp.full(shape, 5.652446997294825e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.775768596337365e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.470329472543003e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.4971583686115285e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.845054401774347e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.3881317890172014e-21, dtype=xp.float64, device=device),
                xp.full(shape, 5.889727046057379e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.00018503123430704056, dtype=xp.float64, device=device),
                xp.full(shape, -6.776263578034403e-21, dtype=xp.float64, device=device),
                xp.full(shape, 5.891887614015306e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001850991105536073, dtype=xp.float64, device=device),
                xp.full(shape, 6.776263578034403e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.00013550697375431335, dtype=xp.float64, device=device),
                xp.full(shape, 0.00042570773897332296, dtype=xp.float64, device=device),
                xp.full(shape, 1.3552527156068805e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00017833292991614478, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005602494811346317, dtype=xp.float64, device=device),
                xp.full(shape, -2.710505431213761e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00040192521437566866, dtype=xp.float64, device=device),
                xp.full(shape, 0.0012626859718398071, dtype=xp.float64, device=device),
                xp.full(shape, -5.421010862427522e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0008034084128252969, dtype=xp.float64, device=device),
                xp.full(shape, 0.002523987327240911, dtype=xp.float64, device=device),
                xp.full(shape, 1.0842021724855044e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009068602941416568, dtype=xp.float64, device=device),
                xp.full(shape, 0.0028489933460715097, dtype=xp.float64, device=device),
                xp.full(shape, 1.0842021724855044e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013333836111766196, dtype=xp.float64, device=device),
                xp.full(shape, 0.0041889726590195195, dtype=xp.float64, device=device),
                xp.full(shape, -2.168404344971009e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.010396726272931965, dtype=xp.float64, device=device),
                xp.full(shape, 0.03267389881171746, dtype=xp.float64, device=device),
                xp.full(shape, -1.734723475976807e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0118869508517391, dtype=xp.float64, device=device),
                xp.full(shape, 0.03736132676057837, dtype=xp.float64, device=device),
                xp.full(shape, 1.734723475976807e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.01690579768975447, dtype=xp.float64, device=device),
                xp.full(shape, 0.05316112472139383, dtype=xp.float64, device=device),
                xp.full(shape, 1.734723475976807e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.03718418268553021, dtype=xp.float64, device=device),
                xp.full(shape, 0.11735184921280624, dtype=xp.float64, device=device),
                xp.full(shape, 3.469446951953614e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.05412630294955446, dtype=xp.float64, device=device),
                xp.full(shape, 0.17170087922733931, dtype=xp.float64, device=device),
                xp.full(shape, 6.938893903907228e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.06987851294171177, dtype=xp.float64, device=device),
                xp.full(shape, 0.2231257847757009, dtype=xp.float64, device=device),
                xp.full(shape, -6.938893903907228e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.09966711869753327, dtype=xp.float64, device=device),
                xp.full(shape, 0.3237639054241983, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.10234483371468589, dtype=xp.float64, device=device),
                xp.full(shape, 0.3330836001897263, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1023476186079835, dtype=xp.float64, device=device),
                xp.full(shape, 0.3330933198734586, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.10973245167988503, dtype=xp.float64, device=device),
                xp.full(shape, 0.35907296645266135, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.22378711739814902, dtype=xp.float64, device=device),
                xp.full(shape, 0.8475121486047265, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628914e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.23400189847406203, dtype=xp.float64, device=device),
                xp.full(shape, 0.9042144342912691, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7755575615628914e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.24478471169419852, dtype=xp.float64, device=device),
                xp.full(shape, 0.9677567749487057, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628914e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3863368970269599, dtype=xp.float64, device=device),
                xp.full(shape, 2.680416060023711, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251565e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.4280124558427595, dtype=xp.float64, device=device),
                xp.full(shape, 4.34609210855004, dtype=xp.float64, device=device),
                xp.full(shape, -2.220446049250313e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.4664196791119597, dtype=xp.float64, device=device),
                xp.full(shape, 9.443868939328663, dtype=xp.float64, device=device),
                xp.full(shape, 4.440892098500626e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.48292704243799284, dtype=xp.float64, device=device),
                xp.full(shape, 18.62621535668404, dtype=xp.float64, device=device),
                xp.full(shape, 8.881784197001252e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.097765655528944e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.049126849769467254, dtype=xp.float64, device=device),
                xp.full(shape, 5.3100671162822435e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.09849140335716425, dtype=xp.float64, device=device),
                xp.full(shape, 4.079064681800001e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.14833598753834742, dtype=xp.float64, device=device),
                xp.full(shape, 8.391794477636538e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.198912367379658, dtype=xp.float64, device=device),
                xp.full(shape, 9.389934381474096e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.25048696019130545, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2766990847826405e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.3033466836073424, dtype=xp.float64, device=device),
                xp.full(shape, 1.0216199149473033e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3578057213145241, dtype=xp.float64, device=device),
                xp.full(shape, 1.4349369327986523e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.41421356237309503, dtype=xp.float64, device=device),
                xp.full(shape, 1.741884799204787e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4729647758913199, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.2626469389262167e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5345111359507917, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9566641441253576e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5993769336819238, dtype=xp.float64, device=device),
                xp.full(shape, 4.1042270233610004e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6681786379192989, dtype=xp.float64, device=device),
                xp.full(shape, -4.623665809492506e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7416505462720354, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2923147594675738e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8206787908286604, dtype=xp.float64, device=device),
                xp.full(shape, 2.1564367263640407e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9063471690191471, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 8.769565272746272e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1033299757334756, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1244788699148428e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2185035255879764, dtype=xp.float64, device=device),
                xp.full(shape, 3.9251662671937787e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3483439134867201, dtype=xp.float64, device=device),
                xp.full(shape, 6.974100888958305e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.496605762665489, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3797277757262252e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.668399205583507, dtype=xp.float64, device=device),
                xp.full(shape, 2.945807107795785e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8708684117893895, dtype=xp.float64, device=device),
                xp.full(shape, 8.259485526521204e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.1143223575486405, dtype=xp.float64, device=device),
                xp.full(shape, 1.2537167179050217e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.414213562373095, dtype=xp.float64, device=device),
                xp.full(shape, 2.3237772982434003e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.7948127724904768, dtype=xp.float64, device=device),
                xp.full(shape, -9.53295779936916e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.2965582089383205, dtype=xp.float64, device=device),
                xp.full(shape, -4.271622592512587e-17, dtype=xp.float64, device=device),
                xp.full(shape, 3.9922237837700845, dtype=xp.float64, device=device),
                xp.full(shape, 2.95379181037367e-17, dtype=xp.float64, device=device),
                xp.full(shape, 5.027339492125848, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8658009130558321e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.7414524054149885, dtype=xp.float64, device=device),
                xp.full(shape, 5.362306887894472e-16, dtype=xp.float64, device=device),
                xp.full(shape, 10.15317038760886, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3792881581892444e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 20.355467624987188, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.02454369260617026, dtype=xp.float64, device=device),
                xp.full(shape, 9.567553118338697e-19, dtype=xp.float64, device=device),
                xp.full(shape, 4.928314952897997e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1615622354208456e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1875126696551896e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6931646863639206e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.8954607951315737e-13, dtype=xp.float64, device=device),
                xp.full(shape, 5.3513261844359426e-30, dtype=xp.float64, device=device),
                xp.full(shape, 7.068019738778885e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2048483746230456e-33, dtype=xp.float64, device=device),
                xp.full(shape, 10.33542556009994, dtype=xp.float64, device=device),
                xp.full(shape, -4.533124565157889e-16, dtype=xp.float64, device=device),
                xp.full(shape, 40.80262463803753, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2689610152651054e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, 162.99995197525544, dtype=xp.float64, device=device),
                xp.full(shape, 2.9213955720341702e-15, dtype=xp.float64, device=device),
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


def fasttwosub[Shape: tuple[int, ...], Device: _utils.Device](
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
    s = (x) - (y)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (x) - (s)
    e[0] = (z) - (y)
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


def mulddd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhl = _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + (ahlh)
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def fastsumddd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_tl = [tl]
    impure = fasttwosum(xp, shape, device, xh, ch, e_tl)
    tl = e_tl[0]
    th = impure
    l[0] = (xl) + (tl)
    out = th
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
    ch = (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (c)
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
                    (c)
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
                lambda shape, ch, c, i: (
                    (ch)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (c)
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
                c=c,
                i=i,
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, th, ch: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (c)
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
                c=c,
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
                lambda shape, cl, tl, c, i: (
                    (cl)
                    + (
                        (tl)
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
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                tl=tl,
                c=c,
                i=i,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_tanpi_database[Shape: tuple[int, ...], Device: _utils.Device](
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
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    aix: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    aix = (_utils._view_float64_as_uint64(xp, ix)) & (
        xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)
    )
    p: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    p = xp.full(shape, 0, dtype=xp.uint64, device=device)
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        ((aix) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
        - (xp.full(shape, 1022, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (e) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond):
        t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, aix, e: _utils._view_uint64_as_float64(
                xp,
                (aix)
                & (
                    ~(
                        (
                            xp.full(
                                shape,
                                18446744073709551615,
                                dtype=xp.uint64,
                                device=device,
                            )
                        )
                        >> (
                            xp.astype(
                                (xp.full(shape, 12, dtype=xp.int32, device=device))
                                + (e),
                                xp.uint64,
                            )
                        )
                    )
                ),
            ),
            t,
            ...,
            shape=shape,
            aix=aix,
            e=e,
        )
        ax = _utils._apply_where_with_out(
            xp, cond, lambda shape, ax, t: (ax) - (t), ax, ..., shape=shape, ax=ax, t=t
        )
        p = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, aix, e: (
                (
                    (
                        (aix)
                        | (
                            xp.full(
                                shape, 4503599627370496, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    >> (
                        xp.astype(
                            (xp.full(shape, 52, dtype=xp.int32, device=device)) - (e),
                            xp.uint64,
                        )
                    )
                )
                & (xp.full(shape, 1, dtype=xp.uint64, device=device))
            ),
            p,
            ...,
            shape=shape,
            aix=aix,
            e=e,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, p: _utils._cast_bool(
                xp, (p) != (xp.full(shape, 0, dtype=xp.uint64, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            p=p,
        )
        if xp.any(cond_0):
            ax = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: (
                    (xp.full(shape, 0.5, dtype=xp.float64, device=device)) - (ax)
                ),
                ax,
                ...,
                shape=shape,
                ax=ax,
            )

    sgn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sgn = xp.full(shape, 1.0, dtype=xp.float64, device=device)
    cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1 = _utils._cast_bool(
        xp,
        (
            (p)
            ^ (
                (_utils._view_float64_as_uint64(xp, ix))
                >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
            )
        )
        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
    )
    if xp.any(cond_0_1):
        sgn = _utils._apply_where_with_out(
            xp,
            cond_0_1,
            lambda shape: xp.full(shape, -1.0, dtype=xp.float64, device=device),
            sgn,
            ...,
            shape=shape,
        )

    a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b = xp.full(shape, 48, dtype=xp.int32, device=device)
    m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    m = xp.full(shape, 24, dtype=xp.int32, device=device)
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
            cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, a, b: _utils._cast_bool(xp, (a) > (b)),
                cond_0_1_2,
                ...,
                shape=shape,
                a=a,
                b=b,
            )
            if xp.any(cond_0_1_2):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2,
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
            cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = _utils._apply_where_with_out(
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
                cond_0_1_2_3,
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
                lambda shape, cond_0_1_2_3: cond_0_1_2_3,
                cond_0_0,
                ...,
                shape=shape,
                cond_0_1_2_3=cond_0_1_2_3,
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
                lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
                cond_0_0_1,
                ...,
                shape=shape,
                cond_0_1_2_3=cond_0_1_2_3,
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
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_0_0: cond_0_0_0,
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    cond_0_0_0=cond_0_0_0,
                )
                if xp.any(cond_0_1_0):
                    f = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, sgn, m: (
                            (
                                (sgn)
                                * (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            (xp.astype(m, xp.uint64))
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
                                                shape, 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                            )
                            + (
                                (sgn)
                                * (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            (xp.astype(m, xp.uint64))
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
                                    )
                                )
                            )
                        ),
                        f,
                        ...,
                        shape=shape,
                        sgn=sgn,
                        m=m,
                    )
                    r_break = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0,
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
                cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_0_0: ~(cond_0_0_0),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    cond_0_0_0=cond_0_0_0,
                )
                if xp.any(cond_0_1_0_1):
                    b = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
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


def divdd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    nh: _utils.ShapedArray[Shape, Device, _utils.float64],
    nl: _utils.ShapedArray[Shape, Device, _utils.float64],
    mh: _utils.ShapedArray[Shape, Device, _utils.float64],
    ml: _utils.ShapedArray[Shape, Device, _utils.float64],
    tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    nh = _utils._copy_array(xp, nh)
    nl = _utils._copy_array(xp, nl)
    mh = _utils._copy_array(xp, mh)
    ml = _utils._copy_array(xp, ml)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    imh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    imh = (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (mh)
    th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    th = (nh) * (imh)
    tl[0] = (_utils.mul_add_float64(xp, nh, imh, -(th))) + (
        (
            (nl)
            + (
                (nh)
                * (
                    (
                        _utils.mul_add_float64(
                            xp,
                            -(mh),
                            imh,
                            xp.full(shape, 1.0, dtype=xp.float64, device=device),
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


def tanpi[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly-rounded tangent function for binary64 half-revolution arguments"""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = tanpi_impl(xp, shape, device, x)
    return out


def tanpi_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    res: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ax: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (_utils._view_float64_as_uint64(xp, ix)) & (
        xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)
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
                >= (
                    xp.full(shape, 4553139223271571456, dtype=xp.uint64, device=device)
                ),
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
                            shape, 4814348001659060224, dtype=xp.uint64, device=device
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
                        >= (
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
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, ax: _utils._cast_bool(
                            xp,
                            (ax)
                            > (
                                xp.full(
                                    shape,
                                    9218868437227405312,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    if xp.any(cond_0_1_2_3):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: (x) + (x),
                            out,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        r_return = _utils._apply_where_with_out(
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

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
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
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, float("nan"), dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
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
                e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                e = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: xp.astype(
                        (ax) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                        xp.int32,
                    ),
                    e,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                s: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                s = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, e: (
                        (e) - (xp.full(shape, 1069, dtype=xp.int32, device=device))
                    ),
                    s,
                    ...,
                    shape=shape,
                    e=e,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, s: _utils._cast_bool(
                        xp, (s) > (xp.full(shape, 6, dtype=xp.int32, device=device))
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    s=s,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x: xp.copysign(
                            xp.full(shape, 0.0, dtype=xp.float64, device=device), x
                        ),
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
                m: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                    shape, dtype=xp.int64, device=device
                )
                m = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: xp.astype(ax, xp.int64),
                    m,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                sgn: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                    shape, dtype=xp.int64, device=device
                )
                sgn = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ix: (
                        (xp.astype(_utils._view_float64_as_uint64(xp, ix), xp.int64))
                        >> (xp.full(shape, 63, dtype=xp.int64, device=device))
                    ),
                    sgn,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                iq: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                    shape, dtype=xp.uint64, device=device
                )
                iq = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, m, sgn, s: (
                        (
                            (xp.astype(((m) ^ (sgn)) - (sgn), xp.uint64))
                            << (xp.astype(s, xp.uint64))
                        )
                        & (xp.full(shape, 127, dtype=xp.uint64, device=device))
                    ),
                    iq,
                    ...,
                    shape=shape,
                    m=m,
                    sgn=sgn,
                    s=s,
                )
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, iq: _utils._cast_bool(
                        xp,
                        ((iq) & (xp.full(shape, 31, dtype=xp.uint64, device=device)))
                        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    iq=iq,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, cond_0_1_0: cond_0_1_0,
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    jq: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    jq = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, iq: xp.astype(
                            (iq) >> (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                            xp.int64,
                        ),
                        jq,
                        ...,
                        shape=shape,
                        iq=iq,
                    )
                    cond_0_1_2_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, jq: _utils._cast_bool(
                            xp,
                            ((jq) & (xp.full(shape, 1, dtype=xp.int64, device=device)))
                            != (xp.full(shape, 0, dtype=xp.int64, device=device)),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        jq=jq,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        cond_0_1_2_3_0_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, jq: _utils._cast_bool(
                                xp,
                                (
                                    (jq)
                                    & (xp.full(shape, 2, dtype=xp.int64, device=device))
                                )
                                != (xp.full(shape, 0, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2_3_0_0,
                            ...,
                            shape=shape,
                            jq=jq,
                        )
                        cond_0_1_2_3_4: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, cond_0_1_2_3_0_0: cond_0_1_2_3_0_0,
                            cond_0_1_2_3_4,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape,
                                    float("-inf"),
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
                                shape=shape,
                            )
                            r_return = _utils._apply_where_with_out(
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

                            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, cond_0_1_2_3_0_0: ~(cond_0_1_2_3_0_0),
                            cond_0_1_2_3_4_0,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_0):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape: xp.full(
                                    shape, float("inf"), dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                                shape=shape,
                            )
                            r_return = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0_1,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0_1):
                        cond_0_1_2_3_0_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, jq, sgn: _utils._cast_bool(
                                xp,
                                (
                                    ((jq) ^ (sgn))
                                    & (xp.full(shape, 2, dtype=xp.int64, device=device))
                                )
                                != (xp.full(shape, 0, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2_3_0_0_1,
                            ...,
                            shape=shape,
                            jq=jq,
                            sgn=sgn,
                        )
                        cond_0_1_2_3_4_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, cond_0_1_2_3_0_0_1: cond_0_1_2_3_0_0_1,
                            cond_0_1_2_3_4_0_1,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_1=cond_0_1_2_3_0_0_1,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape: xp.full(
                                    shape, -0.0, dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                                shape=shape,
                            )
                            r_return = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0_1,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1_2: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, cond_0_1_2_3_0_0_1: ~(cond_0_1_2_3_0_0_1),
                            cond_0_1_2_3_4_0_1_2,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_1=cond_0_1_2_3_0_0_1,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape: xp.full(
                                    shape, 0.0, dtype=xp.float64, device=device
                                ),
                                out,
                                ...,
                                shape=shape,
                            )
                            r_return = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                        r_return=r_return,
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
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, cond_0_1_0: ~(cond_0_1_0),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    nl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    nh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    cond_0_1_2_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, iq: _utils._cast_bool(
                            xp,
                            (
                                (iq)
                                & (xp.full(shape, 32, dtype=xp.uint64, device=device))
                            )
                            != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_0_0_1,
                        ...,
                        shape=shape,
                        iq=iq,
                    )
                    cond_0_1_2_3_0_1_2: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, cond_0_1_2_0_0_1: cond_0_1_2_0_0_1,
                        cond_0_1_2_3_0_1_2,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0_1=cond_0_1_2_0_0_1,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2):
                        nl = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape, iq: (
                                -(
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                shape,
                                                147,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        32,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                - (
                                                    (iq)
                                                    & (
                                                        xp.full(
                                                            shape,
                                                            31,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            * (
                                                xp.full(
                                                    shape,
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
                            shape=shape,
                            iq=iq,
                        )
                        nh = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape, iq: (
                                -(
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    147,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            32,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                    - (
                                                        (iq)
                                                        & (
                                                            xp.full(
                                                                shape,
                                                                31,
                                                                dtype=xp.uint64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                                * (
                                                    xp.full(
                                                        shape,
                                                        2,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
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
                            ),
                            nh,
                            ...,
                            shape=shape,
                            iq=iq,
                        )

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1_2_3: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, cond_0_1_2_0_0_1: ~(cond_0_1_2_0_0_1),
                        cond_0_1_2_3_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0_1=cond_0_1_2_0_0_1,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3):
                        nl = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, iq: _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 147, dtype=xp.uint64, device=device))
                                + (
                                    (
                                        (iq)
                                        & (
                                            xp.full(
                                                shape,
                                                31,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                    )
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            ),
                            nl,
                            ...,
                            shape=shape,
                            iq=iq,
                        )
                        nh = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, iq: _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (
                                        xp.full(
                                            shape, 147, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (
                                            (iq)
                                            & (
                                                xp.full(
                                                    shape,
                                                    31,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        * (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            ),
                            nh,
                            ...,
                            shape=shape,
                            iq=iq,
                        )

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, nh, nl: (nh) + (nl),
                        out,
                        ...,
                        shape=shape,
                        nh=nh,
                        nl=nl,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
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

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            e_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            e_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: xp.astype(
                    (ax) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                    xp.int32,
                ),
                e_0,
                ...,
                shape=shape,
                ax=ax,
            )
            s_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            s_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, e_0: (
                    (xp.full(shape, 1068, dtype=xp.int32, device=device)) - (e_0)
                ),
                s_0,
                ...,
                shape=shape,
                e_0=e_0,
            )
            s1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            s1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, e_0: (
                    (e_0) - (xp.full(shape, 1011, dtype=xp.int32, device=device))
                ),
                s1,
                ...,
                shape=shape,
                e_0=e_0,
            )
            m_0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            m_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: xp.astype(
                    (
                        (ax)
                        & (
                            xp.full(
                                shape, 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    | (
                        xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device)
                    ),
                    xp.int64,
                ),
                m_0,
                ...,
                shape=shape,
                ax=ax,
            )
            ms: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            ms = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, m_0, s1: (
                    (
                        xp.astype(
                            (xp.astype(m_0, xp.uint64)) << (xp.astype(s1, xp.uint64)),
                            xp.int64,
                        )
                    )
                    >> (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                ms,
                ...,
                shape=shape,
                m_0=m_0,
                s1=s1,
            )
            sgn_0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            sgn_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ix: (
                    (xp.astype(_utils._view_float64_as_uint64(xp, ix), xp.int64))
                    >> (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                sgn_0,
                ...,
                shape=shape,
                ix=ix,
            )
            iq_0: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            iq_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, m_0, ms, s_0: xp.astype(
                    (((m_0) ^ (ms)) >> (xp.astype(s_0, xp.int64)))
                    & (xp.full(shape, 63, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
                iq_0,
                ...,
                shape=shape,
                m_0=m_0,
                ms=ms,
                s_0=s_0,
            )
            iq_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, iq_0: (
                    ((iq_0) + (xp.full(shape, 1, dtype=xp.uint64, device=device)))
                    >> (xp.full(shape, 1, dtype=xp.uint64, device=device))
                ),
                iq_0,
                ...,
                shape=shape,
                iq_0=iq_0,
            )
            ms = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ms, sgn_0: (ms) ^ (sgn_0),
                ms,
                ...,
                shape=shape,
                ms=ms,
                sgn_0=sgn_0,
            )
            sm: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            sm = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, m_0, sgn_0: ((m_0) ^ (sgn_0)) - (sgn_0),
                sm,
                ...,
                shape=shape,
                m_0=m_0,
                sgn_0=sgn_0,
            )
            k: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            k = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, sm, e_0: xp.astype(
                    (xp.astype(sm, xp.uint64))
                    << (
                        xp.astype(
                            (e_0)
                            - (xp.full(shape, 1005, dtype=xp.int32, device=device)),
                            xp.uint64,
                        )
                    ),
                    xp.int64,
                ),
                k,
                ...,
                shape=shape,
                sm=sm,
                e_0=e_0,
            )
            z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, k: xp.astype(k, xp.float64),
                z,
                ...,
                shape=shape,
                k=k,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, k: _utils._cast_bool(
                    xp,
                    (
                        (xp.astype(k, xp.uint64))
                        << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                k=k,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, k: _utils._cast_bool(
                        xp, (k) == (xp.full(shape, 0, dtype=xp.int64, device=device))
                    ),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    k=k,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    cond_0_1_2_3_0_1_2_3_4: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, iq_0: _utils._cast_bool(
                            xp,
                            (
                                (iq_0)
                                & (xp.full(shape, 31, dtype=xp.uint64, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3_0_1_2_3_4,
                        ...,
                        shape=shape,
                        iq_0=iq_0,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4):
                        jq_0: _utils.ShapedArray[Shape, Device, _utils.int64] = (
                            xp.zeros(shape, dtype=xp.int64, device=device)
                        )
                        jq_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, sm, s_0: (
                                (sm)
                                >> (
                                    xp.astype(
                                        (s_0)
                                        + (
                                            xp.full(
                                                shape, 6, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.int64,
                                    )
                                )
                            ),
                            jq_0,
                            ...,
                            shape=shape,
                            sm=sm,
                            s_0=s_0,
                        )
                        cond_0_1_2_3_0_0_1_2: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0_0_1_2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, jq_0: _utils._cast_bool(
                                xp,
                                (
                                    (jq_0)
                                    & (xp.full(shape, 1, dtype=xp.int64, device=device))
                                )
                                != (xp.full(shape, 0, dtype=xp.int64, device=device)),
                            ),
                            cond_0_1_2_3_0_0_1_2,
                            ...,
                            shape=shape,
                            jq_0=jq_0,
                        )
                        cond_0_1_2_3_4_0_1_2_3: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, cond_0_1_2_3_0_0_1_2: cond_0_1_2_3_0_0_1_2,
                            cond_0_1_2_3_4_0_1_2_3,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_1_2=cond_0_1_2_3_0_0_1_2,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2_3):
                            cond_0_1_2_3_4_0_0: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_0_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3,
                                lambda shape, jq_0: _utils._cast_bool(
                                    xp,
                                    (
                                        (jq_0)
                                        & (
                                            xp.full(
                                                shape, 2, dtype=xp.int64, device=device
                                            )
                                        )
                                    )
                                    != (
                                        xp.full(shape, 0, dtype=xp.int64, device=device)
                                    ),
                                ),
                                cond_0_1_2_3_4_0_0,
                                ...,
                                shape=shape,
                                jq_0=jq_0,
                            )
                            cond_0_1_2_3_4_5: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3,
                                lambda shape, cond_0_1_2_3_4_0_0: cond_0_1_2_3_4_0_0,
                                cond_0_1_2_3_4_5,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0_0=cond_0_1_2_3_4_0_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape: xp.full(
                                        shape,
                                        float("-inf"),
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape: xp.full(
                                        shape, False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5,
                                    ...,
                                    shape=shape,
                                )

                            cond_0_1_2_3_4_0_1_2_3 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2_3,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3,
                                lambda shape, cond_0_1_2_3_4_0_0: ~(cond_0_1_2_3_4_0_0),
                                cond_0_1_2_3_4_5_0,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0_0=cond_0_1_2_3_4_0_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape: xp.full(
                                        shape,
                                        float("inf"),
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape: xp.full(
                                        shape, False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5_0,
                                    ...,
                                    shape=shape,
                                )

                            cond_0_1_2_3_4_0_1_2_3 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2_3,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )

                        cond_0_1_2_3_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2_3_4,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1_2_3_4: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, cond_0_1_2_3_0_0_1_2: ~(cond_0_1_2_3_0_0_1_2),
                            cond_0_1_2_3_4_0_1_2_3_4,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_1_2=cond_0_1_2_3_0_0_1_2,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4):
                            cond_0_1_2_3_4_0_0_1: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_0_0_1 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape, jq_0, sgn_0: _utils._cast_bool(
                                    xp,
                                    (
                                        ((jq_0) ^ (sgn_0))
                                        & (
                                            xp.full(
                                                shape, 2, dtype=xp.int64, device=device
                                            )
                                        )
                                    )
                                    != (
                                        xp.full(shape, 0, dtype=xp.int64, device=device)
                                    ),
                                ),
                                cond_0_1_2_3_4_0_0_1,
                                ...,
                                shape=shape,
                                jq_0=jq_0,
                                sgn_0=sgn_0,
                            )
                            cond_0_1_2_3_4_5_0_1: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape, cond_0_1_2_3_4_0_0_1: (
                                    cond_0_1_2_3_4_0_0_1
                                ),
                                cond_0_1_2_3_4_5_0_1,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0_0_1=cond_0_1_2_3_4_0_0_1,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1,
                                    lambda shape: xp.full(
                                        shape, -0.0, dtype=xp.float64, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1,
                                    lambda shape: xp.full(
                                        shape, False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5_0_1,
                                    ...,
                                    shape=shape,
                                )

                            cond_0_1_2_3_4_0_1_2_3_4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2_3_4,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape, cond_0_1_2_3_4_0_0_1: (
                                    ~(cond_0_1_2_3_4_0_0_1)
                                ),
                                cond_0_1_2_3_4_5_0_1_2,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0_0_1=cond_0_1_2_3_4_0_0_1,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2,
                                    lambda shape: xp.full(
                                        shape, 0.0, dtype=xp.float64, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2,
                                    lambda shape: xp.full(
                                        shape, False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5_0_1_2,
                                    ...,
                                    shape=shape,
                                )

                            cond_0_1_2_3_4_0_1_2_3_4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2_3_4,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )

                        cond_0_1_2_3_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2_3_4,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    kq: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                        shape, dtype=xp.uint64, device=device
                    )
                    kq = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, m_0, s1: (
                            ((xp.astype(m_0, xp.uint64)) << (xp.astype(s1, xp.uint64)))
                            >> (xp.full(shape, 58, dtype=xp.uint64, device=device))
                        ),
                        kq,
                        ...,
                        shape=shape,
                        m_0=m_0,
                        s1=s1,
                    )
                    cond_0_1_2_3_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, kq: _utils._cast_bool(
                            xp,
                            (kq)
                            == (xp.full(shape, 16, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        kq=kq,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, x: xp.copysign(
                                xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                            ),
                            out,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2_3_4_5,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1_2_3_4_5_6: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, kq: _utils._cast_bool(
                            xp,
                            (kq)
                            == (xp.full(shape, 48, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                        kq=kq,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5_6):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6,
                            lambda shape, x: (
                                -(
                                    xp.copysign(
                                        xp.full(
                                            shape, 1.0, dtype=xp.float64, device=device
                                        ),
                                        x,
                                    )
                                )
                            ),
                            out,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2_3_4_5_6,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                z = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x, z: (
                        (
                            xp.copysign(
                                xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                            )
                        )
                        * (z)
                    ),
                    z,
                    ...,
                    shape=shape,
                    x=x,
                    z=z,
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
            z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, z2: (z2) * (z2), z4, ..., shape=shape, z2=z2
            )
            z3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z3 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, z2: (z) * (z2),
                z3,
                ...,
                shape=shape,
                z=z,
                z2=z2,
            )
            f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z3, z2, z4: (
                    (z3)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    6.281006949579927e-63,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        shape,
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
                                        shape,
                                        5.099053215602634e-146,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            shape,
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
                shape=shape,
                z3=z3,
                z2=z2,
                z4=z4,
            )
            eps: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            eps = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z3, z: (
                    (
                        (z3)
                        * (
                            xp.full(
                                shape,
                                8.636168555094445e-78,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full(
                                shape,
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
                shape=shape,
                z3=z3,
                z=z,
            )
            impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_tl = [tl]
            impure = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, l_tl: mulddd(
                    xp,
                    shape,
                    device,
                    xp.full(
                        shape, 2.6610324844426207e-21, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        shape, 1.0373161876273278e-37, dtype=xp.float64, device=device
                    ),
                    z,
                    l_tl,
                ),
                impure,
                ...,
                shape=shape,
                z=z,
                l_tl=l_tl,
            )
            tl = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, l_tl: l_tl[0], tl, ..., shape=shape, l_tl=l_tl
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure: impure,
                th,
                ...,
                shape=shape,
                impure=impure,
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_tl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_tl_0 = [tl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, tl, f, l_tl_0: fastsumddd(
                    xp, shape, device, th, tl, f, l_tl_0
                ),
                impure_0,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                f=f,
                l_tl_0=l_tl_0,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_tl_0: l_tl_0[0],
                tl,
                ...,
                shape=shape,
                l_tl_0=l_tl_0,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0: impure_0,
                th,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, iq_0: _utils._cast_bool(
                    xp, (iq_0) == (xp.full(shape, 32, dtype=xp.uint64, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                iq_0=iq_0,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1_2):
                ith: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ith = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, th: (
                        (xp.full(shape, -1.0, dtype=xp.float64, device=device)) / (th)
                    ),
                    ith,
                    ...,
                    shape=shape,
                    th=th,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, ith, th, tl: (
                        (
                            (
                                _utils.mul_add_float64(
                                    xp,
                                    ith,
                                    th,
                                    xp.full(
                                        shape, 1.0, dtype=xp.float64, device=device
                                    ),
                                )
                            )
                            + ((tl) * (ith))
                        )
                        * (ith)
                    ),
                    tl,
                    ...,
                    shape=shape,
                    ith=ith,
                    th=th,
                    tl=tl,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, ith: ith,
                    th,
                    ...,
                    shape=shape,
                    ith=ith,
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
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3):
                nl_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                nl_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, iq_0: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 147, dtype=xp.uint64, device=device))
                        + (
                            (iq_0) * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    nl_0,
                    ...,
                    shape=shape,
                    iq_0=iq_0,
                )
                nh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                nh_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, iq_0: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full(shape, 147, dtype=xp.uint64, device=device))
                            + (
                                (iq_0)
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    nh_0,
                    ...,
                    shape=shape,
                    iq_0=iq_0,
                )
                nh_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, nh_0, ms: (
                        (nh_0)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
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
                    shape=shape,
                    nh_0=nh_0,
                    ms=ms,
                )
                nl_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, nl_0, ms: (
                        (nl_0)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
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
                    shape=shape,
                    nl_0=nl_0,
                    ms=ms,
                )
                ml: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                mh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                l_ml: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_ml = [ml]
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, th, tl, nh_0, nl_0, l_ml: muldd_acc(
                        xp, shape, device, th, tl, nh_0, nl_0, l_ml
                    ),
                    impure_0_1,
                    ...,
                    shape=shape,
                    th=th,
                    tl=tl,
                    nh_0=nh_0,
                    nl_0=nl_0,
                    l_ml=l_ml,
                )
                ml = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, l_ml: l_ml[0],
                    ml,
                    ...,
                    shape=shape,
                    l_ml=l_ml,
                )
                mh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1: impure_0_1,
                    mh,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                )
                dm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dn: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                e_dm: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_dm = [dm]
                impure_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, mh, e_dm: fasttwosub(
                        xp,
                        shape,
                        device,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        mh,
                        e_dm,
                    ),
                    impure_0_1_2,
                    ...,
                    shape=shape,
                    mh=mh,
                    e_dm=e_dm,
                )
                dm = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, e_dm: e_dm[0],
                    dm,
                    ...,
                    shape=shape,
                    e_dm=e_dm,
                )
                mh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1_2: impure_0_1_2,
                    mh,
                    ...,
                    shape=shape,
                    impure_0_1_2=impure_0_1_2,
                )
                ml = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, dm, ml: (dm) - (ml),
                    ml,
                    ...,
                    shape=shape,
                    dm=dm,
                    ml=ml,
                )
                impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                e_dn: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_dn = [dn]
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, nh_0, th, e_dn: fasttwosum(
                        xp, shape, device, nh_0, th, e_dn
                    ),
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    nh_0=nh_0,
                    th=th,
                    e_dn=e_dn,
                )
                dn = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, e_dn: e_dn[0],
                    dn,
                    ...,
                    shape=shape,
                    e_dn=e_dn,
                )
                nh_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                    nh_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3=impure_0_1_2_3,
                )
                nl_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, nl_0, dn, tl: (nl_0) + ((dn) + (tl)),
                    nl_0,
                    ...,
                    shape=shape,
                    nl_0=nl_0,
                    dn=dn,
                    tl=tl,
                )
                imh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                imh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, mh: (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (mh)
                    ),
                    imh,
                    ...,
                    shape=shape,
                    mh=mh,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, nh_0, imh: (nh_0) * (imh),
                    th,
                    ...,
                    shape=shape,
                    nh_0=nh_0,
                    imh=imh,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, nh_0, imh, th, nl_0, mh, ml: (
                        (_utils.mul_add_float64(xp, nh_0, imh, -(th)))
                        + (
                            (
                                (nl_0)
                                + (
                                    (nh_0)
                                    * (
                                        (
                                            _utils.mul_add_float64(
                                                xp,
                                                -(mh),
                                                imh,
                                                xp.full(
                                                    shape,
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
                    shape=shape,
                    nh_0=nh_0,
                    imh=imh,
                    th=th,
                    nl_0=nl_0,
                    mh=mh,
                    ml=ml,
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
            eps = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, eps, th: (eps) + ((eps) * ((th) * (th))),
                eps,
                ...,
                shape=shape,
                eps=eps,
                th=th,
            )
            lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, tl, eps: (th) + ((tl) - (eps)),
                lb,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                eps=eps,
            )
            ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, tl, eps: (th) + ((tl) + (eps)),
                ub,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                eps=eps,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, lb, ub: _utils._cast_bool(xp, (lb) == (ub)),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                lb=lb,
                ub=ub,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, lb: lb,
                    out,
                    ...,
                    shape=shape,
                    lb=lb,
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

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            z = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z: (
                    (z)
                    * (
                        xp.full(
                            shape,
                            1.0842021724855044e-19,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                z,
                ...,
                shape=shape,
                z=z,
            )
            z2 = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            dz2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dz2 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, z2: _utils.mul_add_float64(xp, z, z, -(z2)),
                dz2,
                ...,
                shape=shape,
                z=z,
                z2=z2,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z2: (
                    (z2)
                    * (
                        (
                            xp.full(
                                shape,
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
                                        shape,
                                        4.212795514202248e-24,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            shape,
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
                shape=shape,
                z2=z2,
            )
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            l_tl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_tl_0_1 = [tl]
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z2, dz2, l_tl_0_1: polydd(
                    xp,
                    shape,
                    device,
                    z2,
                    dz2,
                    xp.full(shape, 5, dtype=xp.int32, device=device),
                    xp.full(shape, 213, dtype=xp.uint64, device=device),
                    l_tl_0_1,
                ),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                z2=z2,
                dz2=dz2,
                l_tl_0_1=l_tl_0_1,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_tl_0_1: l_tl_0_1[0],
                tl,
                ...,
                shape=shape,
                l_tl_0_1=l_tl_0_1,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                th,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
            )
            impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            l_tl_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_tl_0_1_2 = [tl]
            impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, tl, z, l_tl_0_1_2: mulddd(
                    xp, shape, device, th, tl, z, l_tl_0_1_2
                ),
                impure_0_1_2_3_4_5,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                z=z,
                l_tl_0_1_2=l_tl_0_1_2,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_tl_0_1_2: l_tl_0_1_2[0],
                tl,
                ...,
                shape=shape,
                l_tl_0_1_2=l_tl_0_1_2,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
                th,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
            )
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, iq_0: _utils._cast_bool(
                    xp, (iq_0) == (xp.full(shape, 32, dtype=xp.uint64, device=device))
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                iq_0=iq_0,
            )
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                ith_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ith_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, th: (
                        (xp.full(shape, -1.0, dtype=xp.float64, device=device)) / (th)
                    ),
                    ith_0,
                    ...,
                    shape=shape,
                    th=th,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, ith_0, th, tl: (
                        (
                            (
                                _utils.mul_add_float64(
                                    xp,
                                    ith_0,
                                    th,
                                    xp.full(
                                        shape, 1.0, dtype=xp.float64, device=device
                                    ),
                                )
                            )
                            + ((tl) * (ith_0))
                        )
                        * (ith_0)
                    ),
                    tl,
                    ...,
                    shape=shape,
                    ith_0=ith_0,
                    th=th,
                    tl=tl,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, ith_0: ith_0,
                    th,
                    ...,
                    shape=shape,
                    ith_0=ith_0,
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
            cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                nl_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                nl_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, iq_0: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 147, dtype=xp.uint64, device=device))
                        + (
                            (iq_0) * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    nl_0_1,
                    ...,
                    shape=shape,
                    iq_0=iq_0,
                )
                nh_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                nh_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, iq_0: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full(shape, 147, dtype=xp.uint64, device=device))
                            + (
                                (iq_0)
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    nh_0_1,
                    ...,
                    shape=shape,
                    iq_0=iq_0,
                )
                nh_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, nh_0_1, ms: (
                        (nh_0_1)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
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
                    shape=shape,
                    nh_0_1=nh_0_1,
                    ms=ms,
                )
                nl_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, nl_0_1, ms: (
                        (nl_0_1)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 211, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (ms)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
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
                    shape=shape,
                    nl_0_1=nl_0_1,
                    ms=ms,
                )
                ml_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                mh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                l_ml_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_ml_0 = [ml_0]
                impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, th, tl, nh_0_1, nl_0_1, l_ml_0: muldd_acc(
                        xp, shape, device, th, tl, nh_0_1, nl_0_1, l_ml_0
                    ),
                    impure_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    th=th,
                    tl=tl,
                    nh_0_1=nh_0_1,
                    nl_0_1=nl_0_1,
                    l_ml_0=l_ml_0,
                )
                ml_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, l_ml_0: l_ml_0[0],
                    ml_0,
                    ...,
                    shape=shape,
                    l_ml_0=l_ml_0,
                )
                mh_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
                    mh_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
                )
                dm_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dn_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_dm_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_dm_0 = [dm_0]
                impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, mh_0, e_dm_0: fasttwosub(
                        xp,
                        shape,
                        device,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        mh_0,
                        e_dm_0,
                    ),
                    impure_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    mh_0=mh_0,
                    e_dm_0=e_dm_0,
                )
                dm_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, e_dm_0: e_dm_0[0],
                    dm_0,
                    ...,
                    shape=shape,
                    e_dm_0=e_dm_0,
                )
                mh_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
                    mh_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
                )
                ml_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, dm_0, ml_0: (dm_0) - (ml_0),
                    ml_0,
                    ...,
                    shape=shape,
                    dm_0=dm_0,
                    ml_0=ml_0,
                )
                impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_dn_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_dn_0 = [dn_0]
                impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, nh_0_1, th, e_dn_0: fasttwosum(
                        xp, shape, device, nh_0_1, th, e_dn_0
                    ),
                    impure_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    nh_0_1=nh_0_1,
                    th=th,
                    e_dn_0=e_dn_0,
                )
                dn_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, e_dn_0: e_dn_0[0],
                    dn_0,
                    ...,
                    shape=shape,
                    e_dn_0=e_dn_0,
                )
                nh_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
                    nh_0_1,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
                )
                nl_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, nl_0_1, dn_0, tl: (nl_0_1) + ((dn_0) + (tl)),
                    nl_0_1,
                    ...,
                    shape=shape,
                    nl_0_1=nl_0_1,
                    dn_0=dn_0,
                    tl=tl,
                )
                impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                tl_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                tl_tl = [tl]
                impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, nh_0_1, nl_0_1, mh_0, ml_0, tl_tl: divdd(
                        xp, shape, device, nh_0_1, nl_0_1, mh_0, ml_0, tl_tl
                    ),
                    impure_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    shape=shape,
                    nh_0_1=nh_0_1,
                    nl_0_1=nl_0_1,
                    mh_0=mh_0,
                    ml_0=ml_0,
                    tl_tl=tl_tl,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, tl_tl: tl_tl[0],
                    tl,
                    ...,
                    shape=shape,
                    tl_tl=tl_tl,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9: (
                        impure_0_1_2_3_4_5_6_7_8_9
                    ),
                    th,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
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
            impure_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            e_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_tl = [tl]
            impure_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, tl, e_tl: fasttwosum(xp, shape, device, th, tl, e_tl),
                impure_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                e_tl=e_tl,
            )
            tl = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, e_tl: e_tl[0], tl, ..., shape=shape, e_tl=e_tl
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10: (
                    impure_0_1_2_3_4_5_6_7_8_9_10
                ),
                th,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
            )
            res = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, th: th, res, ..., shape=shape, th=th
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
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0_1,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0_1):
            cond_0_1_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ax: _utils._cast_bool(
                    xp, (ax) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
                ),
                cond_0_1_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape, x: x,
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full(
                            shape, 4368491638549381120, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0_1: cond_0_0_0_1,
                cond_0_1_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        < (
                            xp.full(
                                shape,
                                481885160128643072,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                cond_0_1_2_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    e_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                        shape, dtype=xp.int32, device=device
                    )
                    e_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, ax: xp.astype(
                            (ax)
                            >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                            xp.int32,
                        ),
                        e_0_1,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    sc: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    sc = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, e_0_1: _utils._view_uint64_as_float64(
                            xp,
                            (
                                xp.astype(
                                    (
                                        xp.full(
                                            shape, 2045, dtype=xp.int64, device=device
                                        )
                                    )
                                    - (xp.astype(e_0_1, xp.int64)),
                                    xp.uint64,
                                )
                            )
                            << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                        ),
                        sc,
                        ...,
                        shape=shape,
                        e_0_1=e_0_1,
                    )
                    isc: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    isc = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, e_0_1: _utils._view_uint64_as_float64(
                            xp,
                            (
                                xp.astype(
                                    (xp.full(shape, 1, dtype=xp.int64, device=device))
                                    + (xp.astype(e_0_1, xp.int64)),
                                    xp.uint64,
                                )
                            )
                            << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                        ),
                        isc,
                        ...,
                        shape=shape,
                        e_0_1=e_0_1,
                    )
                    z_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    z_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, x, sc: (x) * (sc),
                        z_0,
                        ...,
                        shape=shape,
                        x=x,
                        sc=sc,
                    )
                    impure_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    l_tl_0_1_2_3: list[
                        _utils.ShapedArray[Shape, Device, _utils.float64]
                    ]
                    l_tl_0_1_2_3 = [tl]
                    impure_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, z_0, l_tl_0_1_2_3: mulddd(
                            xp,
                            shape,
                            device,
                            xp.full(
                                shape,
                                3.141592653589793,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                shape,
                                1.2246467991473532e-16,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z_0,
                            l_tl_0_1_2_3,
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                        shape=shape,
                        z_0=z_0,
                        l_tl_0_1_2_3=l_tl_0_1_2_3,
                    )
                    tl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, l_tl_0_1_2_3: l_tl_0_1_2_3[0],
                        tl,
                        ...,
                        shape=shape,
                        l_tl_0_1_2_3=l_tl_0_1_2_3,
                    )
                    th = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11: (
                            impure_0_1_2_3_4_5_6_7_8_9_10_11
                        ),
                        th,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
                    )
                    res = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, th, isc: (th) * (isc),
                        res,
                        ...,
                        shape=shape,
                        th=th,
                        isc=isc,
                    )
                    cond_0_1_2_3_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, res: _utils._cast_bool(
                            xp,
                            (xp.abs(res))
                            < (
                                xp.full(
                                    shape,
                                    2.2250738585072014e-308,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_3_0_1_2_3_4_5_6_7,
                        ...,
                        shape=shape,
                        res=res,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5_6_7):
                        o: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        o = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape, x: xp.copysign(
                                xp.full(
                                    shape,
                                    2.2250738585072014e-308,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                            ),
                            o,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        v0b: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        v0b = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape, o, res, sc: ((o) + (res)) * (sc),
                            v0b,
                            ...,
                            shape=shape,
                            o=o,
                            res=res,
                            sc=sc,
                        )
                        v0h: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        v0h = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape, res, sc: (res) * (sc),
                            v0h,
                            ...,
                            shape=shape,
                            res=res,
                            sc=sc,
                        )
                        tl = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape, tl, th, v0h: (tl) + ((th) - (v0h)),
                            tl,
                            ...,
                            shape=shape,
                            tl=tl,
                            th=th,
                            v0h=v0h,
                        )
                        v0b = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape, v0b, tl: (v0b) + (tl),
                            v0b,
                            ...,
                            shape=shape,
                            v0b=v0b,
                            tl=tl,
                        )
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape, v0b, isc, o: ((v0b) * (isc)) - (o),
                            out,
                            ...,
                            shape=shape,
                            v0b=v0b,
                            isc=isc,
                            o=o,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2_3_4_5_6_7,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3_4_5: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5):
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    l_tl_0_1_2_3_4: list[
                        _utils.ShapedArray[Shape, Device, _utils.float64]
                    ]
                    l_tl_0_1_2_3_4 = [tl]
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, x, l_tl_0_1_2_3_4: mulddd(
                            xp,
                            shape,
                            device,
                            xp.full(
                                shape,
                                3.141592653589793,
                                dtype=xp.float64,
                                device=device,
                            ),
                            xp.full(
                                shape,
                                1.2246467991473532e-16,
                                dtype=xp.float64,
                                device=device,
                            ),
                            x,
                            l_tl_0_1_2_3_4,
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        ...,
                        shape=shape,
                        x=x,
                        l_tl_0_1_2_3_4=l_tl_0_1_2_3_4,
                    )
                    tl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, l_tl_0_1_2_3_4: l_tl_0_1_2_3_4[0],
                        tl,
                        ...,
                        shape=shape,
                        l_tl_0_1_2_3_4=l_tl_0_1_2_3_4,
                    )
                    th = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                            impure_0_1_2_3_4_5_6_7_8_9_10_11_12
                        ),
                        th,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12=impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    )
                    res = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, th: th,
                        res,
                        ...,
                        shape=shape,
                        th=th,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0_1: ~(cond_0_0_0_1),
                cond_0_1_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9):
                x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x: (x) * (x),
                    x2,
                    ...,
                    shape=shape,
                    x=x,
                )
                x3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x, x2: (x) * (x2),
                    x3,
                    ...,
                    shape=shape,
                    x=x,
                    x2=x2,
                )
                f_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                f_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x3, x2: (
                        (x3)
                        * (
                            (
                                xp.full(
                                    shape,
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
                                            shape,
                                            40.80262463803622,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (x2)
                                        * (
                                            xp.full(
                                                shape,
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
                    shape=shape,
                    x3=x3,
                    x2=x2,
                )
                px1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                px0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                l_px1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_px1 = [px1]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x, l_px1: mulddd(
                        xp,
                        shape,
                        device,
                        xp.full(
                            shape, 3.141592653589793, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            shape,
                            1.2246467991473532e-16,
                            dtype=xp.float64,
                            device=device,
                        ),
                        x,
                        l_px1,
                    ),
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    ...,
                    shape=shape,
                    x=x,
                    l_px1=l_px1,
                )
                px1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, l_px1: l_px1[0],
                    px1,
                    ...,
                    shape=shape,
                    l_px1=l_px1,
                )
                px0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13
                    ),
                    px0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                )
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                l_tl_0_1_2_3_4_5: list[
                    _utils.ShapedArray[Shape, Device, _utils.float64]
                ]
                l_tl_0_1_2_3_4_5 = [tl]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        lambda shape, px0, px1, f_0, l_tl_0_1_2_3_4_5: fastsumddd(
                            xp, shape, device, px0, px1, f_0, l_tl_0_1_2_3_4_5
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        ...,
                        shape=shape,
                        px0=px0,
                        px1=px1,
                        f_0=f_0,
                        l_tl_0_1_2_3_4_5=l_tl_0_1_2_3_4_5,
                    )
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, l_tl_0_1_2_3_4_5: l_tl_0_1_2_3_4_5[0],
                    tl,
                    ...,
                    shape=shape,
                    l_tl_0_1_2_3_4_5=l_tl_0_1_2_3_4_5,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14
                    ),
                    th,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                )
                eps_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                eps_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x, x2: (
                        (x)
                        * (
                            (
                                (x2)
                                * (
                                    xp.full(
                                        shape,
                                        7.549516567451064e-15,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            + (
                                xp.full(
                                    shape,
                                    3.944304526105059e-31,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    eps_0,
                    ...,
                    shape=shape,
                    x=x,
                    x2=x2,
                )
                lb_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                lb_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, th, tl, eps_0: (th) + ((tl) - (eps_0)),
                    lb_0,
                    ...,
                    shape=shape,
                    th=th,
                    tl=tl,
                    eps_0=eps_0,
                )
                ub_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ub_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, th, tl, eps_0: (th) + ((tl) + (eps_0)),
                    ub_0,
                    ...,
                    shape=shape,
                    th=th,
                    tl=tl,
                    eps_0=eps_0,
                )
                cond_0_1_2_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, lb_0, ub_0: _utils._cast_bool(xp, (lb_0) == (ub_0)),
                    cond_0_1_2_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    lb_0=lb_0,
                    ub_0=ub_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape, lb_0: lb_0,
                        out,
                        ...,
                        shape=shape,
                        lb_0=lb_0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                dx2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dx2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x, x2: _utils.mul_add_float64(xp, x, x, -(x2)),
                    dx2,
                    ...,
                    shape=shape,
                    x=x,
                    x2=x2,
                )
                dx3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dx3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x2, x, x3, dx2: (
                        (_utils.mul_add_float64(xp, x2, x, -(x3))) + ((dx2) * (x))
                    ),
                    dx3,
                    ...,
                    shape=shape,
                    x2=x2,
                    x=x,
                    x3=x3,
                    dx2=dx2,
                )
                dv: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, x2: (
                        (x2)
                        * (
                            (
                                xp.full(
                                    shape,
                                    651.9097561458326,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        shape,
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
                    shape=shape,
                    x2=x2,
                )
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                l_tl_0_1_2_3_4_5_6: list[
                    _utils.ShapedArray[Shape, Device, _utils.float64]
                ]
                l_tl_0_1_2_3_4_5_6 = [tl]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        lambda shape, x2, dx2, l_tl_0_1_2_3_4_5_6: polydd(
                            xp,
                            shape,
                            device,
                            x2,
                            dx2,
                            xp.full(shape, 3, dtype=xp.int32, device=device),
                            xp.full(shape, 223, dtype=xp.uint64, device=device),
                            l_tl_0_1_2_3_4_5_6,
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        ...,
                        shape=shape,
                        x2=x2,
                        dx2=dx2,
                        l_tl_0_1_2_3_4_5_6=l_tl_0_1_2_3_4_5_6,
                    )
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, l_tl_0_1_2_3_4_5_6: l_tl_0_1_2_3_4_5_6[0],
                    tl,
                    ...,
                    shape=shape,
                    l_tl_0_1_2_3_4_5_6=l_tl_0_1_2_3_4_5_6,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15
                    ),
                    th,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                )
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                l_tl_0_1_2_3_4_5_6_7: list[
                    _utils.ShapedArray[Shape, Device, _utils.float64]
                ]
                l_tl_0_1_2_3_4_5_6_7 = [tl]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        lambda shape, x3, dx3, th, tl, l_tl_0_1_2_3_4_5_6_7: muldd_acc(
                            xp, shape, device, x3, dx3, th, tl, l_tl_0_1_2_3_4_5_6_7
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                        ...,
                        shape=shape,
                        x3=x3,
                        dx3=dx3,
                        th=th,
                        tl=tl,
                        l_tl_0_1_2_3_4_5_6_7=l_tl_0_1_2_3_4_5_6_7,
                    )
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, l_tl_0_1_2_3_4_5_6_7: l_tl_0_1_2_3_4_5_6_7[0],
                    tl,
                    ...,
                    shape=shape,
                    l_tl_0_1_2_3_4_5_6_7=l_tl_0_1_2_3_4_5_6_7,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16
                    ),
                    th,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                )
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_dv: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_dv = [dv]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        lambda shape, px0, th, e_dv: fasttwosum(
                            xp, shape, device, px0, th, e_dv
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                        ...,
                        shape=shape,
                        px0=px0,
                        th=th,
                        e_dv=e_dv,
                    )
                )
                dv = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, e_dv: e_dv[0],
                    dv,
                    ...,
                    shape=shape,
                    e_dv=e_dv,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17
                    ),
                    th,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, tl, px1, dv: ((tl) + (px1)) + (dv),
                    tl,
                    ...,
                    shape=shape,
                    tl=tl,
                    px1=px1,
                    dv=dv,
                )
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_tl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_tl_0 = [tl]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9,
                        lambda shape, th, tl, e_tl_0: fasttwosum(
                            xp, shape, device, th, tl, e_tl_0
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                        ...,
                        shape=shape,
                        th=th,
                        tl=tl,
                        e_tl_0=e_tl_0,
                    )
                )
                tl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, e_tl_0: e_tl_0[0],
                    tl,
                    ...,
                    shape=shape,
                    e_tl_0=e_tl_0,
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18
                    ),
                    th,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                )
                res = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    lambda shape, th: th,
                    res,
                    ...,
                    shape=shape,
                    th=th,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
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
        ul: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ul = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, tl: tl, ul, ..., shape=shape, tl=tl
        )
        uh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        uh = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, th: th, uh, ..., shape=shape, th=th
        )
        er: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        er = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ul: (
                (
                    (_utils._view_float64_as_uint64(xp, ul))
                    + (xp.full(shape, 6, dtype=xp.uint64, device=device))
                )
                & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
            ),
            er,
            ...,
            shape=shape,
            ul=ul,
        )
        de: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        de = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, uh, ul: (
                (
                    (
                        (_utils._view_float64_as_uint64(xp, uh))
                        - (_utils._view_float64_as_uint64(xp, ul))
                    )
                    >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
                )
                & (xp.full(shape, 2047, dtype=xp.uint64, device=device))
            ),
            de,
            ...,
            shape=shape,
            uh=uh,
            ul=ul,
        )
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, er, de: (
                (
                    _utils._cast_bool(
                        xp, (er) <= (xp.full(shape, 12, dtype=xp.uint64, device=device))
                    )
                )
                | (
                    _utils._cast_bool(
                        xp, (de) > (xp.full(shape, 102, dtype=xp.uint64, device=device))
                    )
                )
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            er=er,
            de=de,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda shape, x, res: as_tanpi_database(xp, shape, device, x, res),
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                    ...,
                    shape=shape,
                    x=x,
                    res=res,
                )
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19
                ),
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6,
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
            xp, cond_noreturn, lambda shape, res: res, out, ..., shape=shape, res=res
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
