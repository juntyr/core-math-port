# Correctly-rounded base-10 biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log10p1/log10p1f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log10p1"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[448]], utils.float32]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1928.375, dtype=xp.float32, device=device),
                xp.full(shape, -3.2851915, dtype=xp.float32, device=device),
                xp.full(shape, 1725.375, dtype=xp.float32, device=device),
                xp.full(shape, -3.2368834, dtype=xp.float32, device=device),
                xp.full(shape, 1561.0, dtype=xp.float32, device=device),
                xp.full(shape, -3.193403, dtype=xp.float32, device=device),
                xp.full(shape, 1425.125, dtype=xp.float32, device=device),
                xp.full(shape, -3.153853, dtype=xp.float32, device=device),
                xp.full(shape, 1311.125, dtype=xp.float32, device=device),
                xp.full(shape, -3.117644, dtype=xp.float32, device=device),
                xp.full(shape, 1214.0, dtype=xp.float32, device=device),
                xp.full(shape, -3.0842187, dtype=xp.float32, device=device),
                xp.full(shape, 1130.25, dtype=xp.float32, device=device),
                xp.full(shape, -3.0531745, dtype=xp.float32, device=device),
                xp.full(shape, 1057.25, dtype=xp.float32, device=device),
                xp.full(shape, -3.0241778, dtype=xp.float32, device=device),
                xp.full(shape, 964.1875, dtype=xp.float32, device=device),
                xp.full(shape, -2.9841616, dtype=xp.float32, device=device),
                xp.full(shape, 862.6875, dtype=xp.float32, device=device),
                xp.full(shape, -2.9358535, dtype=xp.float32, device=device),
                xp.full(shape, 780.5, dtype=xp.float32, device=device),
                xp.full(shape, -2.8923728, dtype=xp.float32, device=device),
                xp.full(shape, 712.5625, dtype=xp.float32, device=device),
                xp.full(shape, -2.852823, dtype=xp.float32, device=device),
                xp.full(shape, 655.5625, dtype=xp.float32, device=device),
                xp.full(shape, -2.8166142, dtype=xp.float32, device=device),
                xp.full(shape, 607.0, dtype=xp.float32, device=device),
                xp.full(shape, -2.7831886, dtype=xp.float32, device=device),
                xp.full(shape, 565.125, dtype=xp.float32, device=device),
                xp.full(shape, -2.7521446, dtype=xp.float32, device=device),
                xp.full(shape, 528.625, dtype=xp.float32, device=device),
                xp.full(shape, -2.7231476, dtype=xp.float32, device=device),
                xp.full(shape, 482.09375, dtype=xp.float32, device=device),
                xp.full(shape, -2.6831315, dtype=xp.float32, device=device),
                xp.full(shape, 431.34375, dtype=xp.float32, device=device),
                xp.full(shape, -2.6348236, dtype=xp.float32, device=device),
                xp.full(shape, 390.25, dtype=xp.float32, device=device),
                xp.full(shape, -2.591343, dtype=xp.float32, device=device),
                xp.full(shape, 356.28125, dtype=xp.float32, device=device),
                xp.full(shape, -2.5517929, dtype=xp.float32, device=device),
                xp.full(shape, 327.78125, dtype=xp.float32, device=device),
                xp.full(shape, -2.515584, dtype=xp.float32, device=device),
                xp.full(shape, 303.5, dtype=xp.float32, device=device),
                xp.full(shape, -2.4821587, dtype=xp.float32, device=device),
                xp.full(shape, 282.5625, dtype=xp.float32, device=device),
                xp.full(shape, -2.4511144, dtype=xp.float32, device=device),
                xp.full(shape, 264.3125, dtype=xp.float32, device=device),
                xp.full(shape, -2.4221177, dtype=xp.float32, device=device),
                xp.full(shape, 241.04688, dtype=xp.float32, device=device),
                xp.full(shape, -2.3821015, dtype=xp.float32, device=device),
                xp.full(shape, 215.67188, dtype=xp.float32, device=device),
                xp.full(shape, -2.3337934, dtype=xp.float32, device=device),
                xp.full(shape, 195.125, dtype=xp.float32, device=device),
                xp.full(shape, -2.290313, dtype=xp.float32, device=device),
                xp.full(shape, 178.14063, dtype=xp.float32, device=device),
                xp.full(shape, -2.250763, dtype=xp.float32, device=device),
                xp.full(shape, 163.89063, dtype=xp.float32, device=device),
                xp.full(shape, -2.214554, dtype=xp.float32, device=device),
                xp.full(shape, 151.75, dtype=xp.float32, device=device),
                xp.full(shape, -2.1811287, dtype=xp.float32, device=device),
                xp.full(shape, 141.28125, dtype=xp.float32, device=device),
                xp.full(shape, -2.1500845, dtype=xp.float32, device=device),
                xp.full(shape, 132.15625, dtype=xp.float32, device=device),
                xp.full(shape, -2.1210878, dtype=xp.float32, device=device),
                xp.full(shape, 120.52344, dtype=xp.float32, device=device),
                xp.full(shape, -2.0810716, dtype=xp.float32, device=device),
                xp.full(shape, 107.83594, dtype=xp.float32, device=device),
                xp.full(shape, -2.0327635, dtype=xp.float32, device=device),
                xp.full(shape, 97.5625, dtype=xp.float32, device=device),
                xp.full(shape, -1.989283, dtype=xp.float32, device=device),
                xp.full(shape, 89.07031, dtype=xp.float32, device=device),
                xp.full(shape, -1.949733, dtype=xp.float32, device=device),
                xp.full(shape, 81.94531, dtype=xp.float32, device=device),
                xp.full(shape, -1.9135242, dtype=xp.float32, device=device),
                xp.full(shape, 75.875, dtype=xp.float32, device=device),
                xp.full(shape, -1.8800987, dtype=xp.float32, device=device),
                xp.full(shape, 70.640625, dtype=xp.float32, device=device),
                xp.full(shape, -1.8490546, dtype=xp.float32, device=device),
                xp.full(shape, 66.078125, dtype=xp.float32, device=device),
                xp.full(shape, -1.8200577, dtype=xp.float32, device=device),
                xp.full(shape, 60.26172, dtype=xp.float32, device=device),
                xp.full(shape, -1.7800415, dtype=xp.float32, device=device),
                xp.full(shape, 53.91797, dtype=xp.float32, device=device),
                xp.full(shape, -1.7317336, dtype=xp.float32, device=device),
                xp.full(shape, 48.78125, dtype=xp.float32, device=device),
                xp.full(shape, -1.6882529, dtype=xp.float32, device=device),
                xp.full(shape, 44.535156, dtype=xp.float32, device=device),
                xp.full(shape, -1.648703, dtype=xp.float32, device=device),
                xp.full(shape, 40.972656, dtype=xp.float32, device=device),
                xp.full(shape, -1.6124941, dtype=xp.float32, device=device),
                xp.full(shape, 37.9375, dtype=xp.float32, device=device),
                xp.full(shape, -1.5790687, dtype=xp.float32, device=device),
                xp.full(shape, 35.320313, dtype=xp.float32, device=device),
                xp.full(shape, -1.5480245, dtype=xp.float32, device=device),
                xp.full(shape, 33.039063, dtype=xp.float32, device=device),
                xp.full(shape, -1.5190277, dtype=xp.float32, device=device),
                xp.full(shape, 30.13086, dtype=xp.float32, device=device),
                xp.full(shape, -1.4790115, dtype=xp.float32, device=device),
                xp.full(shape, 26.958984, dtype=xp.float32, device=device),
                xp.full(shape, -1.4307035, dtype=xp.float32, device=device),
                xp.full(shape, 24.390625, dtype=xp.float32, device=device),
                xp.full(shape, -1.3872229, dtype=xp.float32, device=device),
                xp.full(shape, 22.267578, dtype=xp.float32, device=device),
                xp.full(shape, -1.3476729, dtype=xp.float32, device=device),
                xp.full(shape, 20.486328, dtype=xp.float32, device=device),
                xp.full(shape, -1.3114641, dtype=xp.float32, device=device),
                xp.full(shape, 18.96875, dtype=xp.float32, device=device),
                xp.full(shape, -1.2780387, dtype=xp.float32, device=device),
                xp.full(shape, 17.660156, dtype=xp.float32, device=device),
                xp.full(shape, -1.2469945, dtype=xp.float32, device=device),
                xp.full(shape, 16.519531, dtype=xp.float32, device=device),
                xp.full(shape, -1.2179977, dtype=xp.float32, device=device),
                xp.full(shape, 15.06543, dtype=xp.float32, device=device),
                xp.full(shape, -1.1779815, dtype=xp.float32, device=device),
                xp.full(shape, 13.479492, dtype=xp.float32, device=device),
                xp.full(shape, -1.1296735, dtype=xp.float32, device=device),
                xp.full(shape, 12.1953125, dtype=xp.float32, device=device),
                xp.full(shape, -1.086193, dtype=xp.float32, device=device),
                xp.full(shape, 11.133789, dtype=xp.float32, device=device),
                xp.full(shape, -1.046643, dtype=xp.float32, device=device),
                xp.full(shape, 10.243164, dtype=xp.float32, device=device),
                xp.full(shape, -1.0104342, dtype=xp.float32, device=device),
                xp.full(shape, 9.484375, dtype=xp.float32, device=device),
                xp.full(shape, -0.9770087, dtype=xp.float32, device=device),
                xp.full(shape, 8.830078, dtype=xp.float32, device=device),
                xp.full(shape, -0.9459646, dtype=xp.float32, device=device),
                xp.full(shape, 8.259766, dtype=xp.float32, device=device),
                xp.full(shape, -0.91696775, dtype=xp.float32, device=device),
                xp.full(shape, 7.532715, dtype=xp.float32, device=device),
                xp.full(shape, -0.8769515, dtype=xp.float32, device=device),
                xp.full(shape, 6.739746, dtype=xp.float32, device=device),
                xp.full(shape, -0.82864356, dtype=xp.float32, device=device),
                xp.full(shape, 6.0976563, dtype=xp.float32, device=device),
                xp.full(shape, -0.7851629, dtype=xp.float32, device=device),
                xp.full(shape, 5.5668945, dtype=xp.float32, device=device),
                xp.full(shape, -0.745613, dtype=xp.float32, device=device),
                xp.full(shape, 5.121582, dtype=xp.float32, device=device),
                xp.full(shape, -0.7094041, dtype=xp.float32, device=device),
                xp.full(shape, 4.7421875, dtype=xp.float32, device=device),
                xp.full(shape, -0.6759787, dtype=xp.float32, device=device),
                xp.full(shape, 4.415039, dtype=xp.float32, device=device),
                xp.full(shape, -0.64493454, dtype=xp.float32, device=device),
                xp.full(shape, 4.129883, dtype=xp.float32, device=device),
                xp.full(shape, -0.61593777, dtype=xp.float32, device=device),
                xp.full(shape, 3.7663574, dtype=xp.float32, device=device),
                xp.full(shape, -0.57592154, dtype=xp.float32, device=device),
                xp.full(shape, 3.369873, dtype=xp.float32, device=device),
                xp.full(shape, -0.5276135, dtype=xp.float32, device=device),
                xp.full(shape, 3.0488281, dtype=xp.float32, device=device),
                xp.full(shape, -0.48413295, dtype=xp.float32, device=device),
                xp.full(shape, 2.7834473, dtype=xp.float32, device=device),
                xp.full(shape, -0.444583, dtype=xp.float32, device=device),
                xp.full(shape, 2.560791, dtype=xp.float32, device=device),
                xp.full(shape, -0.40837413, dtype=xp.float32, device=device),
                xp.full(shape, 2.3710938, dtype=xp.float32, device=device),
                xp.full(shape, -0.37494874, dtype=xp.float32, device=device),
                xp.full(shape, 2.2075195, dtype=xp.float32, device=device),
                xp.full(shape, -0.34390455, dtype=xp.float32, device=device),
                xp.full(shape, 2.0649414, dtype=xp.float32, device=device),
                xp.full(shape, -0.31490773, dtype=xp.float32, device=device),
                xp.full(shape, 1.8831787, dtype=xp.float32, device=device),
                xp.full(shape, -0.27489153, dtype=xp.float32, device=device),
                xp.full(shape, 1.6849365, dtype=xp.float32, device=device),
                xp.full(shape, -0.22658354, dtype=xp.float32, device=device),
                xp.full(shape, 1.5244141, dtype=xp.float32, device=device),
                xp.full(shape, -0.18310295, dtype=xp.float32, device=device),
                xp.full(shape, 1.3917236, dtype=xp.float32, device=device),
                xp.full(shape, -0.143553, dtype=xp.float32, device=device),
                xp.full(shape, 1.2803955, dtype=xp.float32, device=device),
                xp.full(shape, -0.10734414, dtype=xp.float32, device=device),
                xp.full(shape, 1.1855469, dtype=xp.float32, device=device),
                xp.full(shape, -0.07391873, dtype=xp.float32, device=device),
                xp.full(shape, 1.1037598, dtype=xp.float32, device=device),
                xp.full(shape, -0.04287456, dtype=xp.float32, device=device),
                xp.full(shape, 1.0324707, dtype=xp.float32, device=device),
                xp.full(shape, -0.013877737, dtype=xp.float32, device=device),
                xp.full(shape, 0.94158936, dtype=xp.float32, device=device),
                xp.full(shape, 0.026138462, dtype=xp.float32, device=device),
                xp.full(shape, 0.84246826, dtype=xp.float32, device=device),
                xp.full(shape, 0.074446455, dtype=xp.float32, device=device),
                xp.full(shape, 0.76220703, dtype=xp.float32, device=device),
                xp.full(shape, 0.117927045, dtype=xp.float32, device=device),
                xp.full(shape, 0.6958618, dtype=xp.float32, device=device),
                xp.full(shape, 0.15747699, dtype=xp.float32, device=device),
                xp.full(shape, 0.64019775, dtype=xp.float32, device=device),
                xp.full(shape, 0.19368586, dtype=xp.float32, device=device),
                xp.full(shape, 0.59277344, dtype=xp.float32, device=device),
                xp.full(shape, 0.22711127, dtype=xp.float32, device=device),
                xp.full(shape, 0.5518799, dtype=xp.float32, device=device),
                xp.full(shape, 0.25815544, dtype=xp.float32, device=device),
                xp.full(shape, 0.51623535, dtype=xp.float32, device=device),
                xp.full(shape, 0.28715226, dtype=xp.float32, device=device),
                xp.full(shape, 0.47079468, dtype=xp.float32, device=device),
                xp.full(shape, 0.32716846, dtype=xp.float32, device=device),
                xp.full(shape, 0.42123413, dtype=xp.float32, device=device),
                xp.full(shape, 0.37547645, dtype=xp.float32, device=device),
                xp.full(shape, 0.38110352, dtype=xp.float32, device=device),
                xp.full(shape, 0.41895705, dtype=xp.float32, device=device),
                xp.full(shape, 0.3479309, dtype=xp.float32, device=device),
                xp.full(shape, 0.458507, dtype=xp.float32, device=device),
                xp.full(shape, 0.32009888, dtype=xp.float32, device=device),
                xp.full(shape, 0.49471584, dtype=xp.float32, device=device),
                xp.full(shape, 0.29638672, dtype=xp.float32, device=device),
                xp.full(shape, 0.52814126, dtype=xp.float32, device=device),
                xp.full(shape, 0.27593994, dtype=xp.float32, device=device),
                xp.full(shape, 0.55918545, dtype=xp.float32, device=device),
                xp.full(shape, 0.25811768, dtype=xp.float32, device=device),
                xp.full(shape, 0.5881823, dtype=xp.float32, device=device),
                xp.full(shape, 0.23539734, dtype=xp.float32, device=device),
                xp.full(shape, 0.62819844, dtype=xp.float32, device=device),
                xp.full(shape, 0.21061707, dtype=xp.float32, device=device),
                xp.full(shape, 0.67650646, dtype=xp.float32, device=device),
                xp.full(shape, 0.19055176, dtype=xp.float32, device=device),
                xp.full(shape, 0.71998703, dtype=xp.float32, device=device),
                xp.full(shape, 0.17396545, dtype=xp.float32, device=device),
                xp.full(shape, 0.759537, dtype=xp.float32, device=device),
                xp.full(shape, 0.16004944, dtype=xp.float32, device=device),
                xp.full(shape, 0.79574585, dtype=xp.float32, device=device),
                xp.full(shape, 0.14819336, dtype=xp.float32, device=device),
                xp.full(shape, 0.82917124, dtype=xp.float32, device=device),
                xp.full(shape, 0.13796997, dtype=xp.float32, device=device),
                xp.full(shape, 0.8602154, dtype=xp.float32, device=device),
                xp.full(shape, 0.12905884, dtype=xp.float32, device=device),
                xp.full(shape, 0.88921225, dtype=xp.float32, device=device),
                xp.full(shape, 0.11769867, dtype=xp.float32, device=device),
                xp.full(shape, 0.9292284, dtype=xp.float32, device=device),
                xp.full(shape, 0.10530853, dtype=xp.float32, device=device),
                xp.full(shape, 0.97753644, dtype=xp.float32, device=device),
                xp.full(shape, 0.09527588, dtype=xp.float32, device=device),
                xp.full(shape, 1.0210171, dtype=xp.float32, device=device),
                xp.full(shape, 0.08698273, dtype=xp.float32, device=device),
                xp.full(shape, 1.060567, dtype=xp.float32, device=device),
                xp.full(shape, 0.08002472, dtype=xp.float32, device=device),
                xp.full(shape, 1.0967759, dtype=xp.float32, device=device),
                xp.full(shape, 0.07409668, dtype=xp.float32, device=device),
                xp.full(shape, 1.1302012, dtype=xp.float32, device=device),
                xp.full(shape, 0.068984985, dtype=xp.float32, device=device),
                xp.full(shape, 1.1612455, dtype=xp.float32, device=device),
                xp.full(shape, 0.06452942, dtype=xp.float32, device=device),
                xp.full(shape, 1.1902423, dtype=xp.float32, device=device),
                xp.full(shape, 0.058849335, dtype=xp.float32, device=device),
                xp.full(shape, 1.2302585, dtype=xp.float32, device=device),
                xp.full(shape, 0.052654266, dtype=xp.float32, device=device),
                xp.full(shape, 1.2785665, dtype=xp.float32, device=device),
                xp.full(shape, 0.04763794, dtype=xp.float32, device=device),
                xp.full(shape, 1.322047, dtype=xp.float32, device=device),
                xp.full(shape, 0.043491364, dtype=xp.float32, device=device),
                xp.full(shape, 1.361597, dtype=xp.float32, device=device),
                xp.full(shape, 0.04001236, dtype=xp.float32, device=device),
                xp.full(shape, 1.3978058, dtype=xp.float32, device=device),
                xp.full(shape, 0.03704834, dtype=xp.float32, device=device),
                xp.full(shape, 1.4312313, dtype=xp.float32, device=device),
                xp.full(shape, 0.034492493, dtype=xp.float32, device=device),
                xp.full(shape, 1.4622754, dtype=xp.float32, device=device),
                xp.full(shape, 0.03226471, dtype=xp.float32, device=device),
                xp.full(shape, 1.4912722, dtype=xp.float32, device=device),
                xp.full(shape, 0.029424667, dtype=xp.float32, device=device),
                xp.full(shape, 1.5312884, dtype=xp.float32, device=device),
                xp.full(shape, 0.026327133, dtype=xp.float32, device=device),
                xp.full(shape, 1.5795964, dtype=xp.float32, device=device),
                xp.full(shape, 0.02381897, dtype=xp.float32, device=device),
                xp.full(shape, 1.623077, dtype=xp.float32, device=device),
                xp.full(shape, 0.021745682, dtype=xp.float32, device=device),
                xp.full(shape, 1.662627, dtype=xp.float32, device=device),
                xp.full(shape, 0.02000618, dtype=xp.float32, device=device),
                xp.full(shape, 1.6988358, dtype=xp.float32, device=device),
                xp.full(shape, 0.01852417, dtype=xp.float32, device=device),
                xp.full(shape, 1.7322613, dtype=xp.float32, device=device),
                xp.full(shape, 0.017246246, dtype=xp.float32, device=device),
                xp.full(shape, 1.7633054, dtype=xp.float32, device=device),
                xp.full(shape, 0.016132355, dtype=xp.float32, device=device),
                xp.full(shape, 1.7923023, dtype=xp.float32, device=device),
                xp.full(shape, 0.014712334, dtype=xp.float32, device=device),
                xp.full(shape, 1.8323184, dtype=xp.float32, device=device),
                xp.full(shape, 0.013163567, dtype=xp.float32, device=device),
                xp.full(shape, 1.8806264, dtype=xp.float32, device=device),
                xp.full(shape, 0.011909485, dtype=xp.float32, device=device),
                xp.full(shape, 1.9241071, dtype=xp.float32, device=device),
                xp.full(shape, 0.010872841, dtype=xp.float32, device=device),
                xp.full(shape, 1.963657, dtype=xp.float32, device=device),
                xp.full(shape, 0.01000309, dtype=xp.float32, device=device),
                xp.full(shape, 1.9998658, dtype=xp.float32, device=device),
                xp.full(shape, 0.009262085, dtype=xp.float32, device=device),
                xp.full(shape, 2.0332913, dtype=xp.float32, device=device),
                xp.full(shape, 0.008623123, dtype=xp.float32, device=device),
                xp.full(shape, 2.0643353, dtype=xp.float32, device=device),
                xp.full(shape, 0.008066177, dtype=xp.float32, device=device),
                xp.full(shape, 2.093332, dtype=xp.float32, device=device),
                xp.full(shape, 0.007356167, dtype=xp.float32, device=device),
                xp.full(shape, 2.1333485, dtype=xp.float32, device=device),
                xp.full(shape, 0.0065817833, dtype=xp.float32, device=device),
                xp.full(shape, 2.1816564, dtype=xp.float32, device=device),
                xp.full(shape, 0.0059547424, dtype=xp.float32, device=device),
                xp.full(shape, 2.225137, dtype=xp.float32, device=device),
                xp.full(shape, 0.0054364204, dtype=xp.float32, device=device),
                xp.full(shape, 2.264687, dtype=xp.float32, device=device),
                xp.full(shape, 0.005001545, dtype=xp.float32, device=device),
                xp.full(shape, 2.300896, dtype=xp.float32, device=device),
                xp.full(shape, 0.0046310425, dtype=xp.float32, device=device),
                xp.full(shape, 2.3343213, dtype=xp.float32, device=device),
                xp.full(shape, 0.0043115616, dtype=xp.float32, device=device),
                xp.full(shape, 2.3653655, dtype=xp.float32, device=device),
                xp.full(shape, 0.0040330887, dtype=xp.float32, device=device),
                xp.full(shape, 2.3943622, dtype=xp.float32, device=device),
                xp.full(shape, 0.0036780834, dtype=xp.float32, device=device),
                xp.full(shape, 2.4343784, dtype=xp.float32, device=device),
                xp.full(shape, 0.0032908916, dtype=xp.float32, device=device),
                xp.full(shape, 2.4826865, dtype=xp.float32, device=device),
                xp.full(shape, 0.0029773712, dtype=xp.float32, device=device),
                xp.full(shape, 2.526167, dtype=xp.float32, device=device),
                xp.full(shape, 0.0027182102, dtype=xp.float32, device=device),
                xp.full(shape, 2.565717, dtype=xp.float32, device=device),
                xp.full(shape, 0.0025007725, dtype=xp.float32, device=device),
                xp.full(shape, 2.6019258, dtype=xp.float32, device=device),
                xp.full(shape, 0.0023155212, dtype=xp.float32, device=device),
                xp.full(shape, 2.6353512, dtype=xp.float32, device=device),
                xp.full(shape, 0.0021557808, dtype=xp.float32, device=device),
                xp.full(shape, 2.6663954, dtype=xp.float32, device=device),
                xp.full(shape, 0.0020165443, dtype=xp.float32, device=device),
                xp.full(shape, 2.6953921, dtype=xp.float32, device=device),
                xp.full(shape, 0.0018390417, dtype=xp.float32, device=device),
                xp.full(shape, 2.7354083, dtype=xp.float32, device=device),
                xp.full(shape, 0.0016454458, dtype=xp.float32, device=device),
                xp.full(shape, 2.7837164, dtype=xp.float32, device=device),
                xp.full(shape, 0.0014886856, dtype=xp.float32, device=device),
                xp.full(shape, 2.827197, dtype=xp.float32, device=device),
                xp.full(shape, 0.0013591051, dtype=xp.float32, device=device),
                xp.full(shape, 2.866747, dtype=xp.float32, device=device),
                xp.full(shape, 0.0012503862, dtype=xp.float32, device=device),
                xp.full(shape, 2.9029558, dtype=xp.float32, device=device),
                xp.full(shape, 0.0011577606, dtype=xp.float32, device=device),
                xp.full(shape, 2.9363813, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010778904, dtype=xp.float32, device=device),
                xp.full(shape, 2.9674253, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010082722, dtype=xp.float32, device=device),
                xp.full(shape, 2.9964223, dtype=xp.float32, device=device),
                xp.full(shape, 0.00091952085, dtype=xp.float32, device=device),
                xp.full(shape, 3.0364385, dtype=xp.float32, device=device),
                xp.full(shape, 0.0008227229, dtype=xp.float32, device=device),
                xp.full(shape, 3.0847464, dtype=xp.float32, device=device),
                xp.full(shape, 0.0007443428, dtype=xp.float32, device=device),
                xp.full(shape, 3.128227, dtype=xp.float32, device=device),
                xp.full(shape, 0.00067955256, dtype=xp.float32, device=device),
                xp.full(shape, 3.167777, dtype=xp.float32, device=device),
                xp.full(shape, 0.0006251931, dtype=xp.float32, device=device),
                xp.full(shape, 3.203986, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005788803, dtype=xp.float32, device=device),
                xp.full(shape, 3.2374113, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005389452, dtype=xp.float32, device=device),
                xp.full(shape, 3.2684555, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005041361, dtype=xp.float32, device=device),
                xp.full(shape, 3.2974522, dtype=xp.float32, device=device),
                xp.full(shape, 0.00045976043, dtype=xp.float32, device=device),
                xp.full(shape, 3.3374684, dtype=xp.float32, device=device),
                xp.full(shape, 0.00041136146, dtype=xp.float32, device=device),
                xp.full(shape, 3.3857765, dtype=xp.float32, device=device),
                xp.full(shape, 0.0003721714, dtype=xp.float32, device=device),
                xp.full(shape, 3.429257, dtype=xp.float32, device=device),
                xp.full(shape, 0.00033977628, dtype=xp.float32, device=device),
                xp.full(shape, 3.468807, dtype=xp.float32, device=device),
                xp.full(shape, 0.00031259656, dtype=xp.float32, device=device),
                xp.full(shape, 3.5050159, dtype=xp.float32, device=device),
                xp.full(shape, 0.00028944016, dtype=xp.float32, device=device),
                xp.full(shape, 3.5384412, dtype=xp.float32, device=device),
                xp.full(shape, 0.0002694726, dtype=xp.float32, device=device),
                xp.full(shape, 3.5694854, dtype=xp.float32, device=device),
                xp.full(shape, 0.00025206804, dtype=xp.float32, device=device),
                xp.full(shape, 3.5984821, dtype=xp.float32, device=device),
                xp.full(shape, 0.00022988021, dtype=xp.float32, device=device),
                xp.full(shape, 3.6384983, dtype=xp.float32, device=device),
                xp.full(shape, 0.00020568073, dtype=xp.float32, device=device),
                xp.full(shape, 3.6868064, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001860857, dtype=xp.float32, device=device),
                xp.full(shape, 3.730287, dtype=xp.float32, device=device),
                xp.full(shape, 0.00016988814, dtype=xp.float32, device=device),
                xp.full(shape, 3.769837, dtype=xp.float32, device=device),
                xp.full(shape, 0.00015629828, dtype=xp.float32, device=device),
                xp.full(shape, 3.8060458, dtype=xp.float32, device=device),
                xp.full(shape, 0.00014472008, dtype=xp.float32, device=device),
                xp.full(shape, 3.8394713, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001347363, dtype=xp.float32, device=device),
                xp.full(shape, 3.8705153, dtype=xp.float32, device=device),
                xp.full(shape, 0.00012603402, dtype=xp.float32, device=device),
                xp.full(shape, 3.8995123, dtype=xp.float32, device=device),
                xp.full(shape, 0.00011494011, dtype=xp.float32, device=device),
                xp.full(shape, 3.9395285, dtype=xp.float32, device=device),
                xp.full(shape, 0.000102840364, dtype=xp.float32, device=device),
                xp.full(shape, 3.9878364, dtype=xp.float32, device=device),
                xp.full(shape, 9.304285e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.0313168, dtype=xp.float32, device=device),
                xp.full(shape, 8.494407e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.070867, dtype=xp.float32, device=device),
                xp.full(shape, 7.814914e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.1070757, dtype=xp.float32, device=device),
                xp.full(shape, 7.236004e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.140501, dtype=xp.float32, device=device),
                xp.full(shape, 6.736815e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.1715455, dtype=xp.float32, device=device),
                xp.full(shape, 6.301701e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.200542, dtype=xp.float32, device=device),
                xp.full(shape, 5.7470053e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.2405586, dtype=xp.float32, device=device),
                xp.full(shape, 5.1420182e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.2888665, dtype=xp.float32, device=device),
                xp.full(shape, 4.6521425e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.332347, dtype=xp.float32, device=device),
                xp.full(shape, 4.2472035e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.3718967, dtype=xp.float32, device=device),
                xp.full(shape, 3.907457e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.408106, dtype=xp.float32, device=device),
                xp.full(shape, 3.618002e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.441531, dtype=xp.float32, device=device),
                xp.full(shape, 3.3684075e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.472575, dtype=xp.float32, device=device),
                xp.full(shape, 3.1508505e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.501572, dtype=xp.float32, device=device),
                xp.full(shape, 2.8735027e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.5415883, dtype=xp.float32, device=device),
                xp.full(shape, 2.5710091e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.589896, dtype=xp.float32, device=device),
                xp.full(shape, 2.3260713e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.633377, dtype=xp.float32, device=device),
                xp.full(shape, 2.1236017e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.672927, dtype=xp.float32, device=device),
                xp.full(shape, 1.9537285e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.709136, dtype=xp.float32, device=device),
                xp.full(shape, 1.809001e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.7425613, dtype=xp.float32, device=device),
                xp.full(shape, 1.6842037e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.7736053, dtype=xp.float32, device=device),
                xp.full(shape, 1.5754253e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.8026023, dtype=xp.float32, device=device),
                xp.full(shape, 1.4367513e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.8426185, dtype=xp.float32, device=device),
                xp.full(shape, 1.28550455e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.8909264, dtype=xp.float32, device=device),
                xp.full(shape, 1.1630356e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.9344068, dtype=xp.float32, device=device),
                xp.full(shape, 1.0618009e-5, dtype=xp.float32, device=device),
                xp.full(shape, 4.973957, dtype=xp.float32, device=device),
                xp.full(shape, 9.7686425e-6, dtype=xp.float32, device=device),
                xp.full(shape, 5.0101657, dtype=xp.float32, device=device),
                xp.full(shape, 9.045005e-6, dtype=xp.float32, device=device),
                xp.full(shape, 5.043591, dtype=xp.float32, device=device),
                xp.full(shape, 8.421019e-6, dtype=xp.float32, device=device),
                xp.full(shape, 5.0746355, dtype=xp.float32, device=device),
                xp.full(shape, 7.877126e-6, dtype=xp.float32, device=device),
                xp.full(shape, 5.103632, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def log10p1_small[Shape: tuple[int, ...], Device: utils.Device](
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
    out = (res) * (xp.full(shape, 0.4342945, dtype=xp.float32, device=device))
    return out
    return out


def log10p1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded base-10 biased logarithm function for binary16 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = log10p1_impl(xp, shape, device, x)
    return out


def log10p1_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                lambda shape, v: log10p1_small(xp, shape, device, v),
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
                    (u) == (xp.full(shape, 3147890688, dtype=xp.uint32, device=device)),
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
                        shape, -0.002138, dtype=utils._float16(xp), device=device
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
                    (u) == (xp.full(shape, 3107684352, dtype=xp.uint32, device=device)),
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
                        shape, -7.766e-5, dtype=utils._float16(xp), device=device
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
                    (u) == (xp.full(shape, 1009221632, dtype=xp.uint32, device=device)),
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
                        shape, 0.004417, dtype=utils._float16(xp), device=device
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
                    (u) == (xp.full(shape, 963641344, dtype=xp.uint32, device=device)),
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
                        shape, 9.936e-5, dtype=utils._float16(xp), device=device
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
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: utils._cast_bool(
                xp, (u) == (xp.full(shape, 1091567616, dtype=xp.uint32, device=device))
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
                lambda shape: xp.full(
                    shape, 1.0, dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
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
        cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: utils._cast_bool(
                xp, (u) == (xp.full(shape, 1120272384, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond_0_1_2_3_4):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(
                    shape, 2.0, dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
        cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: utils._cast_bool(
                xp, (u) == (xp.full(shape, 1148829696, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond_0_1_2_3_4_5):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(
                    shape, 3.0, dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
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
            lambda shape, z: log10p1_small(xp, shape, device, z),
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
    print("not all control flow returned in cr_log10p1f16\n", end="")
    raise RuntimeError()
