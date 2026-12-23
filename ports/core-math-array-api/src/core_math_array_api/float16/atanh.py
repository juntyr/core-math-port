# Correctly-rounded hyperbolic arc-tangent for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atanh/atanhf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[2]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float32, device=device),
            xp.full((), -1, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
T1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[1024]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.54930615, dtype=xp.float32, device=device),
            xp.full((), 0.5499574, dtype=xp.float32, device=device),
            xp.full((), 0.55060905, dtype=xp.float32, device=device),
            xp.full((), 0.5512612, dtype=xp.float32, device=device),
            xp.full((), 0.55191374, dtype=xp.float32, device=device),
            xp.full((), 0.55256665, dtype=xp.float32, device=device),
            xp.full((), 0.55322003, dtype=xp.float32, device=device),
            xp.full((), 0.5538739, dtype=xp.float32, device=device),
            xp.full((), 0.5545281, dtype=xp.float32, device=device),
            xp.full((), 0.5551828, dtype=xp.float32, device=device),
            xp.full((), 0.5558379, dtype=xp.float32, device=device),
            xp.full((), 0.55649346, dtype=xp.float32, device=device),
            xp.full((), 0.55714947, dtype=xp.float32, device=device),
            xp.full((), 0.55780584, dtype=xp.float32, device=device),
            xp.full((), 0.55846274, dtype=xp.float32, device=device),
            xp.full((), 0.55912, dtype=xp.float32, device=device),
            xp.full((), 0.55977774, dtype=xp.float32, device=device),
            xp.full((), 0.5604359, dtype=xp.float32, device=device),
            xp.full((), 0.5610945, dtype=xp.float32, device=device),
            xp.full((), 0.5617536, dtype=xp.float32, device=device),
            xp.full((), 0.56241304, dtype=xp.float32, device=device),
            xp.full((), 0.563073, dtype=xp.float32, device=device),
            xp.full((), 0.5637334, dtype=xp.float32, device=device),
            xp.full((), 0.5643942, dtype=xp.float32, device=device),
            xp.full((), 0.5650555, dtype=xp.float32, device=device),
            xp.full((), 0.5657172, dtype=xp.float32, device=device),
            xp.full((), 0.56637937, dtype=xp.float32, device=device),
            xp.full((), 0.567042, dtype=xp.float32, device=device),
            xp.full((), 0.5677051, dtype=xp.float32, device=device),
            xp.full((), 0.5683686, dtype=xp.float32, device=device),
            xp.full((), 0.56903255, dtype=xp.float32, device=device),
            xp.full((), 0.569697, dtype=xp.float32, device=device),
            xp.full((), 0.5703619, dtype=xp.float32, device=device),
            xp.full((), 0.5710272, dtype=xp.float32, device=device),
            xp.full((), 0.571693, dtype=xp.float32, device=device),
            xp.full((), 0.57235926, dtype=xp.float32, device=device),
            xp.full((), 0.573026, dtype=xp.float32, device=device),
            xp.full((), 0.57369316, dtype=xp.float32, device=device),
            xp.full((), 0.57436085, dtype=xp.float32, device=device),
            xp.full((), 0.57502896, dtype=xp.float32, device=device),
            xp.full((), 0.5756975, dtype=xp.float32, device=device),
            xp.full((), 0.57636654, dtype=xp.float32, device=device),
            xp.full((), 0.577036, dtype=xp.float32, device=device),
            xp.full((), 0.577706, dtype=xp.float32, device=device),
            xp.full((), 0.5783764, dtype=xp.float32, device=device),
            xp.full((), 0.5790473, dtype=xp.float32, device=device),
            xp.full((), 0.5797187, dtype=xp.float32, device=device),
            xp.full((), 0.5803905, dtype=xp.float32, device=device),
            xp.full((), 0.58106285, dtype=xp.float32, device=device),
            xp.full((), 0.5817356, dtype=xp.float32, device=device),
            xp.full((), 0.5824089, dtype=xp.float32, device=device),
            xp.full((), 0.5830826, dtype=xp.float32, device=device),
            xp.full((), 0.58375686, dtype=xp.float32, device=device),
            xp.full((), 0.5844315, dtype=xp.float32, device=device),
            xp.full((), 0.58510673, dtype=xp.float32, device=device),
            xp.full((), 0.58578235, dtype=xp.float32, device=device),
            xp.full((), 0.5864585, dtype=xp.float32, device=device),
            xp.full((), 0.58713514, dtype=xp.float32, device=device),
            xp.full((), 0.58781224, dtype=xp.float32, device=device),
            xp.full((), 0.58848983, dtype=xp.float32, device=device),
            xp.full((), 0.5891679, dtype=xp.float32, device=device),
            xp.full((), 0.58984643, dtype=xp.float32, device=device),
            xp.full((), 0.5905255, dtype=xp.float32, device=device),
            xp.full((), 0.591205, dtype=xp.float32, device=device),
            xp.full((), 0.59188503, dtype=xp.float32, device=device),
            xp.full((), 0.5925656, dtype=xp.float32, device=device),
            xp.full((), 0.5932466, dtype=xp.float32, device=device),
            xp.full((), 0.5939281, dtype=xp.float32, device=device),
            xp.full((), 0.5946101, dtype=xp.float32, device=device),
            xp.full((), 0.59529257, dtype=xp.float32, device=device),
            xp.full((), 0.5959756, dtype=xp.float32, device=device),
            xp.full((), 0.59665906, dtype=xp.float32, device=device),
            xp.full((), 0.5973431, dtype=xp.float32, device=device),
            xp.full((), 0.5980275, dtype=xp.float32, device=device),
            xp.full((), 0.59871256, dtype=xp.float32, device=device),
            xp.full((), 0.5993981, dtype=xp.float32, device=device),
            xp.full((), 0.60008407, dtype=xp.float32, device=device),
            xp.full((), 0.6007706, dtype=xp.float32, device=device),
            xp.full((), 0.6014576, dtype=xp.float32, device=device),
            xp.full((), 0.60214514, dtype=xp.float32, device=device),
            xp.full((), 0.60283315, dtype=xp.float32, device=device),
            xp.full((), 0.6035217, dtype=xp.float32, device=device),
            xp.full((), 0.60421073, dtype=xp.float32, device=device),
            xp.full((), 0.6049003, dtype=xp.float32, device=device),
            xp.full((), 0.6055904, dtype=xp.float32, device=device),
            xp.full((), 0.606281, dtype=xp.float32, device=device),
            xp.full((), 0.6069721, dtype=xp.float32, device=device),
            xp.full((), 0.60766375, dtype=xp.float32, device=device),
            xp.full((), 0.60835594, dtype=xp.float32, device=device),
            xp.full((), 0.6090486, dtype=xp.float32, device=device),
            xp.full((), 0.6097418, dtype=xp.float32, device=device),
            xp.full((), 0.6104355, dtype=xp.float32, device=device),
            xp.full((), 0.61112976, dtype=xp.float32, device=device),
            xp.full((), 0.6118245, dtype=xp.float32, device=device),
            xp.full((), 0.6125198, dtype=xp.float32, device=device),
            xp.full((), 0.6132156, dtype=xp.float32, device=device),
            xp.full((), 0.613912, dtype=xp.float32, device=device),
            xp.full((), 0.6146089, dtype=xp.float32, device=device),
            xp.full((), 0.6153063, dtype=xp.float32, device=device),
            xp.full((), 0.6160043, dtype=xp.float32, device=device),
            xp.full((), 0.61670274, dtype=xp.float32, device=device),
            xp.full((), 0.6174018, dtype=xp.float32, device=device),
            xp.full((), 0.61810136, dtype=xp.float32, device=device),
            xp.full((), 0.6188014, dtype=xp.float32, device=device),
            xp.full((), 0.61950207, dtype=xp.float32, device=device),
            xp.full((), 0.62020326, dtype=xp.float32, device=device),
            xp.full((), 0.620905, dtype=xp.float32, device=device),
            xp.full((), 0.62160724, dtype=xp.float32, device=device),
            xp.full((), 0.62231004, dtype=xp.float32, device=device),
            xp.full((), 0.62301344, dtype=xp.float32, device=device),
            xp.full((), 0.6237173, dtype=xp.float32, device=device),
            xp.full((), 0.6244218, dtype=xp.float32, device=device),
            xp.full((), 0.6251268, dtype=xp.float32, device=device),
            xp.full((), 0.6258323, dtype=xp.float32, device=device),
            xp.full((), 0.62653846, dtype=xp.float32, device=device),
            xp.full((), 0.6272451, dtype=xp.float32, device=device),
            xp.full((), 0.62795234, dtype=xp.float32, device=device),
            xp.full((), 0.6286601, dtype=xp.float32, device=device),
            xp.full((), 0.6293684, dtype=xp.float32, device=device),
            xp.full((), 0.63007736, dtype=xp.float32, device=device),
            xp.full((), 0.6307868, dtype=xp.float32, device=device),
            xp.full((), 0.63149685, dtype=xp.float32, device=device),
            xp.full((), 0.6322074, dtype=xp.float32, device=device),
            xp.full((), 0.63291854, dtype=xp.float32, device=device),
            xp.full((), 0.6336303, dtype=xp.float32, device=device),
            xp.full((), 0.63434255, dtype=xp.float32, device=device),
            xp.full((), 0.6350554, dtype=xp.float32, device=device),
            xp.full((), 0.63576883, dtype=xp.float32, device=device),
            xp.full((), 0.63648283, dtype=xp.float32, device=device),
            xp.full((), 0.63719743, dtype=xp.float32, device=device),
            xp.full((), 0.6379126, dtype=xp.float32, device=device),
            xp.full((), 0.6386283, dtype=xp.float32, device=device),
            xp.full((), 0.6393446, dtype=xp.float32, device=device),
            xp.full((), 0.6400615, dtype=xp.float32, device=device),
            xp.full((), 0.64077896, dtype=xp.float32, device=device),
            xp.full((), 0.64149696, dtype=xp.float32, device=device),
            xp.full((), 0.6422156, dtype=xp.float32, device=device),
            xp.full((), 0.64293486, dtype=xp.float32, device=device),
            xp.full((), 0.64365464, dtype=xp.float32, device=device),
            xp.full((), 0.644375, dtype=xp.float32, device=device),
            xp.full((), 0.645096, dtype=xp.float32, device=device),
            xp.full((), 0.6458176, dtype=xp.float32, device=device),
            xp.full((), 0.64653975, dtype=xp.float32, device=device),
            xp.full((), 0.6472625, dtype=xp.float32, device=device),
            xp.full((), 0.6479859, dtype=xp.float32, device=device),
            xp.full((), 0.64870983, dtype=xp.float32, device=device),
            xp.full((), 0.6494344, dtype=xp.float32, device=device),
            xp.full((), 0.65015954, dtype=xp.float32, device=device),
            xp.full((), 0.6508853, dtype=xp.float32, device=device),
            xp.full((), 0.6516116, dtype=xp.float32, device=device),
            xp.full((), 0.65233856, dtype=xp.float32, device=device),
            xp.full((), 0.65306616, dtype=xp.float32, device=device),
            xp.full((), 0.65379435, dtype=xp.float32, device=device),
            xp.full((), 0.65452313, dtype=xp.float32, device=device),
            xp.full((), 0.6552525, dtype=xp.float32, device=device),
            xp.full((), 0.65598255, dtype=xp.float32, device=device),
            xp.full((), 0.6567131, dtype=xp.float32, device=device),
            xp.full((), 0.6574444, dtype=xp.float32, device=device),
            xp.full((), 0.65817624, dtype=xp.float32, device=device),
            xp.full((), 0.6589087, dtype=xp.float32, device=device),
            xp.full((), 0.6596418, dtype=xp.float32, device=device),
            xp.full((), 0.66037554, dtype=xp.float32, device=device),
            xp.full((), 0.66110986, dtype=xp.float32, device=device),
            xp.full((), 0.66184485, dtype=xp.float32, device=device),
            xp.full((), 0.66258043, dtype=xp.float32, device=device),
            xp.full((), 0.66331667, dtype=xp.float32, device=device),
            xp.full((), 0.6640535, dtype=xp.float32, device=device),
            xp.full((), 0.664791, dtype=xp.float32, device=device),
            xp.full((), 0.66552913, dtype=xp.float32, device=device),
            xp.full((), 0.6662679, dtype=xp.float32, device=device),
            xp.full((), 0.66700727, dtype=xp.float32, device=device),
            xp.full((), 0.66774726, dtype=xp.float32, device=device),
            xp.full((), 0.66848797, dtype=xp.float32, device=device),
            xp.full((), 0.66922927, dtype=xp.float32, device=device),
            xp.full((), 0.6699712, dtype=xp.float32, device=device),
            xp.full((), 0.6707138, dtype=xp.float32, device=device),
            xp.full((), 0.67145705, dtype=xp.float32, device=device),
            xp.full((), 0.6722009, dtype=xp.float32, device=device),
            xp.full((), 0.67294544, dtype=xp.float32, device=device),
            xp.full((), 0.6736906, dtype=xp.float32, device=device),
            xp.full((), 0.6744365, dtype=xp.float32, device=device),
            xp.full((), 0.675183, dtype=xp.float32, device=device),
            xp.full((), 0.67593014, dtype=xp.float32, device=device),
            xp.full((), 0.67667794, dtype=xp.float32, device=device),
            xp.full((), 0.6774264, dtype=xp.float32, device=device),
            xp.full((), 0.67817557, dtype=xp.float32, device=device),
            xp.full((), 0.67892534, dtype=xp.float32, device=device),
            xp.full((), 0.6796758, dtype=xp.float32, device=device),
            xp.full((), 0.68042696, dtype=xp.float32, device=device),
            xp.full((), 0.68117875, dtype=xp.float32, device=device),
            xp.full((), 0.6819312, dtype=xp.float32, device=device),
            xp.full((), 0.6826843, dtype=xp.float32, device=device),
            xp.full((), 0.6834381, dtype=xp.float32, device=device),
            xp.full((), 0.6841926, dtype=xp.float32, device=device),
            xp.full((), 0.6849478, dtype=xp.float32, device=device),
            xp.full((), 0.68570364, dtype=xp.float32, device=device),
            xp.full((), 0.68646014, dtype=xp.float32, device=device),
            xp.full((), 0.68721735, dtype=xp.float32, device=device),
            xp.full((), 0.6879752, dtype=xp.float32, device=device),
            xp.full((), 0.6887338, dtype=xp.float32, device=device),
            xp.full((), 0.68949306, dtype=xp.float32, device=device),
            xp.full((), 0.690253, dtype=xp.float32, device=device),
            xp.full((), 0.6910137, dtype=xp.float32, device=device),
            xp.full((), 0.691775, dtype=xp.float32, device=device),
            xp.full((), 0.69253707, dtype=xp.float32, device=device),
            xp.full((), 0.6932998, dtype=xp.float32, device=device),
            xp.full((), 0.6940632, dtype=xp.float32, device=device),
            xp.full((), 0.6948273, dtype=xp.float32, device=device),
            xp.full((), 0.69559216, dtype=xp.float32, device=device),
            xp.full((), 0.6963577, dtype=xp.float32, device=device),
            xp.full((), 0.69712394, dtype=xp.float32, device=device),
            xp.full((), 0.6978909, dtype=xp.float32, device=device),
            xp.full((), 0.6986586, dtype=xp.float32, device=device),
            xp.full((), 0.69942695, dtype=xp.float32, device=device),
            xp.full((), 0.700196, dtype=xp.float32, device=device),
            xp.full((), 0.7009658, dtype=xp.float32, device=device),
            xp.full((), 0.70173633, dtype=xp.float32, device=device),
            xp.full((), 0.7025076, dtype=xp.float32, device=device),
            xp.full((), 0.70327955, dtype=xp.float32, device=device),
            xp.full((), 0.7040522, dtype=xp.float32, device=device),
            xp.full((), 0.70482564, dtype=xp.float32, device=device),
            xp.full((), 0.7055998, dtype=xp.float32, device=device),
            xp.full((), 0.70637465, dtype=xp.float32, device=device),
            xp.full((), 0.7071502, dtype=xp.float32, device=device),
            xp.full((), 0.7079266, dtype=xp.float32, device=device),
            xp.full((), 0.70870364, dtype=xp.float32, device=device),
            xp.full((), 0.7094815, dtype=xp.float32, device=device),
            xp.full((), 0.71026, dtype=xp.float32, device=device),
            xp.full((), 0.7110393, dtype=xp.float32, device=device),
            xp.full((), 0.7118193, dtype=xp.float32, device=device),
            xp.full((), 0.71260005, dtype=xp.float32, device=device),
            xp.full((), 0.7133816, dtype=xp.float32, device=device),
            xp.full((), 0.7141639, dtype=xp.float32, device=device),
            xp.full((), 0.71494687, dtype=xp.float32, device=device),
            xp.full((), 0.71573067, dtype=xp.float32, device=device),
            xp.full((), 0.7165152, dtype=xp.float32, device=device),
            xp.full((), 0.7173005, dtype=xp.float32, device=device),
            xp.full((), 0.71808654, dtype=xp.float32, device=device),
            xp.full((), 0.7188733, dtype=xp.float32, device=device),
            xp.full((), 0.71966094, dtype=xp.float32, device=device),
            xp.full((), 0.72044927, dtype=xp.float32, device=device),
            xp.full((), 0.7212384, dtype=xp.float32, device=device),
            xp.full((), 0.72202826, dtype=xp.float32, device=device),
            xp.full((), 0.72281885, dtype=xp.float32, device=device),
            xp.full((), 0.7236103, dtype=xp.float32, device=device),
            xp.full((), 0.7244025, dtype=xp.float32, device=device),
            xp.full((), 0.72519547, dtype=xp.float32, device=device),
            xp.full((), 0.7259892, dtype=xp.float32, device=device),
            xp.full((), 0.72678375, dtype=xp.float32, device=device),
            xp.full((), 0.7275791, dtype=xp.float32, device=device),
            xp.full((), 0.7283752, dtype=xp.float32, device=device),
            xp.full((), 0.7291721, dtype=xp.float32, device=device),
            xp.full((), 0.7299698, dtype=xp.float32, device=device),
            xp.full((), 0.73076826, dtype=xp.float32, device=device),
            xp.full((), 0.73156756, dtype=xp.float32, device=device),
            xp.full((), 0.73236763, dtype=xp.float32, device=device),
            xp.full((), 0.73316854, dtype=xp.float32, device=device),
            xp.full((), 0.7339702, dtype=xp.float32, device=device),
            xp.full((), 0.7347727, dtype=xp.float32, device=device),
            xp.full((), 0.735576, dtype=xp.float32, device=device),
            xp.full((), 0.7363801, dtype=xp.float32, device=device),
            xp.full((), 0.737185, dtype=xp.float32, device=device),
            xp.full((), 0.73799074, dtype=xp.float32, device=device),
            xp.full((), 0.7387973, dtype=xp.float32, device=device),
            xp.full((), 0.73960465, dtype=xp.float32, device=device),
            xp.full((), 0.74041283, dtype=xp.float32, device=device),
            xp.full((), 0.74122185, dtype=xp.float32, device=device),
            xp.full((), 0.7420317, dtype=xp.float32, device=device),
            xp.full((), 0.7428424, dtype=xp.float32, device=device),
            xp.full((), 0.74365383, dtype=xp.float32, device=device),
            xp.full((), 0.7444662, dtype=xp.float32, device=device),
            xp.full((), 0.7452793, dtype=xp.float32, device=device),
            xp.full((), 0.74609333, dtype=xp.float32, device=device),
            xp.full((), 0.7469082, dtype=xp.float32, device=device),
            xp.full((), 0.7477238, dtype=xp.float32, device=device),
            xp.full((), 0.74854034, dtype=xp.float32, device=device),
            xp.full((), 0.7493577, dtype=xp.float32, device=device),
            xp.full((), 0.75017595, dtype=xp.float32, device=device),
            xp.full((), 0.75099504, dtype=xp.float32, device=device),
            xp.full((), 0.75181496, dtype=xp.float32, device=device),
            xp.full((), 0.7526357, dtype=xp.float32, device=device),
            xp.full((), 0.75345737, dtype=xp.float32, device=device),
            xp.full((), 0.75427985, dtype=xp.float32, device=device),
            xp.full((), 0.75510323, dtype=xp.float32, device=device),
            xp.full((), 0.75592744, dtype=xp.float32, device=device),
            xp.full((), 0.75675255, dtype=xp.float32, device=device),
            xp.full((), 0.7575785, dtype=xp.float32, device=device),
            xp.full((), 0.7584053, dtype=xp.float32, device=device),
            xp.full((), 0.75923306, dtype=xp.float32, device=device),
            xp.full((), 0.7600617, dtype=xp.float32, device=device),
            xp.full((), 0.76089114, dtype=xp.float32, device=device),
            xp.full((), 0.7617215, dtype=xp.float32, device=device),
            xp.full((), 0.76255274, dtype=xp.float32, device=device),
            xp.full((), 0.7633849, dtype=xp.float32, device=device),
            xp.full((), 0.7642179, dtype=xp.float32, device=device),
            xp.full((), 0.76505184, dtype=xp.float32, device=device),
            xp.full((), 0.76588666, dtype=xp.float32, device=device),
            xp.full((), 0.7667224, dtype=xp.float32, device=device),
            xp.full((), 0.767559, dtype=xp.float32, device=device),
            xp.full((), 0.76839656, dtype=xp.float32, device=device),
            xp.full((), 0.76923496, dtype=xp.float32, device=device),
            xp.full((), 0.7700743, dtype=xp.float32, device=device),
            xp.full((), 0.77091455, dtype=xp.float32, device=device),
            xp.full((), 0.77175575, dtype=xp.float32, device=device),
            xp.full((), 0.77259785, dtype=xp.float32, device=device),
            xp.full((), 0.77344084, dtype=xp.float32, device=device),
            xp.full((), 0.7742848, dtype=xp.float32, device=device),
            xp.full((), 0.7751296, dtype=xp.float32, device=device),
            xp.full((), 0.7759754, dtype=xp.float32, device=device),
            xp.full((), 0.77682215, dtype=xp.float32, device=device),
            xp.full((), 0.7776698, dtype=xp.float32, device=device),
            xp.full((), 0.7785184, dtype=xp.float32, device=device),
            xp.full((), 0.7793679, dtype=xp.float32, device=device),
            xp.full((), 0.78021836, dtype=xp.float32, device=device),
            xp.full((), 0.7810698, dtype=xp.float32, device=device),
            xp.full((), 0.78192216, dtype=xp.float32, device=device),
            xp.full((), 0.78277546, dtype=xp.float32, device=device),
            xp.full((), 0.7836298, dtype=xp.float32, device=device),
            xp.full((), 0.784485, dtype=xp.float32, device=device),
            xp.full((), 0.78534114, dtype=xp.float32, device=device),
            xp.full((), 0.7861983, dtype=xp.float32, device=device),
            xp.full((), 0.78705645, dtype=xp.float32, device=device),
            xp.full((), 0.7879155, dtype=xp.float32, device=device),
            xp.full((), 0.78877556, dtype=xp.float32, device=device),
            xp.full((), 0.7896366, dtype=xp.float32, device=device),
            xp.full((), 0.7904986, dtype=xp.float32, device=device),
            xp.full((), 0.7913616, dtype=xp.float32, device=device),
            xp.full((), 0.79222554, dtype=xp.float32, device=device),
            xp.full((), 0.7930905, dtype=xp.float32, device=device),
            xp.full((), 0.79395646, dtype=xp.float32, device=device),
            xp.full((), 0.7948234, dtype=xp.float32, device=device),
            xp.full((), 0.7956913, dtype=xp.float32, device=device),
            xp.full((), 0.7965603, dtype=xp.float32, device=device),
            xp.full((), 0.7974302, dtype=xp.float32, device=device),
            xp.full((), 0.79830116, dtype=xp.float32, device=device),
            xp.full((), 0.79917306, dtype=xp.float32, device=device),
            xp.full((), 0.800046, dtype=xp.float32, device=device),
            xp.full((), 0.80092, dtype=xp.float32, device=device),
            xp.full((), 0.80179495, dtype=xp.float32, device=device),
            xp.full((), 0.80267096, dtype=xp.float32, device=device),
            xp.full((), 0.803548, dtype=xp.float32, device=device),
            xp.full((), 0.8044261, dtype=xp.float32, device=device),
            xp.full((), 0.8053051, dtype=xp.float32, device=device),
            xp.full((), 0.80618525, dtype=xp.float32, device=device),
            xp.full((), 0.8070664, dtype=xp.float32, device=device),
            xp.full((), 0.8079486, dtype=xp.float32, device=device),
            xp.full((), 0.8088318, dtype=xp.float32, device=device),
            xp.full((), 0.80971605, dtype=xp.float32, device=device),
            xp.full((), 0.81060135, dtype=xp.float32, device=device),
            xp.full((), 0.81148773, dtype=xp.float32, device=device),
            xp.full((), 0.8123752, dtype=xp.float32, device=device),
            xp.full((), 0.81326365, dtype=xp.float32, device=device),
            xp.full((), 0.8141532, dtype=xp.float32, device=device),
            xp.full((), 0.8150438, dtype=xp.float32, device=device),
            xp.full((), 0.8159355, dtype=xp.float32, device=device),
            xp.full((), 0.81682825, dtype=xp.float32, device=device),
            xp.full((), 0.8177221, dtype=xp.float32, device=device),
            xp.full((), 0.8186169, dtype=xp.float32, device=device),
            xp.full((), 0.81951296, dtype=xp.float32, device=device),
            xp.full((), 0.82041, dtype=xp.float32, device=device),
            xp.full((), 0.82130814, dtype=xp.float32, device=device),
            xp.full((), 0.8222074, dtype=xp.float32, device=device),
            xp.full((), 0.8231077, dtype=xp.float32, device=device),
            xp.full((), 0.8240092, dtype=xp.float32, device=device),
            xp.full((), 0.8249117, dtype=xp.float32, device=device),
            xp.full((), 0.8258154, dtype=xp.float32, device=device),
            xp.full((), 0.8267201, dtype=xp.float32, device=device),
            xp.full((), 0.827626, dtype=xp.float32, device=device),
            xp.full((), 0.828533, dtype=xp.float32, device=device),
            xp.full((), 0.8294411, dtype=xp.float32, device=device),
            xp.full((), 0.83035034, dtype=xp.float32, device=device),
            xp.full((), 0.8312607, dtype=xp.float32, device=device),
            xp.full((), 0.83217216, dtype=xp.float32, device=device),
            xp.full((), 0.83308476, dtype=xp.float32, device=device),
            xp.full((), 0.8339985, dtype=xp.float32, device=device),
            xp.full((), 0.83491343, dtype=xp.float32, device=device),
            xp.full((), 0.8358295, dtype=xp.float32, device=device),
            xp.full((), 0.83674663, dtype=xp.float32, device=device),
            xp.full((), 0.837665, dtype=xp.float32, device=device),
            xp.full((), 0.8385845, dtype=xp.float32, device=device),
            xp.full((), 0.83950514, dtype=xp.float32, device=device),
            xp.full((), 0.840427, dtype=xp.float32, device=device),
            xp.full((), 0.84134996, dtype=xp.float32, device=device),
            xp.full((), 0.8422741, dtype=xp.float32, device=device),
            xp.full((), 0.8431995, dtype=xp.float32, device=device),
            xp.full((), 0.844126, dtype=xp.float32, device=device),
            xp.full((), 0.8450537, dtype=xp.float32, device=device),
            xp.full((), 0.84598255, dtype=xp.float32, device=device),
            xp.full((), 0.8469127, dtype=xp.float32, device=device),
            xp.full((), 0.84784395, dtype=xp.float32, device=device),
            xp.full((), 0.8487764, dtype=xp.float32, device=device),
            xp.full((), 0.84971005, dtype=xp.float32, device=device),
            xp.full((), 0.85064495, dtype=xp.float32, device=device),
            xp.full((), 0.85158104, dtype=xp.float32, device=device),
            xp.full((), 0.8525183, dtype=xp.float32, device=device),
            xp.full((), 0.85345685, dtype=xp.float32, device=device),
            xp.full((), 0.8543966, dtype=xp.float32, device=device),
            xp.full((), 0.85533756, dtype=xp.float32, device=device),
            xp.full((), 0.85627973, dtype=xp.float32, device=device),
            xp.full((), 0.8572232, dtype=xp.float32, device=device),
            xp.full((), 0.8581678, dtype=xp.float32, device=device),
            xp.full((), 0.85911375, dtype=xp.float32, device=device),
            xp.full((), 0.86006093, dtype=xp.float32, device=device),
            xp.full((), 0.86100936, dtype=xp.float32, device=device),
            xp.full((), 0.861959, dtype=xp.float32, device=device),
            xp.full((), 0.8629099, dtype=xp.float32, device=device),
            xp.full((), 0.8638621, dtype=xp.float32, device=device),
            xp.full((), 0.8648156, dtype=xp.float32, device=device),
            xp.full((), 0.8657703, dtype=xp.float32, device=device),
            xp.full((), 0.86672634, dtype=xp.float32, device=device),
            xp.full((), 0.8676836, dtype=xp.float32, device=device),
            xp.full((), 0.86864215, dtype=xp.float32, device=device),
            xp.full((), 0.869602, dtype=xp.float32, device=device),
            xp.full((), 0.8705632, dtype=xp.float32, device=device),
            xp.full((), 0.87152565, dtype=xp.float32, device=device),
            xp.full((), 0.8724894, dtype=xp.float32, device=device),
            xp.full((), 0.87345445, dtype=xp.float32, device=device),
            xp.full((), 0.8744208, dtype=xp.float32, device=device),
            xp.full((), 0.8753885, dtype=xp.float32, device=device),
            xp.full((), 0.8763575, dtype=xp.float32, device=device),
            xp.full((), 0.87732786, dtype=xp.float32, device=device),
            xp.full((), 0.87829953, dtype=xp.float32, device=device),
            xp.full((), 0.8792725, dtype=xp.float32, device=device),
            xp.full((), 0.8802469, dtype=xp.float32, device=device),
            xp.full((), 0.88122255, dtype=xp.float32, device=device),
            xp.full((), 0.8821996, dtype=xp.float32, device=device),
            xp.full((), 0.88317794, dtype=xp.float32, device=device),
            xp.full((), 0.8841577, dtype=xp.float32, device=device),
            xp.full((), 0.8851388, dtype=xp.float32, device=device),
            xp.full((), 0.8861213, dtype=xp.float32, device=device),
            xp.full((), 0.8871051, dtype=xp.float32, device=device),
            xp.full((), 0.8880903, dtype=xp.float32, device=device),
            xp.full((), 0.8890769, dtype=xp.float32, device=device),
            xp.full((), 0.8900649, dtype=xp.float32, device=device),
            xp.full((), 0.8910543, dtype=xp.float32, device=device),
            xp.full((), 0.892045, dtype=xp.float32, device=device),
            xp.full((), 0.8930372, dtype=xp.float32, device=device),
            xp.full((), 0.89403075, dtype=xp.float32, device=device),
            xp.full((), 0.8950258, dtype=xp.float32, device=device),
            xp.full((), 0.89602214, dtype=xp.float32, device=device),
            xp.full((), 0.89702, dtype=xp.float32, device=device),
            xp.full((), 0.89801925, dtype=xp.float32, device=device),
            xp.full((), 0.8990199, dtype=xp.float32, device=device),
            xp.full((), 0.90002203, dtype=xp.float32, device=device),
            xp.full((), 0.9010256, dtype=xp.float32, device=device),
            xp.full((), 0.9020306, dtype=xp.float32, device=device),
            xp.full((), 0.903037, dtype=xp.float32, device=device),
            xp.full((), 0.9040449, dtype=xp.float32, device=device),
            xp.full((), 0.90505433, dtype=xp.float32, device=device),
            xp.full((), 0.90606517, dtype=xp.float32, device=device),
            xp.full((), 0.90707743, dtype=xp.float32, device=device),
            xp.full((), 0.90809125, dtype=xp.float32, device=device),
            xp.full((), 0.9091065, dtype=xp.float32, device=device),
            xp.full((), 0.9101232, dtype=xp.float32, device=device),
            xp.full((), 0.9111415, dtype=xp.float32, device=device),
            xp.full((), 0.91216123, dtype=xp.float32, device=device),
            xp.full((), 0.9131825, dtype=xp.float32, device=device),
            xp.full((), 0.91420525, dtype=xp.float32, device=device),
            xp.full((), 0.91522956, dtype=xp.float32, device=device),
            xp.full((), 0.91625535, dtype=xp.float32, device=device),
            xp.full((), 0.91728264, dtype=xp.float32, device=device),
            xp.full((), 0.91831154, dtype=xp.float32, device=device),
            xp.full((), 0.9193419, dtype=xp.float32, device=device),
            xp.full((), 0.92037386, dtype=xp.float32, device=device),
            xp.full((), 0.92140734, dtype=xp.float32, device=device),
            xp.full((), 0.9224424, dtype=xp.float32, device=device),
            xp.full((), 0.92347896, dtype=xp.float32, device=device),
            xp.full((), 0.9245171, dtype=xp.float32, device=device),
            xp.full((), 0.92555684, dtype=xp.float32, device=device),
            xp.full((), 0.9265982, dtype=xp.float32, device=device),
            xp.full((), 0.9276411, dtype=xp.float32, device=device),
            xp.full((), 0.92868555, dtype=xp.float32, device=device),
            xp.full((), 0.9297316, dtype=xp.float32, device=device),
            xp.full((), 0.93077934, dtype=xp.float32, device=device),
            xp.full((), 0.9318286, dtype=xp.float32, device=device),
            xp.full((), 0.9328795, dtype=xp.float32, device=device),
            xp.full((), 0.933932, dtype=xp.float32, device=device),
            xp.full((), 0.9349862, dtype=xp.float32, device=device),
            xp.full((), 0.93604195, dtype=xp.float32, device=device),
            xp.full((), 0.9370994, dtype=xp.float32, device=device),
            xp.full((), 0.93815845, dtype=xp.float32, device=device),
            xp.full((), 0.9392191, dtype=xp.float32, device=device),
            xp.full((), 0.9402815, dtype=xp.float32, device=device),
            xp.full((), 0.9413455, dtype=xp.float32, device=device),
            xp.full((), 0.94241124, dtype=xp.float32, device=device),
            xp.full((), 0.9434786, dtype=xp.float32, device=device),
            xp.full((), 0.94454765, dtype=xp.float32, device=device),
            xp.full((), 0.9456184, dtype=xp.float32, device=device),
            xp.full((), 0.94669086, dtype=xp.float32, device=device),
            xp.full((), 0.947765, dtype=xp.float32, device=device),
            xp.full((), 0.9488408, dtype=xp.float32, device=device),
            xp.full((), 0.9499184, dtype=xp.float32, device=device),
            xp.full((), 0.95099765, dtype=xp.float32, device=device),
            xp.full((), 0.95207864, dtype=xp.float32, device=device),
            xp.full((), 0.9531614, dtype=xp.float32, device=device),
            xp.full((), 0.95424587, dtype=xp.float32, device=device),
            xp.full((), 0.9553321, dtype=xp.float32, device=device),
            xp.full((), 0.95642006, dtype=xp.float32, device=device),
            xp.full((), 0.9575098, dtype=xp.float32, device=device),
            xp.full((), 0.95860136, dtype=xp.float32, device=device),
            xp.full((), 0.9596946, dtype=xp.float32, device=device),
            xp.full((), 0.9607897, dtype=xp.float32, device=device),
            xp.full((), 0.9618865, dtype=xp.float32, device=device),
            xp.full((), 0.9629852, dtype=xp.float32, device=device),
            xp.full((), 0.96408564, dtype=xp.float32, device=device),
            xp.full((), 0.9651879, dtype=xp.float32, device=device),
            xp.full((), 0.966292, dtype=xp.float32, device=device),
            xp.full((), 0.9673979, dtype=xp.float32, device=device),
            xp.full((), 0.9685057, dtype=xp.float32, device=device),
            xp.full((), 0.9696152, dtype=xp.float32, device=device),
            xp.full((), 0.97072667, dtype=xp.float32, device=device),
            xp.full((), 0.97183996, dtype=xp.float32, device=device),
            xp.full((), 0.97295505, dtype=xp.float32, device=device),
            xp.full((), 0.9740721, dtype=xp.float32, device=device),
            xp.full((), 0.97519094, dtype=xp.float32, device=device),
            xp.full((), 0.97631174, dtype=xp.float32, device=device),
            xp.full((), 0.9774344, dtype=xp.float32, device=device),
            xp.full((), 0.97855896, dtype=xp.float32, device=device),
            xp.full((), 0.9796854, dtype=xp.float32, device=device),
            xp.full((), 0.9808138, dtype=xp.float32, device=device),
            xp.full((), 0.9819441, dtype=xp.float32, device=device),
            xp.full((), 0.98307633, dtype=xp.float32, device=device),
            xp.full((), 0.9842105, dtype=xp.float32, device=device),
            xp.full((), 0.98534656, dtype=xp.float32, device=device),
            xp.full((), 0.98648465, dtype=xp.float32, device=device),
            xp.full((), 0.98762465, dtype=xp.float32, device=device),
            xp.full((), 0.9887667, dtype=xp.float32, device=device),
            xp.full((), 0.98991066, dtype=xp.float32, device=device),
            xp.full((), 0.9910566, dtype=xp.float32, device=device),
            xp.full((), 0.99220455, dtype=xp.float32, device=device),
            xp.full((), 0.9933545, dtype=xp.float32, device=device),
            xp.full((), 0.9945065, dtype=xp.float32, device=device),
            xp.full((), 0.9956604, dtype=xp.float32, device=device),
            xp.full((), 0.99681646, dtype=xp.float32, device=device),
            xp.full((), 0.9979745, dtype=xp.float32, device=device),
            xp.full((), 0.9991346, dtype=xp.float32, device=device),
            xp.full((), 1.0002967, dtype=xp.float32, device=device),
            xp.full((), 1.0014609, dtype=xp.float32, device=device),
            xp.full((), 1.0026273, dtype=xp.float32, device=device),
            xp.full((), 1.0037956, dtype=xp.float32, device=device),
            xp.full((), 1.004966, dtype=xp.float32, device=device),
            xp.full((), 1.0061386, dtype=xp.float32, device=device),
            xp.full((), 1.0073131, dtype=xp.float32, device=device),
            xp.full((), 1.00849, dtype=xp.float32, device=device),
            xp.full((), 1.0096688, dtype=xp.float32, device=device),
            xp.full((), 1.0108498, dtype=xp.float32, device=device),
            xp.full((), 1.012033, dtype=xp.float32, device=device),
            xp.full((), 1.0132183, dtype=xp.float32, device=device),
            xp.full((), 1.0144057, dtype=xp.float32, device=device),
            xp.full((), 1.0155953, dtype=xp.float32, device=device),
            xp.full((), 1.0167872, dtype=xp.float32, device=device),
            xp.full((), 1.0179812, dtype=xp.float32, device=device),
            xp.full((), 1.0191773, dtype=xp.float32, device=device),
            xp.full((), 1.0203757, dtype=xp.float32, device=device),
            xp.full((), 1.0215764, dtype=xp.float32, device=device),
            xp.full((), 1.0227792, dtype=xp.float32, device=device),
            xp.full((), 1.0239843, dtype=xp.float32, device=device),
            xp.full((), 1.0251915, dtype=xp.float32, device=device),
            xp.full((), 1.0264012, dtype=xp.float32, device=device),
            xp.full((), 1.0276129, dtype=xp.float32, device=device),
            xp.full((), 1.0288271, dtype=xp.float32, device=device),
            xp.full((), 1.0300435, dtype=xp.float32, device=device),
            xp.full((), 1.0312622, dtype=xp.float32, device=device),
            xp.full((), 1.0324832, dtype=xp.float32, device=device),
            xp.full((), 1.0337064, dtype=xp.float32, device=device),
            xp.full((), 1.0349321, dtype=xp.float32, device=device),
            xp.full((), 1.0361601, dtype=xp.float32, device=device),
            xp.full((), 1.0373904, dtype=xp.float32, device=device),
            xp.full((), 1.0386231, dtype=xp.float32, device=device),
            xp.full((), 1.0398581, dtype=xp.float32, device=device),
            xp.full((), 1.0410955, dtype=xp.float32, device=device),
            xp.full((), 1.0423354, dtype=xp.float32, device=device),
            xp.full((), 1.0435776, dtype=xp.float32, device=device),
            xp.full((), 1.0448221, dtype=xp.float32, device=device),
            xp.full((), 1.0460691, dtype=xp.float32, device=device),
            xp.full((), 1.0473187, dtype=xp.float32, device=device),
            xp.full((), 1.0485705, dtype=xp.float32, device=device),
            xp.full((), 1.049825, dtype=xp.float32, device=device),
            xp.full((), 1.0510818, dtype=xp.float32, device=device),
            xp.full((), 1.0523411, dtype=xp.float32, device=device),
            xp.full((), 1.0536028, dtype=xp.float32, device=device),
            xp.full((), 1.0548671, dtype=xp.float32, device=device),
            xp.full((), 1.056134, dtype=xp.float32, device=device),
            xp.full((), 1.0574032, dtype=xp.float32, device=device),
            xp.full((), 1.058675, dtype=xp.float32, device=device),
            xp.full((), 1.0599495, dtype=xp.float32, device=device),
            xp.full((), 1.0612265, dtype=xp.float32, device=device),
            xp.full((), 1.062506, dtype=xp.float32, device=device),
            xp.full((), 1.063788, dtype=xp.float32, device=device),
            xp.full((), 1.0650728, dtype=xp.float32, device=device),
            xp.full((), 1.0663601, dtype=xp.float32, device=device),
            xp.full((), 1.06765, dtype=xp.float32, device=device),
            xp.full((), 1.0689425, dtype=xp.float32, device=device),
            xp.full((), 1.0702378, dtype=xp.float32, device=device),
            xp.full((), 1.0715356, dtype=xp.float32, device=device),
            xp.full((), 1.0728362, dtype=xp.float32, device=device),
            xp.full((), 1.0741394, dtype=xp.float32, device=device),
            xp.full((), 1.0754452, dtype=xp.float32, device=device),
            xp.full((), 1.0767539, dtype=xp.float32, device=device),
            xp.full((), 1.0780652, dtype=xp.float32, device=device),
            xp.full((), 1.0793792, dtype=xp.float32, device=device),
            xp.full((), 1.080696, dtype=xp.float32, device=device),
            xp.full((), 1.0820155, dtype=xp.float32, device=device),
            xp.full((), 1.0833378, dtype=xp.float32, device=device),
            xp.full((), 1.0846629, dtype=xp.float32, device=device),
            xp.full((), 1.0859908, dtype=xp.float32, device=device),
            xp.full((), 1.0873215, dtype=xp.float32, device=device),
            xp.full((), 1.088655, dtype=xp.float32, device=device),
            xp.full((), 1.0899913, dtype=xp.float32, device=device),
            xp.full((), 1.0913306, dtype=xp.float32, device=device),
            xp.full((), 1.0926727, dtype=xp.float32, device=device),
            xp.full((), 1.0940176, dtype=xp.float32, device=device),
            xp.full((), 1.0953655, dtype=xp.float32, device=device),
            xp.full((), 1.0967163, dtype=xp.float32, device=device),
            xp.full((), 1.09807, dtype=xp.float32, device=device),
            xp.full((), 1.0994266, dtype=xp.float32, device=device),
            xp.full((), 1.1007862, dtype=xp.float32, device=device),
            xp.full((), 1.1021488, dtype=xp.float32, device=device),
            xp.full((), 1.1035143, dtype=xp.float32, device=device),
            xp.full((), 1.1048828, dtype=xp.float32, device=device),
            xp.full((), 1.1062543, dtype=xp.float32, device=device),
            xp.full((), 1.107629, dtype=xp.float32, device=device),
            xp.full((), 1.1090065, dtype=xp.float32, device=device),
            xp.full((), 1.1103872, dtype=xp.float32, device=device),
            xp.full((), 1.111771, dtype=xp.float32, device=device),
            xp.full((), 1.1131577, dtype=xp.float32, device=device),
            xp.full((), 1.1145477, dtype=xp.float32, device=device),
            xp.full((), 1.1159408, dtype=xp.float32, device=device),
            xp.full((), 1.117337, dtype=xp.float32, device=device),
            xp.full((), 1.1187363, dtype=xp.float32, device=device),
            xp.full((), 1.1201388, dtype=xp.float32, device=device),
            xp.full((), 1.1215445, dtype=xp.float32, device=device),
            xp.full((), 1.1229534, dtype=xp.float32, device=device),
            xp.full((), 1.1243654, dtype=xp.float32, device=device),
            xp.full((), 1.1257808, dtype=xp.float32, device=device),
            xp.full((), 1.1271994, dtype=xp.float32, device=device),
            xp.full((), 1.1286213, dtype=xp.float32, device=device),
            xp.full((), 1.1300465, dtype=xp.float32, device=device),
            xp.full((), 1.1314749, dtype=xp.float32, device=device),
            xp.full((), 1.1329067, dtype=xp.float32, device=device),
            xp.full((), 1.1343417, dtype=xp.float32, device=device),
            xp.full((), 1.1357802, dtype=xp.float32, device=device),
            xp.full((), 1.137222, dtype=xp.float32, device=device),
            xp.full((), 1.1386673, dtype=xp.float32, device=device),
            xp.full((), 1.140116, dtype=xp.float32, device=device),
            xp.full((), 1.141568, dtype=xp.float32, device=device),
            xp.full((), 1.1430235, dtype=xp.float32, device=device),
            xp.full((), 1.1444825, dtype=xp.float32, device=device),
            xp.full((), 1.145945, dtype=xp.float32, device=device),
            xp.full((), 1.1474109, dtype=xp.float32, device=device),
            xp.full((), 1.1488804, dtype=xp.float32, device=device),
            xp.full((), 1.1503533, dtype=xp.float32, device=device),
            xp.full((), 1.1518298, dtype=xp.float32, device=device),
            xp.full((), 1.1533101, dtype=xp.float32, device=device),
            xp.full((), 1.1547937, dtype=xp.float32, device=device),
            xp.full((), 1.1562811, dtype=xp.float32, device=device),
            xp.full((), 1.1577721, dtype=xp.float32, device=device),
            xp.full((), 1.1592667, dtype=xp.float32, device=device),
            xp.full((), 1.160765, dtype=xp.float32, device=device),
            xp.full((), 1.1622671, dtype=xp.float32, device=device),
            xp.full((), 1.1637728, dtype=xp.float32, device=device),
            xp.full((), 1.1652824, dtype=xp.float32, device=device),
            xp.full((), 1.1667956, dtype=xp.float32, device=device),
            xp.full((), 1.1683125, dtype=xp.float32, device=device),
            xp.full((), 1.1698334, dtype=xp.float32, device=device),
            xp.full((), 1.171358, dtype=xp.float32, device=device),
            xp.full((), 1.1728865, dtype=xp.float32, device=device),
            xp.full((), 1.1744188, dtype=xp.float32, device=device),
            xp.full((), 1.175955, dtype=xp.float32, device=device),
            xp.full((), 1.1774952, dtype=xp.float32, device=device),
            xp.full((), 1.1790392, dtype=xp.float32, device=device),
            xp.full((), 1.1805873, dtype=xp.float32, device=device),
            xp.full((), 1.1821393, dtype=xp.float32, device=device),
            xp.full((), 1.1836953, dtype=xp.float32, device=device),
            xp.full((), 1.1852554, dtype=xp.float32, device=device),
            xp.full((), 1.1868194, dtype=xp.float32, device=device),
            xp.full((), 1.1883876, dtype=xp.float32, device=device),
            xp.full((), 1.1899598, dtype=xp.float32, device=device),
            xp.full((), 1.1915362, dtype=xp.float32, device=device),
            xp.full((), 1.1931167, dtype=xp.float32, device=device),
            xp.full((), 1.1947013, dtype=xp.float32, device=device),
            xp.full((), 1.1962901, dtype=xp.float32, device=device),
            xp.full((), 1.1978832, dtype=xp.float32, device=device),
            xp.full((), 1.1994805, dtype=xp.float32, device=device),
            xp.full((), 1.2010821, dtype=xp.float32, device=device),
            xp.full((), 1.202688, dtype=xp.float32, device=device),
            xp.full((), 1.2042981, dtype=xp.float32, device=device),
            xp.full((), 1.2059127, dtype=xp.float32, device=device),
            xp.full((), 1.2075316, dtype=xp.float32, device=device),
            xp.full((), 1.2091548, dtype=xp.float32, device=device),
            xp.full((), 1.2107825, dtype=xp.float32, device=device),
            xp.full((), 1.2124146, dtype=xp.float32, device=device),
            xp.full((), 1.2140512, dtype=xp.float32, device=device),
            xp.full((), 1.2156924, dtype=xp.float32, device=device),
            xp.full((), 1.2173381, dtype=xp.float32, device=device),
            xp.full((), 1.2189882, dtype=xp.float32, device=device),
            xp.full((), 1.220643, dtype=xp.float32, device=device),
            xp.full((), 1.2223024, dtype=xp.float32, device=device),
            xp.full((), 1.2239665, dtype=xp.float32, device=device),
            xp.full((), 1.2256352, dtype=xp.float32, device=device),
            xp.full((), 1.2273085, dtype=xp.float32, device=device),
            xp.full((), 1.2289867, dtype=xp.float32, device=device),
            xp.full((), 1.2306696, dtype=xp.float32, device=device),
            xp.full((), 1.2323573, dtype=xp.float32, device=device),
            xp.full((), 1.2340498, dtype=xp.float32, device=device),
            xp.full((), 1.2357471, dtype=xp.float32, device=device),
            xp.full((), 1.2374493, dtype=xp.float32, device=device),
            xp.full((), 1.2391565, dtype=xp.float32, device=device),
            xp.full((), 1.2408686, dtype=xp.float32, device=device),
            xp.full((), 1.2425855, dtype=xp.float32, device=device),
            xp.full((), 1.2443076, dtype=xp.float32, device=device),
            xp.full((), 1.2460347, dtype=xp.float32, device=device),
            xp.full((), 1.2477669, dtype=xp.float32, device=device),
            xp.full((), 1.2495041, dtype=xp.float32, device=device),
            xp.full((), 1.2512466, dtype=xp.float32, device=device),
            xp.full((), 1.2529941, dtype=xp.float32, device=device),
            xp.full((), 1.2547468, dtype=xp.float32, device=device),
            xp.full((), 1.2565048, dtype=xp.float32, device=device),
            xp.full((), 1.2582681, dtype=xp.float32, device=device),
            xp.full((), 1.2600367, dtype=xp.float32, device=device),
            xp.full((), 1.2618105, dtype=xp.float32, device=device),
            xp.full((), 1.2635899, dtype=xp.float32, device=device),
            xp.full((), 1.2653745, dtype=xp.float32, device=device),
            xp.full((), 1.2671647, dtype=xp.float32, device=device),
            xp.full((), 1.2689604, dtype=xp.float32, device=device),
            xp.full((), 1.2707615, dtype=xp.float32, device=device),
            xp.full((), 1.2725682, dtype=xp.float32, device=device),
            xp.full((), 1.2743806, dtype=xp.float32, device=device),
            xp.full((), 1.2761984, dtype=xp.float32, device=device),
            xp.full((), 1.278022, dtype=xp.float32, device=device),
            xp.full((), 1.2798514, dtype=xp.float32, device=device),
            xp.full((), 1.2816864, dtype=xp.float32, device=device),
            xp.full((), 1.2835273, dtype=xp.float32, device=device),
            xp.full((), 1.285374, dtype=xp.float32, device=device),
            xp.full((), 1.2872266, dtype=xp.float32, device=device),
            xp.full((), 1.289085, dtype=xp.float32, device=device),
            xp.full((), 1.2909495, dtype=xp.float32, device=device),
            xp.full((), 1.2928199, dtype=xp.float32, device=device),
            xp.full((), 1.2946963, dtype=xp.float32, device=device),
            xp.full((), 1.2965789, dtype=xp.float32, device=device),
            xp.full((), 1.2984675, dtype=xp.float32, device=device),
            xp.full((), 1.3003623, dtype=xp.float32, device=device),
            xp.full((), 1.3022634, dtype=xp.float32, device=device),
            xp.full((), 1.3041706, dtype=xp.float32, device=device),
            xp.full((), 1.3060842, dtype=xp.float32, device=device),
            xp.full((), 1.3080041, dtype=xp.float32, device=device),
            xp.full((), 1.3099304, dtype=xp.float32, device=device),
            xp.full((), 1.3118632, dtype=xp.float32, device=device),
            xp.full((), 1.3138024, dtype=xp.float32, device=device),
            xp.full((), 1.3157482, dtype=xp.float32, device=device),
            xp.full((), 1.3177005, dtype=xp.float32, device=device),
            xp.full((), 1.3196595, dtype=xp.float32, device=device),
            xp.full((), 1.3216251, dtype=xp.float32, device=device),
            xp.full((), 1.3235974, dtype=xp.float32, device=device),
            xp.full((), 1.3255765, dtype=xp.float32, device=device),
            xp.full((), 1.3275626, dtype=xp.float32, device=device),
            xp.full((), 1.3295554, dtype=xp.float32, device=device),
            xp.full((), 1.3315551, dtype=xp.float32, device=device),
            xp.full((), 1.3335619, dtype=xp.float32, device=device),
            xp.full((), 1.3355757, dtype=xp.float32, device=device),
            xp.full((), 1.3375965, dtype=xp.float32, device=device),
            xp.full((), 1.3396245, dtype=xp.float32, device=device),
            xp.full((), 1.3416597, dtype=xp.float32, device=device),
            xp.full((), 1.3437022, dtype=xp.float32, device=device),
            xp.full((), 1.3457519, dtype=xp.float32, device=device),
            xp.full((), 1.347809, dtype=xp.float32, device=device),
            xp.full((), 1.3498735, dtype=xp.float32, device=device),
            xp.full((), 1.3519455, dtype=xp.float32, device=device),
            xp.full((), 1.3540251, dtype=xp.float32, device=device),
            xp.full((), 1.3561122, dtype=xp.float32, device=device),
            xp.full((), 1.358207, dtype=xp.float32, device=device),
            xp.full((), 1.3603096, dtype=xp.float32, device=device),
            xp.full((), 1.3624198, dtype=xp.float32, device=device),
            xp.full((), 1.364538, dtype=xp.float32, device=device),
            xp.full((), 1.366664, dtype=xp.float32, device=device),
            xp.full((), 1.368798, dtype=xp.float32, device=device),
            xp.full((), 1.3709401, dtype=xp.float32, device=device),
            xp.full((), 1.3730901, dtype=xp.float32, device=device),
            xp.full((), 1.3752484, dtype=xp.float32, device=device),
            xp.full((), 1.377415, dtype=xp.float32, device=device),
            xp.full((), 1.3795898, dtype=xp.float32, device=device),
            xp.full((), 1.381773, dtype=xp.float32, device=device),
            xp.full((), 1.3839645, dtype=xp.float32, device=device),
            xp.full((), 1.3861647, dtype=xp.float32, device=device),
            xp.full((), 1.3883734, dtype=xp.float32, device=device),
            xp.full((), 1.3905907, dtype=xp.float32, device=device),
            xp.full((), 1.3928168, dtype=xp.float32, device=device),
            xp.full((), 1.3950516, dtype=xp.float32, device=device),
            xp.full((), 1.3972954, dtype=xp.float32, device=device),
            xp.full((), 1.3995479, dtype=xp.float32, device=device),
            xp.full((), 1.4018097, dtype=xp.float32, device=device),
            xp.full((), 1.4040805, dtype=xp.float32, device=device),
            xp.full((), 1.4063604, dtype=xp.float32, device=device),
            xp.full((), 1.4086497, dtype=xp.float32, device=device),
            xp.full((), 1.4109482, dtype=xp.float32, device=device),
            xp.full((), 1.4132562, dtype=xp.float32, device=device),
            xp.full((), 1.4155736, dtype=xp.float32, device=device),
            xp.full((), 1.4179007, dtype=xp.float32, device=device),
            xp.full((), 1.4202374, dtype=xp.float32, device=device),
            xp.full((), 1.4225838, dtype=xp.float32, device=device),
            xp.full((), 1.4249402, dtype=xp.float32, device=device),
            xp.full((), 1.4273064, dtype=xp.float32, device=device),
            xp.full((), 1.4296827, dtype=xp.float32, device=device),
            xp.full((), 1.4320691, dtype=xp.float32, device=device),
            xp.full((), 1.4344658, dtype=xp.float32, device=device),
            xp.full((), 1.4368726, dtype=xp.float32, device=device),
            xp.full((), 1.4392899, dtype=xp.float32, device=device),
            xp.full((), 1.4417176, dtype=xp.float32, device=device),
            xp.full((), 1.444156, dtype=xp.float32, device=device),
            xp.full((), 1.4466051, dtype=xp.float32, device=device),
            xp.full((), 1.4490649, dtype=xp.float32, device=device),
            xp.full((), 1.4515356, dtype=xp.float32, device=device),
            xp.full((), 1.4540173, dtype=xp.float32, device=device),
            xp.full((), 1.4565101, dtype=xp.float32, device=device),
            xp.full((), 1.459014, dtype=xp.float32, device=device),
            xp.full((), 1.4615294, dtype=xp.float32, device=device),
            xp.full((), 1.464056, dtype=xp.float32, device=device),
            xp.full((), 1.4665942, dtype=xp.float32, device=device),
            xp.full((), 1.4691441, dtype=xp.float32, device=device),
            xp.full((), 1.4717058, dtype=xp.float32, device=device),
            xp.full((), 1.4742792, dtype=xp.float32, device=device),
            xp.full((), 1.4768647, dtype=xp.float32, device=device),
            xp.full((), 1.4794623, dtype=xp.float32, device=device),
            xp.full((), 1.482072, dtype=xp.float32, device=device),
            xp.full((), 1.4846941, dtype=xp.float32, device=device),
            xp.full((), 1.4873288, dtype=xp.float32, device=device),
            xp.full((), 1.4899759, dtype=xp.float32, device=device),
            xp.full((), 1.4926358, dtype=xp.float32, device=device),
            xp.full((), 1.4953086, dtype=xp.float32, device=device),
            xp.full((), 1.4979943, dtype=xp.float32, device=device),
            xp.full((), 1.5006932, dtype=xp.float32, device=device),
            xp.full((), 1.5034053, dtype=xp.float32, device=device),
            xp.full((), 1.5061308, dtype=xp.float32, device=device),
            xp.full((), 1.5088698, dtype=xp.float32, device=device),
            xp.full((), 1.5116225, dtype=xp.float32, device=device),
            xp.full((), 1.514389, dtype=xp.float32, device=device),
            xp.full((), 1.5171695, dtype=xp.float32, device=device),
            xp.full((), 1.5199641, dtype=xp.float32, device=device),
            xp.full((), 1.522773, dtype=xp.float32, device=device),
            xp.full((), 1.5255963, dtype=xp.float32, device=device),
            xp.full((), 1.5284342, dtype=xp.float32, device=device),
            xp.full((), 1.5312867, dtype=xp.float32, device=device),
            xp.full((), 1.5341542, dtype=xp.float32, device=device),
            xp.full((), 1.5370368, dtype=xp.float32, device=device),
            xp.full((), 1.5399346, dtype=xp.float32, device=device),
            xp.full((), 1.5428478, dtype=xp.float32, device=device),
            xp.full((), 1.5457765, dtype=xp.float32, device=device),
            xp.full((), 1.5487211, dtype=xp.float32, device=device),
            xp.full((), 1.5516815, dtype=xp.float32, device=device),
            xp.full((), 1.554658, dtype=xp.float32, device=device),
            xp.full((), 1.5576508, dtype=xp.float32, device=device),
            xp.full((), 1.5606601, dtype=xp.float32, device=device),
            xp.full((), 1.5636861, dtype=xp.float32, device=device),
            xp.full((), 1.5667291, dtype=xp.float32, device=device),
            xp.full((), 1.5697889, dtype=xp.float32, device=device),
            xp.full((), 1.5728662, dtype=xp.float32, device=device),
            xp.full((), 1.5759609, dtype=xp.float32, device=device),
            xp.full((), 1.5790732, dtype=xp.float32, device=device),
            xp.full((), 1.5822035, dtype=xp.float32, device=device),
            xp.full((), 1.5853518, dtype=xp.float32, device=device),
            xp.full((), 1.5885185, dtype=xp.float32, device=device),
            xp.full((), 1.5917038, dtype=xp.float32, device=device),
            xp.full((), 1.5949079, dtype=xp.float32, device=device),
            xp.full((), 1.598131, dtype=xp.float32, device=device),
            xp.full((), 1.6013732, dtype=xp.float32, device=device),
            xp.full((), 1.604635, dtype=xp.float32, device=device),
            xp.full((), 1.6079166, dtype=xp.float32, device=device),
            xp.full((), 1.6112182, dtype=xp.float32, device=device),
            xp.full((), 1.61454, dtype=xp.float32, device=device),
            xp.full((), 1.6178824, dtype=xp.float32, device=device),
            xp.full((), 1.6212454, dtype=xp.float32, device=device),
            xp.full((), 1.6246296, dtype=xp.float32, device=device),
            xp.full((), 1.6280351, dtype=xp.float32, device=device),
            xp.full((), 1.6314622, dtype=xp.float32, device=device),
            xp.full((), 1.6349112, dtype=xp.float32, device=device),
            xp.full((), 1.6383824, dtype=xp.float32, device=device),
            xp.full((), 1.6418761, dtype=xp.float32, device=device),
            xp.full((), 1.6453925, dtype=xp.float32, device=device),
            xp.full((), 1.6489321, dtype=xp.float32, device=device),
            xp.full((), 1.6524951, dtype=xp.float32, device=device),
            xp.full((), 1.6560819, dtype=xp.float32, device=device),
            xp.full((), 1.6596928, dtype=xp.float32, device=device),
            xp.full((), 1.6633279, dtype=xp.float32, device=device),
            xp.full((), 1.666988, dtype=xp.float32, device=device),
            xp.full((), 1.6706731, dtype=xp.float32, device=device),
            xp.full((), 1.6743838, dtype=xp.float32, device=device),
            xp.full((), 1.6781203, dtype=xp.float32, device=device),
            xp.full((), 1.6818829, dtype=xp.float32, device=device),
            xp.full((), 1.6856722, dtype=xp.float32, device=device),
            xp.full((), 1.6894885, dtype=xp.float32, device=device),
            xp.full((), 1.6933322, dtype=xp.float32, device=device),
            xp.full((), 1.6972038, dtype=xp.float32, device=device),
            xp.full((), 1.7011034, dtype=xp.float32, device=device),
            xp.full((), 1.7050319, dtype=xp.float32, device=device),
            xp.full((), 1.7089894, dtype=xp.float32, device=device),
            xp.full((), 1.7129765, dtype=xp.float32, device=device),
            xp.full((), 1.7169936, dtype=xp.float32, device=device),
            xp.full((), 1.7210412, dtype=xp.float32, device=device),
            xp.full((), 1.7251197, dtype=xp.float32, device=device),
            xp.full((), 1.7292297, dtype=xp.float32, device=device),
            xp.full((), 1.7333717, dtype=xp.float32, device=device),
            xp.full((), 1.7375462, dtype=xp.float32, device=device),
            xp.full((), 1.7417537, dtype=xp.float32, device=device),
            xp.full((), 1.7459947, dtype=xp.float32, device=device),
            xp.full((), 1.7502699, dtype=xp.float32, device=device),
            xp.full((), 1.7545798, dtype=xp.float32, device=device),
            xp.full((), 1.758925, dtype=xp.float32, device=device),
            xp.full((), 1.7633059, dtype=xp.float32, device=device),
            xp.full((), 1.7677234, dtype=xp.float32, device=device),
            xp.full((), 1.772178, dtype=xp.float32, device=device),
            xp.full((), 1.7766706, dtype=xp.float32, device=device),
            xp.full((), 1.7812014, dtype=xp.float32, device=device),
            xp.full((), 1.7857714, dtype=xp.float32, device=device),
            xp.full((), 1.7903812, dtype=xp.float32, device=device),
            xp.full((), 1.7950315, dtype=xp.float32, device=device),
            xp.full((), 1.7997233, dtype=xp.float32, device=device),
            xp.full((), 1.804457, dtype=xp.float32, device=device),
            xp.full((), 1.8092335, dtype=xp.float32, device=device),
            xp.full((), 1.8140537, dtype=xp.float32, device=device),
            xp.full((), 1.8189183, dtype=xp.float32, device=device),
            xp.full((), 1.8238283, dtype=xp.float32, device=device),
            xp.full((), 1.8287846, dtype=xp.float32, device=device),
            xp.full((), 1.8337878, dtype=xp.float32, device=device),
            xp.full((), 1.8388392, dtype=xp.float32, device=device),
            xp.full((), 1.8439394, dtype=xp.float32, device=device),
            xp.full((), 1.8490897, dtype=xp.float32, device=device),
            xp.full((), 1.854291, dtype=xp.float32, device=device),
            xp.full((), 1.8595443, dtype=xp.float32, device=device),
            xp.full((), 1.8648508, dtype=xp.float32, device=device),
            xp.full((), 1.8702114, dtype=xp.float32, device=device),
            xp.full((), 1.8756274, dtype=xp.float32, device=device),
            xp.full((), 1.8810999, dtype=xp.float32, device=device),
            xp.full((), 1.8866303, dtype=xp.float32, device=device),
            xp.full((), 1.8922197, dtype=xp.float32, device=device),
            xp.full((), 1.8978695, dtype=xp.float32, device=device),
            xp.full((), 1.9035809, dtype=xp.float32, device=device),
            xp.full((), 1.9093554, dtype=xp.float32, device=device),
            xp.full((), 1.9151945, dtype=xp.float32, device=device),
            xp.full((), 1.9210997, dtype=xp.float32, device=device),
            xp.full((), 1.9270723, dtype=xp.float32, device=device),
            xp.full((), 1.9331142, dtype=xp.float32, device=device),
            xp.full((), 1.9392269, dtype=xp.float32, device=device),
            xp.full((), 1.9454122, dtype=xp.float32, device=device),
            xp.full((), 1.9516717, dtype=xp.float32, device=device),
            xp.full((), 1.9580075, dtype=xp.float32, device=device),
            xp.full((), 1.9644214, dtype=xp.float32, device=device),
            xp.full((), 1.9709153, dtype=xp.float32, device=device),
            xp.full((), 1.9774915, dtype=xp.float32, device=device),
            xp.full((), 1.984152, dtype=xp.float32, device=device),
            xp.full((), 1.9908988, dtype=xp.float32, device=device),
            xp.full((), 1.9977348, dtype=xp.float32, device=device),
            xp.full((), 2.0046618, dtype=xp.float32, device=device),
            xp.full((), 2.0116827, dtype=xp.float32, device=device),
            xp.full((), 2.0188003, dtype=xp.float32, device=device),
            xp.full((), 2.0260167, dtype=xp.float32, device=device),
            xp.full((), 2.0333352, dtype=xp.float32, device=device),
            xp.full((), 2.0407588, dtype=xp.float32, device=device),
            xp.full((), 2.0482905, dtype=xp.float32, device=device),
            xp.full((), 2.0559335, dtype=xp.float32, device=device),
            xp.full((), 2.0636911, dtype=xp.float32, device=device),
            xp.full((), 2.0715673, dtype=xp.float32, device=device),
            xp.full((), 2.0795655, dtype=xp.float32, device=device),
            xp.full((), 2.0876896, dtype=xp.float32, device=device),
            xp.full((), 2.095944, dtype=xp.float32, device=device),
            xp.full((), 2.1043324, dtype=xp.float32, device=device),
            xp.full((), 2.1128597, dtype=xp.float32, device=device),
            xp.full((), 2.121531, dtype=xp.float32, device=device),
            xp.full((), 2.1303506, dtype=xp.float32, device=device),
            xp.full((), 2.1393242, dtype=xp.float32, device=device),
            xp.full((), 2.148457, dtype=xp.float32, device=device),
            xp.full((), 2.1577554, dtype=xp.float32, device=device),
            xp.full((), 2.1672251, dtype=xp.float32, device=device),
            xp.full((), 2.176873, dtype=xp.float32, device=device),
            xp.full((), 2.1867056, dtype=xp.float32, device=device),
            xp.full((), 2.1967306, dtype=xp.float32, device=device),
            xp.full((), 2.2069554, dtype=xp.float32, device=device),
            xp.full((), 2.2173886, dtype=xp.float32, device=device),
            xp.full((), 2.2280388, dtype=xp.float32, device=device),
            xp.full((), 2.2389154, dtype=xp.float32, device=device),
            xp.full((), 2.2500284, dtype=xp.float32, device=device),
            xp.full((), 2.261388, dtype=xp.float32, device=device),
            xp.full((), 2.2730062, dtype=xp.float32, device=device),
            xp.full((), 2.284895, dtype=xp.float32, device=device),
            xp.full((), 2.297067, dtype=xp.float32, device=device),
            xp.full((), 2.3095365, dtype=xp.float32, device=device),
            xp.full((), 2.3223188, dtype=xp.float32, device=device),
            xp.full((), 2.3354297, dtype=xp.float32, device=device),
            xp.full((), 2.348887, dtype=xp.float32, device=device),
            xp.full((), 2.3627098, dtype=xp.float32, device=device),
            xp.full((), 2.3769183, dtype=xp.float32, device=device),
            xp.full((), 2.391535, dtype=xp.float32, device=device),
            xp.full((), 2.4065847, dtype=xp.float32, device=device),
            xp.full((), 2.4220936, dtype=xp.float32, device=device),
            xp.full((), 2.4380908, dtype=xp.float32, device=device),
            xp.full((), 2.454609, dtype=xp.float32, device=device),
            xp.full((), 2.4716825, dtype=xp.float32, device=device),
            xp.full((), 2.489351, dtype=xp.float32, device=device),
            xp.full((), 2.5076578, dtype=xp.float32, device=device),
            xp.full((), 2.526651, dtype=xp.float32, device=device),
            xp.full((), 2.546384, dtype=xp.float32, device=device),
            xp.full((), 2.566918, dtype=xp.float32, device=device),
            xp.full((), 2.5883205, dtype=xp.float32, device=device),
            xp.full((), 2.6106691, dtype=xp.float32, device=device),
            xp.full((), 2.6340518, dtype=xp.float32, device=device),
            xp.full((), 2.6585696, dtype=xp.float32, device=device),
            xp.full((), 2.6843388, dtype=xp.float32, device=device),
            xp.full((), 2.7114952, dtype=xp.float32, device=device),
            xp.full((), 2.740197, dtype=xp.float32, device=device),
            xp.full((), 2.7706318, dtype=xp.float32, device=device),
            xp.full((), 2.8030236, dtype=xp.float32, device=device),
            xp.full((), 2.8376424, dtype=xp.float32, device=device),
            xp.full((), 2.874819, dtype=xp.float32, device=device),
            xp.full((), 2.9149628, dtype=xp.float32, device=device),
            xp.full((), 2.958591, dtype=xp.float32, device=device),
            xp.full((), 3.0063684, dtype=xp.float32, device=device),
            xp.full((), 3.059171, dtype=xp.float32, device=device),
            xp.full((), 3.1181848, dtype=xp.float32, device=device),
            xp.full((), 3.185073, dtype=xp.float32, device=device),
            xp.full((), 3.2622705, dtype=xp.float32, device=device),
            xp.full((), 3.3535533, dtype=xp.float32, device=device),
            xp.full((), 3.4652474, dtype=xp.float32, device=device),
            xp.full((), 3.6092105, dtype=xp.float32, device=device),
            xp.full((), 3.8120654, dtype=xp.float32, device=device),
            xp.full((), 4.158761, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


def atanh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded hyperbolic arc-tangent for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = atanh_impl(xp, device, x)
    return out


def atanh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond):
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    (au) >= (xp.full((), 1065353216, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                au=au,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda au: utils._cast_bool(
                            xp,
                            (au)
                            == (
                                xp.full((), 1065353216, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda au, u: xp.astype(
                                    xp.where(
                                        utils._cast_bool(xp, (au) == (u)),
                                        xp.full(
                                            (),
                                            float("inf"),
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        xp.full(
                                            (),
                                            float("-inf"),
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                    ),
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                au=au,
                                u=u,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1,
                                    ...,
                                )

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda au: utils._cast_bool(
                            xp,
                            (au)
                            > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda x: (x) + (x), out, ..., x=x
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0,
                                    ...,
                                )

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full(
                            (), float("nan"), dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (),
                                float("nan"),
                                dtype=utils._float16(xp),
                                device=device,
                            )

                        cond_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        t = utils._apply_where_with_out(xp, cond, lambda v: v, t, ..., v=v)
        neg: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        neg = utils._apply_where_with_out(
            xp,
            cond,
            lambda u: xp.astype(
                (u) >> (xp.full((), 31, dtype=xp.uint32, device=device)), xp.int32
            ),
            neg,
            ...,
            u=u,
        )
        s: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond,
            lambda neg: (utils.Constant.eval(xp, device, lut))[
                xp.astype(neg, xp.uint64)
            ],
            s,
            ...,
            neg=neg,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    (au) >= (xp.full((), 1056964608, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_0):
                i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda au: xp.astype(
                        (
                            (au)
                            - (xp.full((), 1056964608, dtype=xp.uint32, device=device))
                        )
                        >> (xp.full((), 13, dtype=xp.uint32, device=device)),
                        xp.int32,
                    ),
                    i,
                    ...,
                    au=au,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda s, i: xp.astype(
                            (s)
                            * (
                                (utils.Constant.eval(xp, device, T1))[
                                    xp.astype(i, xp.uint64)
                                ]
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        s=s,
                        i=i,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    (au) <= (xp.full((), 1021870080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                au=au,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda au: utils._cast_bool(
                            xp, (au) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1_0_1,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0_1, lambda x: x, out, ..., x=x
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
                                    ...,
                                )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda t: xp.astype(
                            utils.mul_add_float32(
                                xp,
                                t,
                                xp.full(
                                    (), 0.00024414063, dtype=xp.float32, device=device
                                ),
                                t,
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        t=t,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    (au) == (xp.full((), 1034387456, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                au=au,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda s: xp.astype(
                            (s)
                            * (
                                xp.full((), 0.08197021, dtype=xp.float32, device=device)
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        s=s,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        tt: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        tt = utils._apply_where_with_out(xp, cond, lambda t: (t) * (t), tt, ..., t=t)
        c9: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c9 = utils._apply_where_with_out(
            xp,
            cond,
            lambda tt: utils.mul_add_float32(
                xp,
                xp.full((), 0.15805486, dtype=xp.float32, device=device),
                tt,
                xp.full((), 0.09548944, dtype=xp.float32, device=device),
            ),
            c9,
            ...,
            tt=tt,
        )
        c5: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c5 = utils._apply_where_with_out(
            xp,
            cond,
            lambda tt: utils.mul_add_float32(
                xp,
                xp.full((), 0.14429852, dtype=xp.float32, device=device),
                tt,
                xp.full((), 0.19994532, dtype=xp.float32, device=device),
            ),
            c5,
            ...,
            tt=tt,
        )
        c1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        c1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda tt: utils.mul_add_float32(
                xp,
                xp.full((), 0.33333418, dtype=xp.float32, device=device),
                tt,
                xp.full((), 1.0000002, dtype=xp.float32, device=device),
            ),
            c1,
            ...,
            tt=tt,
        )
        c5 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c9, tt, c5: utils.mul_add_float32(xp, c9, (tt) * (tt), c5),
            c5,
            ...,
            c9=c9,
            tt=tt,
            c5=c5,
        )
        c1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c5, tt, c1: utils.mul_add_float32(xp, c5, (tt) * (tt), c1),
            c1,
            ...,
            c5=c5,
            tt=tt,
            c1=c1,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda t, c1: xp.astype((t) * (c1), utils._float16(xp)),
                out,
                ...,
                t=t,
                c1=c1,
            )
            if True:  # scope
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

        if True:  # scope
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
