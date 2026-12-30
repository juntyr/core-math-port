# Correctly-rounded base-2 biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log2p1/log2p1f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log2p1"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[448]], utils.float32]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1928.375, dtype=xp.float32, device=device),
                xp.full(shape, -10.91317, dtype=xp.float32, device=device),
                xp.full(shape, 1725.375, dtype=xp.float32, device=device),
                xp.full(shape, -10.752694, dtype=xp.float32, device=device),
                xp.full(shape, 1561.0, dtype=xp.float32, device=device),
                xp.full(shape, -10.608254, dtype=xp.float32, device=device),
                xp.full(shape, 1425.125, dtype=xp.float32, device=device),
                xp.full(shape, -10.476872, dtype=xp.float32, device=device),
                xp.full(shape, 1311.125, dtype=xp.float32, device=device),
                xp.full(shape, -10.356589, dtype=xp.float32, device=device),
                xp.full(shape, 1214.0, dtype=xp.float32, device=device),
                xp.full(shape, -10.245553, dtype=xp.float32, device=device),
                xp.full(shape, 1130.25, dtype=xp.float32, device=device),
                xp.full(shape, -10.1424265, dtype=xp.float32, device=device),
                xp.full(shape, 1057.25, dtype=xp.float32, device=device),
                xp.full(shape, -10.046101, dtype=xp.float32, device=device),
                xp.full(shape, 964.1875, dtype=xp.float32, device=device),
                xp.full(shape, -9.91317, dtype=xp.float32, device=device),
                xp.full(shape, 862.6875, dtype=xp.float32, device=device),
                xp.full(shape, -9.752694, dtype=xp.float32, device=device),
                xp.full(shape, 780.5, dtype=xp.float32, device=device),
                xp.full(shape, -9.608254, dtype=xp.float32, device=device),
                xp.full(shape, 712.5625, dtype=xp.float32, device=device),
                xp.full(shape, -9.476872, dtype=xp.float32, device=device),
                xp.full(shape, 655.5625, dtype=xp.float32, device=device),
                xp.full(shape, -9.356589, dtype=xp.float32, device=device),
                xp.full(shape, 607.0, dtype=xp.float32, device=device),
                xp.full(shape, -9.245553, dtype=xp.float32, device=device),
                xp.full(shape, 565.125, dtype=xp.float32, device=device),
                xp.full(shape, -9.1424265, dtype=xp.float32, device=device),
                xp.full(shape, 528.625, dtype=xp.float32, device=device),
                xp.full(shape, -9.046101, dtype=xp.float32, device=device),
                xp.full(shape, 482.09375, dtype=xp.float32, device=device),
                xp.full(shape, -8.91317, dtype=xp.float32, device=device),
                xp.full(shape, 431.34375, dtype=xp.float32, device=device),
                xp.full(shape, -8.752694, dtype=xp.float32, device=device),
                xp.full(shape, 390.25, dtype=xp.float32, device=device),
                xp.full(shape, -8.608254, dtype=xp.float32, device=device),
                xp.full(shape, 356.28125, dtype=xp.float32, device=device),
                xp.full(shape, -8.476872, dtype=xp.float32, device=device),
                xp.full(shape, 327.78125, dtype=xp.float32, device=device),
                xp.full(shape, -8.356589, dtype=xp.float32, device=device),
                xp.full(shape, 303.5, dtype=xp.float32, device=device),
                xp.full(shape, -8.245553, dtype=xp.float32, device=device),
                xp.full(shape, 282.5625, dtype=xp.float32, device=device),
                xp.full(shape, -8.1424265, dtype=xp.float32, device=device),
                xp.full(shape, 264.3125, dtype=xp.float32, device=device),
                xp.full(shape, -8.046101, dtype=xp.float32, device=device),
                xp.full(shape, 241.04688, dtype=xp.float32, device=device),
                xp.full(shape, -7.91317, dtype=xp.float32, device=device),
                xp.full(shape, 215.67188, dtype=xp.float32, device=device),
                xp.full(shape, -7.752694, dtype=xp.float32, device=device),
                xp.full(shape, 195.125, dtype=xp.float32, device=device),
                xp.full(shape, -7.608255, dtype=xp.float32, device=device),
                xp.full(shape, 178.14063, dtype=xp.float32, device=device),
                xp.full(shape, -7.476873, dtype=xp.float32, device=device),
                xp.full(shape, 163.89063, dtype=xp.float32, device=device),
                xp.full(shape, -7.3565893, dtype=xp.float32, device=device),
                xp.full(shape, 151.75, dtype=xp.float32, device=device),
                xp.full(shape, -7.2455525, dtype=xp.float32, device=device),
                xp.full(shape, 141.28125, dtype=xp.float32, device=device),
                xp.full(shape, -7.142426, dtype=xp.float32, device=device),
                xp.full(shape, 132.15625, dtype=xp.float32, device=device),
                xp.full(shape, -7.0461006, dtype=xp.float32, device=device),
                xp.full(shape, 120.52344, dtype=xp.float32, device=device),
                xp.full(shape, -6.91317, dtype=xp.float32, device=device),
                xp.full(shape, 107.83594, dtype=xp.float32, device=device),
                xp.full(shape, -6.752694, dtype=xp.float32, device=device),
                xp.full(shape, 97.5625, dtype=xp.float32, device=device),
                xp.full(shape, -6.608255, dtype=xp.float32, device=device),
                xp.full(shape, 89.07031, dtype=xp.float32, device=device),
                xp.full(shape, -6.476873, dtype=xp.float32, device=device),
                xp.full(shape, 81.94531, dtype=xp.float32, device=device),
                xp.full(shape, -6.3565893, dtype=xp.float32, device=device),
                xp.full(shape, 75.875, dtype=xp.float32, device=device),
                xp.full(shape, -6.2455525, dtype=xp.float32, device=device),
                xp.full(shape, 70.640625, dtype=xp.float32, device=device),
                xp.full(shape, -6.142426, dtype=xp.float32, device=device),
                xp.full(shape, 66.078125, dtype=xp.float32, device=device),
                xp.full(shape, -6.0461006, dtype=xp.float32, device=device),
                xp.full(shape, 60.26172, dtype=xp.float32, device=device),
                xp.full(shape, -5.91317, dtype=xp.float32, device=device),
                xp.full(shape, 53.91797, dtype=xp.float32, device=device),
                xp.full(shape, -5.752694, dtype=xp.float32, device=device),
                xp.full(shape, 48.78125, dtype=xp.float32, device=device),
                xp.full(shape, -5.608255, dtype=xp.float32, device=device),
                xp.full(shape, 44.535156, dtype=xp.float32, device=device),
                xp.full(shape, -5.476873, dtype=xp.float32, device=device),
                xp.full(shape, 40.972656, dtype=xp.float32, device=device),
                xp.full(shape, -5.3565893, dtype=xp.float32, device=device),
                xp.full(shape, 37.9375, dtype=xp.float32, device=device),
                xp.full(shape, -5.2455525, dtype=xp.float32, device=device),
                xp.full(shape, 35.320313, dtype=xp.float32, device=device),
                xp.full(shape, -5.142426, dtype=xp.float32, device=device),
                xp.full(shape, 33.039063, dtype=xp.float32, device=device),
                xp.full(shape, -5.0461006, dtype=xp.float32, device=device),
                xp.full(shape, 30.13086, dtype=xp.float32, device=device),
                xp.full(shape, -4.91317, dtype=xp.float32, device=device),
                xp.full(shape, 26.958984, dtype=xp.float32, device=device),
                xp.full(shape, -4.752694, dtype=xp.float32, device=device),
                xp.full(shape, 24.390625, dtype=xp.float32, device=device),
                xp.full(shape, -4.608255, dtype=xp.float32, device=device),
                xp.full(shape, 22.267578, dtype=xp.float32, device=device),
                xp.full(shape, -4.476873, dtype=xp.float32, device=device),
                xp.full(shape, 20.486328, dtype=xp.float32, device=device),
                xp.full(shape, -4.3565893, dtype=xp.float32, device=device),
                xp.full(shape, 18.96875, dtype=xp.float32, device=device),
                xp.full(shape, -4.2455525, dtype=xp.float32, device=device),
                xp.full(shape, 17.660156, dtype=xp.float32, device=device),
                xp.full(shape, -4.142426, dtype=xp.float32, device=device),
                xp.full(shape, 16.519531, dtype=xp.float32, device=device),
                xp.full(shape, -4.0461006, dtype=xp.float32, device=device),
                xp.full(shape, 15.06543, dtype=xp.float32, device=device),
                xp.full(shape, -3.9131699, dtype=xp.float32, device=device),
                xp.full(shape, 13.479492, dtype=xp.float32, device=device),
                xp.full(shape, -3.7526941, dtype=xp.float32, device=device),
                xp.full(shape, 12.1953125, dtype=xp.float32, device=device),
                xp.full(shape, -3.608255, dtype=xp.float32, device=device),
                xp.full(shape, 11.133789, dtype=xp.float32, device=device),
                xp.full(shape, -3.4768727, dtype=xp.float32, device=device),
                xp.full(shape, 10.243164, dtype=xp.float32, device=device),
                xp.full(shape, -3.3565896, dtype=xp.float32, device=device),
                xp.full(shape, 9.484375, dtype=xp.float32, device=device),
                xp.full(shape, -3.2455528, dtype=xp.float32, device=device),
                xp.full(shape, 8.830078, dtype=xp.float32, device=device),
                xp.full(shape, -3.1424263, dtype=xp.float32, device=device),
                xp.full(shape, 8.259766, dtype=xp.float32, device=device),
                xp.full(shape, -3.0461009, dtype=xp.float32, device=device),
                xp.full(shape, 7.532715, dtype=xp.float32, device=device),
                xp.full(shape, -2.9131699, dtype=xp.float32, device=device),
                xp.full(shape, 6.739746, dtype=xp.float32, device=device),
                xp.full(shape, -2.7526941, dtype=xp.float32, device=device),
                xp.full(shape, 6.0976563, dtype=xp.float32, device=device),
                xp.full(shape, -2.608255, dtype=xp.float32, device=device),
                xp.full(shape, 5.5668945, dtype=xp.float32, device=device),
                xp.full(shape, -2.4768727, dtype=xp.float32, device=device),
                xp.full(shape, 5.121582, dtype=xp.float32, device=device),
                xp.full(shape, -2.3565896, dtype=xp.float32, device=device),
                xp.full(shape, 4.7421875, dtype=xp.float32, device=device),
                xp.full(shape, -2.2455528, dtype=xp.float32, device=device),
                xp.full(shape, 4.415039, dtype=xp.float32, device=device),
                xp.full(shape, -2.1424263, dtype=xp.float32, device=device),
                xp.full(shape, 4.129883, dtype=xp.float32, device=device),
                xp.full(shape, -2.0461009, dtype=xp.float32, device=device),
                xp.full(shape, 3.7663574, dtype=xp.float32, device=device),
                xp.full(shape, -1.9131699, dtype=xp.float32, device=device),
                xp.full(shape, 3.369873, dtype=xp.float32, device=device),
                xp.full(shape, -1.7526942, dtype=xp.float32, device=device),
                xp.full(shape, 3.0488281, dtype=xp.float32, device=device),
                xp.full(shape, -1.6082548, dtype=xp.float32, device=device),
                xp.full(shape, 2.7834473, dtype=xp.float32, device=device),
                xp.full(shape, -1.4768728, dtype=xp.float32, device=device),
                xp.full(shape, 2.560791, dtype=xp.float32, device=device),
                xp.full(shape, -1.3565896, dtype=xp.float32, device=device),
                xp.full(shape, 2.3710938, dtype=xp.float32, device=device),
                xp.full(shape, -1.2455527, dtype=xp.float32, device=device),
                xp.full(shape, 2.2075195, dtype=xp.float32, device=device),
                xp.full(shape, -1.1424263, dtype=xp.float32, device=device),
                xp.full(shape, 2.0649414, dtype=xp.float32, device=device),
                xp.full(shape, -1.0461009, dtype=xp.float32, device=device),
                xp.full(shape, 1.8831787, dtype=xp.float32, device=device),
                xp.full(shape, -0.9131699, dtype=xp.float32, device=device),
                xp.full(shape, 1.6849365, dtype=xp.float32, device=device),
                xp.full(shape, -0.75269425, dtype=xp.float32, device=device),
                xp.full(shape, 1.5244141, dtype=xp.float32, device=device),
                xp.full(shape, -0.60825485, dtype=xp.float32, device=device),
                xp.full(shape, 1.3917236, dtype=xp.float32, device=device),
                xp.full(shape, -0.47687274, dtype=xp.float32, device=device),
                xp.full(shape, 1.2803955, dtype=xp.float32, device=device),
                xp.full(shape, -0.35658953, dtype=xp.float32, device=device),
                xp.full(shape, 1.1855469, dtype=xp.float32, device=device),
                xp.full(shape, -0.2455527, dtype=xp.float32, device=device),
                xp.full(shape, 1.1037598, dtype=xp.float32, device=device),
                xp.full(shape, -0.14242621, dtype=xp.float32, device=device),
                xp.full(shape, 1.0324707, dtype=xp.float32, device=device),
                xp.full(shape, -0.046100847, dtype=xp.float32, device=device),
                xp.full(shape, 0.94158936, dtype=xp.float32, device=device),
                xp.full(shape, 0.08683009, dtype=xp.float32, device=device),
                xp.full(shape, 0.84246826, dtype=xp.float32, device=device),
                xp.full(shape, 0.24730575, dtype=xp.float32, device=device),
                xp.full(shape, 0.76220703, dtype=xp.float32, device=device),
                xp.full(shape, 0.39174518, dtype=xp.float32, device=device),
                xp.full(shape, 0.6958618, dtype=xp.float32, device=device),
                xp.full(shape, 0.52312726, dtype=xp.float32, device=device),
                xp.full(shape, 0.64019775, dtype=xp.float32, device=device),
                xp.full(shape, 0.6434105, dtype=xp.float32, device=device),
                xp.full(shape, 0.59277344, dtype=xp.float32, device=device),
                xp.full(shape, 0.7544473, dtype=xp.float32, device=device),
                xp.full(shape, 0.5518799, dtype=xp.float32, device=device),
                xp.full(shape, 0.8575738, dtype=xp.float32, device=device),
                xp.full(shape, 0.51623535, dtype=xp.float32, device=device),
                xp.full(shape, 0.95389915, dtype=xp.float32, device=device),
                xp.full(shape, 0.47079468, dtype=xp.float32, device=device),
                xp.full(shape, 1.0868301, dtype=xp.float32, device=device),
                xp.full(shape, 0.42123413, dtype=xp.float32, device=device),
                xp.full(shape, 1.2473056, dtype=xp.float32, device=device),
                xp.full(shape, 0.38110352, dtype=xp.float32, device=device),
                xp.full(shape, 1.3917451, dtype=xp.float32, device=device),
                xp.full(shape, 0.3479309, dtype=xp.float32, device=device),
                xp.full(shape, 1.5231272, dtype=xp.float32, device=device),
                xp.full(shape, 0.32009888, dtype=xp.float32, device=device),
                xp.full(shape, 1.6434104, dtype=xp.float32, device=device),
                xp.full(shape, 0.29638672, dtype=xp.float32, device=device),
                xp.full(shape, 1.7544473, dtype=xp.float32, device=device),
                xp.full(shape, 0.27593994, dtype=xp.float32, device=device),
                xp.full(shape, 1.8575737, dtype=xp.float32, device=device),
                xp.full(shape, 0.25811768, dtype=xp.float32, device=device),
                xp.full(shape, 1.9538991, dtype=xp.float32, device=device),
                xp.full(shape, 0.23539734, dtype=xp.float32, device=device),
                xp.full(shape, 2.0868301, dtype=xp.float32, device=device),
                xp.full(shape, 0.21061707, dtype=xp.float32, device=device),
                xp.full(shape, 2.2473059, dtype=xp.float32, device=device),
                xp.full(shape, 0.19055176, dtype=xp.float32, device=device),
                xp.full(shape, 2.391745, dtype=xp.float32, device=device),
                xp.full(shape, 0.17396545, dtype=xp.float32, device=device),
                xp.full(shape, 2.5231273, dtype=xp.float32, device=device),
                xp.full(shape, 0.16004944, dtype=xp.float32, device=device),
                xp.full(shape, 2.6434104, dtype=xp.float32, device=device),
                xp.full(shape, 0.14819336, dtype=xp.float32, device=device),
                xp.full(shape, 2.7544472, dtype=xp.float32, device=device),
                xp.full(shape, 0.13796997, dtype=xp.float32, device=device),
                xp.full(shape, 2.8575737, dtype=xp.float32, device=device),
                xp.full(shape, 0.12905884, dtype=xp.float32, device=device),
                xp.full(shape, 2.9538991, dtype=xp.float32, device=device),
                xp.full(shape, 0.11769867, dtype=xp.float32, device=device),
                xp.full(shape, 3.0868301, dtype=xp.float32, device=device),
                xp.full(shape, 0.10530853, dtype=xp.float32, device=device),
                xp.full(shape, 3.2473059, dtype=xp.float32, device=device),
                xp.full(shape, 0.09527588, dtype=xp.float32, device=device),
                xp.full(shape, 3.391745, dtype=xp.float32, device=device),
                xp.full(shape, 0.08698273, dtype=xp.float32, device=device),
                xp.full(shape, 3.5231273, dtype=xp.float32, device=device),
                xp.full(shape, 0.08002472, dtype=xp.float32, device=device),
                xp.full(shape, 3.6434104, dtype=xp.float32, device=device),
                xp.full(shape, 0.07409668, dtype=xp.float32, device=device),
                xp.full(shape, 3.7544472, dtype=xp.float32, device=device),
                xp.full(shape, 0.068984985, dtype=xp.float32, device=device),
                xp.full(shape, 3.8575737, dtype=xp.float32, device=device),
                xp.full(shape, 0.06452942, dtype=xp.float32, device=device),
                xp.full(shape, 3.9538991, dtype=xp.float32, device=device),
                xp.full(shape, 0.058849335, dtype=xp.float32, device=device),
                xp.full(shape, 4.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.052654266, dtype=xp.float32, device=device),
                xp.full(shape, 4.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.04763794, dtype=xp.float32, device=device),
                xp.full(shape, 4.391745, dtype=xp.float32, device=device),
                xp.full(shape, 0.043491364, dtype=xp.float32, device=device),
                xp.full(shape, 4.523127, dtype=xp.float32, device=device),
                xp.full(shape, 0.04001236, dtype=xp.float32, device=device),
                xp.full(shape, 4.6434107, dtype=xp.float32, device=device),
                xp.full(shape, 0.03704834, dtype=xp.float32, device=device),
                xp.full(shape, 4.7544475, dtype=xp.float32, device=device),
                xp.full(shape, 0.034492493, dtype=xp.float32, device=device),
                xp.full(shape, 4.857574, dtype=xp.float32, device=device),
                xp.full(shape, 0.03226471, dtype=xp.float32, device=device),
                xp.full(shape, 4.9538994, dtype=xp.float32, device=device),
                xp.full(shape, 0.029424667, dtype=xp.float32, device=device),
                xp.full(shape, 5.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.026327133, dtype=xp.float32, device=device),
                xp.full(shape, 5.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.02381897, dtype=xp.float32, device=device),
                xp.full(shape, 5.391745, dtype=xp.float32, device=device),
                xp.full(shape, 0.021745682, dtype=xp.float32, device=device),
                xp.full(shape, 5.523127, dtype=xp.float32, device=device),
                xp.full(shape, 0.02000618, dtype=xp.float32, device=device),
                xp.full(shape, 5.6434107, dtype=xp.float32, device=device),
                xp.full(shape, 0.01852417, dtype=xp.float32, device=device),
                xp.full(shape, 5.7544475, dtype=xp.float32, device=device),
                xp.full(shape, 0.017246246, dtype=xp.float32, device=device),
                xp.full(shape, 5.857574, dtype=xp.float32, device=device),
                xp.full(shape, 0.016132355, dtype=xp.float32, device=device),
                xp.full(shape, 5.9538994, dtype=xp.float32, device=device),
                xp.full(shape, 0.014712334, dtype=xp.float32, device=device),
                xp.full(shape, 6.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.013163567, dtype=xp.float32, device=device),
                xp.full(shape, 6.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.011909485, dtype=xp.float32, device=device),
                xp.full(shape, 6.391745, dtype=xp.float32, device=device),
                xp.full(shape, 0.010872841, dtype=xp.float32, device=device),
                xp.full(shape, 6.523127, dtype=xp.float32, device=device),
                xp.full(shape, 0.01000309, dtype=xp.float32, device=device),
                xp.full(shape, 6.6434107, dtype=xp.float32, device=device),
                xp.full(shape, 0.009262085, dtype=xp.float32, device=device),
                xp.full(shape, 6.7544475, dtype=xp.float32, device=device),
                xp.full(shape, 0.008623123, dtype=xp.float32, device=device),
                xp.full(shape, 6.857574, dtype=xp.float32, device=device),
                xp.full(shape, 0.008066177, dtype=xp.float32, device=device),
                xp.full(shape, 6.9538994, dtype=xp.float32, device=device),
                xp.full(shape, 0.007356167, dtype=xp.float32, device=device),
                xp.full(shape, 7.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.0065817833, dtype=xp.float32, device=device),
                xp.full(shape, 7.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.0059547424, dtype=xp.float32, device=device),
                xp.full(shape, 7.391745, dtype=xp.float32, device=device),
                xp.full(shape, 0.0054364204, dtype=xp.float32, device=device),
                xp.full(shape, 7.523127, dtype=xp.float32, device=device),
                xp.full(shape, 0.005001545, dtype=xp.float32, device=device),
                xp.full(shape, 7.6434107, dtype=xp.float32, device=device),
                xp.full(shape, 0.0046310425, dtype=xp.float32, device=device),
                xp.full(shape, 7.7544475, dtype=xp.float32, device=device),
                xp.full(shape, 0.0043115616, dtype=xp.float32, device=device),
                xp.full(shape, 7.857574, dtype=xp.float32, device=device),
                xp.full(shape, 0.0040330887, dtype=xp.float32, device=device),
                xp.full(shape, 7.9538994, dtype=xp.float32, device=device),
                xp.full(shape, 0.0036780834, dtype=xp.float32, device=device),
                xp.full(shape, 8.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.0032908916, dtype=xp.float32, device=device),
                xp.full(shape, 8.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.0029773712, dtype=xp.float32, device=device),
                xp.full(shape, 8.391746, dtype=xp.float32, device=device),
                xp.full(shape, 0.0027182102, dtype=xp.float32, device=device),
                xp.full(shape, 8.523128, dtype=xp.float32, device=device),
                xp.full(shape, 0.0025007725, dtype=xp.float32, device=device),
                xp.full(shape, 8.643411, dtype=xp.float32, device=device),
                xp.full(shape, 0.0023155212, dtype=xp.float32, device=device),
                xp.full(shape, 8.754447, dtype=xp.float32, device=device),
                xp.full(shape, 0.0021557808, dtype=xp.float32, device=device),
                xp.full(shape, 8.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 0.0020165443, dtype=xp.float32, device=device),
                xp.full(shape, 8.953899, dtype=xp.float32, device=device),
                xp.full(shape, 0.0018390417, dtype=xp.float32, device=device),
                xp.full(shape, 9.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.0016454458, dtype=xp.float32, device=device),
                xp.full(shape, 9.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.0014886856, dtype=xp.float32, device=device),
                xp.full(shape, 9.391746, dtype=xp.float32, device=device),
                xp.full(shape, 0.0013591051, dtype=xp.float32, device=device),
                xp.full(shape, 9.523128, dtype=xp.float32, device=device),
                xp.full(shape, 0.0012503862, dtype=xp.float32, device=device),
                xp.full(shape, 9.643411, dtype=xp.float32, device=device),
                xp.full(shape, 0.0011577606, dtype=xp.float32, device=device),
                xp.full(shape, 9.754447, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010778904, dtype=xp.float32, device=device),
                xp.full(shape, 9.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010082722, dtype=xp.float32, device=device),
                xp.full(shape, 9.953899, dtype=xp.float32, device=device),
                xp.full(shape, 0.00091952085, dtype=xp.float32, device=device),
                xp.full(shape, 10.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.0008227229, dtype=xp.float32, device=device),
                xp.full(shape, 10.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.0007443428, dtype=xp.float32, device=device),
                xp.full(shape, 10.391746, dtype=xp.float32, device=device),
                xp.full(shape, 0.00067955256, dtype=xp.float32, device=device),
                xp.full(shape, 10.523128, dtype=xp.float32, device=device),
                xp.full(shape, 0.0006251931, dtype=xp.float32, device=device),
                xp.full(shape, 10.643411, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005788803, dtype=xp.float32, device=device),
                xp.full(shape, 10.754447, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005389452, dtype=xp.float32, device=device),
                xp.full(shape, 10.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005041361, dtype=xp.float32, device=device),
                xp.full(shape, 10.953899, dtype=xp.float32, device=device),
                xp.full(shape, 0.00045976043, dtype=xp.float32, device=device),
                xp.full(shape, 11.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.00041136146, dtype=xp.float32, device=device),
                xp.full(shape, 11.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.0003721714, dtype=xp.float32, device=device),
                xp.full(shape, 11.391746, dtype=xp.float32, device=device),
                xp.full(shape, 0.00033977628, dtype=xp.float32, device=device),
                xp.full(shape, 11.523128, dtype=xp.float32, device=device),
                xp.full(shape, 0.00031259656, dtype=xp.float32, device=device),
                xp.full(shape, 11.643411, dtype=xp.float32, device=device),
                xp.full(shape, 0.00028944016, dtype=xp.float32, device=device),
                xp.full(shape, 11.754447, dtype=xp.float32, device=device),
                xp.full(shape, 0.0002694726, dtype=xp.float32, device=device),
                xp.full(shape, 11.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 0.00025206804, dtype=xp.float32, device=device),
                xp.full(shape, 11.953899, dtype=xp.float32, device=device),
                xp.full(shape, 0.00022988021, dtype=xp.float32, device=device),
                xp.full(shape, 12.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.00020568073, dtype=xp.float32, device=device),
                xp.full(shape, 12.247306, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001860857, dtype=xp.float32, device=device),
                xp.full(shape, 12.391746, dtype=xp.float32, device=device),
                xp.full(shape, 0.00016988814, dtype=xp.float32, device=device),
                xp.full(shape, 12.523128, dtype=xp.float32, device=device),
                xp.full(shape, 0.00015629828, dtype=xp.float32, device=device),
                xp.full(shape, 12.643411, dtype=xp.float32, device=device),
                xp.full(shape, 0.00014472008, dtype=xp.float32, device=device),
                xp.full(shape, 12.754447, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001347363, dtype=xp.float32, device=device),
                xp.full(shape, 12.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 0.00012603402, dtype=xp.float32, device=device),
                xp.full(shape, 12.953899, dtype=xp.float32, device=device),
                xp.full(shape, 0.00011494011, dtype=xp.float32, device=device),
                xp.full(shape, 13.08683, dtype=xp.float32, device=device),
                xp.full(shape, 0.000102840364, dtype=xp.float32, device=device),
                xp.full(shape, 13.247306, dtype=xp.float32, device=device),
                xp.full(shape, 9.304285e-5, dtype=xp.float32, device=device),
                xp.full(shape, 13.391746, dtype=xp.float32, device=device),
                xp.full(shape, 8.494407e-5, dtype=xp.float32, device=device),
                xp.full(shape, 13.523128, dtype=xp.float32, device=device),
                xp.full(shape, 7.814914e-5, dtype=xp.float32, device=device),
                xp.full(shape, 13.643411, dtype=xp.float32, device=device),
                xp.full(shape, 7.236004e-5, dtype=xp.float32, device=device),
                xp.full(shape, 13.754447, dtype=xp.float32, device=device),
                xp.full(shape, 6.736815e-5, dtype=xp.float32, device=device),
                xp.full(shape, 13.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 6.301701e-5, dtype=xp.float32, device=device),
                xp.full(shape, 13.953899, dtype=xp.float32, device=device),
                xp.full(shape, 5.7470053e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.08683, dtype=xp.float32, device=device),
                xp.full(shape, 5.1420182e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.247306, dtype=xp.float32, device=device),
                xp.full(shape, 4.6521425e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.391746, dtype=xp.float32, device=device),
                xp.full(shape, 4.2472035e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.523128, dtype=xp.float32, device=device),
                xp.full(shape, 3.907457e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.643411, dtype=xp.float32, device=device),
                xp.full(shape, 3.618002e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.754447, dtype=xp.float32, device=device),
                xp.full(shape, 3.3684075e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 3.1508505e-5, dtype=xp.float32, device=device),
                xp.full(shape, 14.953899, dtype=xp.float32, device=device),
                xp.full(shape, 2.8735027e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.08683, dtype=xp.float32, device=device),
                xp.full(shape, 2.5710091e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.247306, dtype=xp.float32, device=device),
                xp.full(shape, 2.3260713e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.391746, dtype=xp.float32, device=device),
                xp.full(shape, 2.1236017e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.523128, dtype=xp.float32, device=device),
                xp.full(shape, 1.9537285e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.643411, dtype=xp.float32, device=device),
                xp.full(shape, 1.809001e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.754447, dtype=xp.float32, device=device),
                xp.full(shape, 1.6842037e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.8575735, dtype=xp.float32, device=device),
                xp.full(shape, 1.5754253e-5, dtype=xp.float32, device=device),
                xp.full(shape, 15.953899, dtype=xp.float32, device=device),
                xp.full(shape, 1.4367513e-5, dtype=xp.float32, device=device),
                xp.full(shape, 16.08683, dtype=xp.float32, device=device),
                xp.full(shape, 1.28550455e-5, dtype=xp.float32, device=device),
                xp.full(shape, 16.247305, dtype=xp.float32, device=device),
                xp.full(shape, 1.1630356e-5, dtype=xp.float32, device=device),
                xp.full(shape, 16.391745, dtype=xp.float32, device=device),
                xp.full(shape, 1.0618009e-5, dtype=xp.float32, device=device),
                xp.full(shape, 16.523127, dtype=xp.float32, device=device),
                xp.full(shape, 9.7686425e-6, dtype=xp.float32, device=device),
                xp.full(shape, 16.64341, dtype=xp.float32, device=device),
                xp.full(shape, 9.045005e-6, dtype=xp.float32, device=device),
                xp.full(shape, 16.754448, dtype=xp.float32, device=device),
                xp.full(shape, 8.421019e-6, dtype=xp.float32, device=device),
                xp.full(shape, 16.857574, dtype=xp.float32, device=device),
                xp.full(shape, 7.877126e-6, dtype=xp.float32, device=device),
                xp.full(shape, 16.9539, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def log2p1_small[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    c3 = utils.mul_add_float32(
        xp,
        x,
        xp.full(shape, -0.25, dtype=xp.float32, device=device),
        xp.full(shape, 0.33333334, dtype=xp.float32, device=device),
    )
    c2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    c2 = utils.mul_add_float32(
        xp, x, c3, xp.full(shape, -0.5, dtype=xp.float32, device=device)
    )
    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    res = utils.mul_add_float32(xp, x, (x) * (c2), x)
    out = (res) * (xp.full(shape, 1.442695, dtype=xp.float32, device=device))
    return out
    return out


def log2p1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded base-2 biased logarithm function for binary16 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = log2p1_impl(xp, shape, device, x)
    return out


def log2p1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        shape, dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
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
            lambda shape, u: utils._cast_bool(
                xp, (u) >= (xp.full(shape, 3212836864, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(
                        shape, float("-inf"), dtype=utils._float16(xp), device=device
                    ),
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: utils._cast_bool(
                xp,
                ((au) >> (xp.full(shape, 23, dtype=xp.uint32, device=device)))
                == (xp.full(shape, 255, dtype=xp.uint32, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: utils._cast_bool(
                xp, (au) < (xp.full(shape, 1023410176, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond_0_1_2):
            res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, v: log2p1_small(xp, shape, device, v),
                impure,
                ...,
                shape=shape,
                v=v,
            )
            res = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, impure: impure,
                res,
                ...,
                shape=shape,
                impure=impure,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3114188800, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(
                        shape, -0.000437, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3131088896, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, -0.001769, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3166298112, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(
                        shape, -0.0331, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3091349504, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(
                        shape, -6.68e-5, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 949379072, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(
                        shape, 0.0001034, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 963166208, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(
                        shape, 0.0003202, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1019207680, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(
                        shape, 0.03342, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 972431360, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(
                        shape, 0.000677, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1006592000, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(
                        shape, 0.0112, dtype=utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                )

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, au, x, res: xp.astype(
                    xp.where(
                        utils._cast_bool(
                            xp,
                            (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        ),
                        xp.astype(x, xp.float32),
                        res,
                    ),
                    utils._float16(xp),
                ),
                out,
                ...,
                shape=shape,
                au=au,
                x=x,
                res=res,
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
        v = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: (
                (v) + (xp.full(shape, 1.0, dtype=xp.float32, device=device))
            ),
            v,
            ...,
            shape=shape,
            v=v,
        )
        u = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: utils._view_float32_as_uint32(xp, v),
            u,
            ...,
            shape=shape,
            v=v,
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: (
                (
                    utils._cast_bool(
                        xp,
                        ((u) << (xp.full(shape, 9, dtype=xp.uint32, device=device)))
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (u)
                        >= (xp.full(shape, 973078528, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond_0_1_2_3):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, u: xp.astype(
                    (
                        xp.astype(
                            (u) >> (xp.full(shape, 23, dtype=xp.uint32, device=device)),
                            xp.int32,
                        )
                    )
                    - (xp.full(shape, 127, dtype=xp.int32, device=device)),
                    utils._float16(xp),
                ),
                out,
                ...,
                shape=shape,
                u=u,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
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
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                (utils._view_float32_as_uint32(xp, v))
                >> (xp.full(shape, 20, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            i,
            ...,
            shape=shape,
            v=v,
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (i) - (xp.full(shape, 928, dtype=xp.int32, device=device)),
            i,
            ...,
            shape=shape,
            i=i,
        )
        z: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i, v: utils.mul_add_float32(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                ),
                v,
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
            ),
            z,
            ...,
            shape=shape,
            i=i,
            v=v,
        )
        impure_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                )
                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
            ),
            impure_0,
            ...,
            shape=shape,
            i=i,
        )
        impure_0_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: log2p1_small(xp, shape, device, z),
            impure_0_0,
            ...,
            shape=shape,
            z=z,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0, impure_0_0: xp.astype(
                (impure_0) + (impure_0_0), utils._float16(xp)
            ),
            out,
            ...,
            shape=shape,
            impure_0=impure_0,
            impure_0_0=impure_0_0,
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
    print("not all control flow returned in cr_log2p1f16\n", end="")
    raise RuntimeError()
