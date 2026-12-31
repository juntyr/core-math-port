# Correctly-rounded base-2 biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log2p1/log2p1f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log2p1"]

import typing

import numpy

from .. import _utils

R: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[224], typing.Literal[2]], numpy.dtype[numpy.float32]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float32(1928.375), numpy.float32(-10.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1725.375), numpy.float32(-10.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1561.0), numpy.float32(-10.608254)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1425.125), numpy.float32(-10.476872)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1311.125), numpy.float32(-10.356589)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1214.0), numpy.float32(-10.245553)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1130.25), numpy.float32(-10.1424265)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1057.25), numpy.float32(-10.046101)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(964.1875), numpy.float32(-9.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(862.6875), numpy.float32(-9.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(780.5), numpy.float32(-9.608254)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(712.5625), numpy.float32(-9.476872)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(655.5625), numpy.float32(-9.356589)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(607.0), numpy.float32(-9.245553)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(565.125), numpy.float32(-9.1424265)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(528.625), numpy.float32(-9.046101)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(482.09375), numpy.float32(-8.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(431.34375), numpy.float32(-8.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(390.25), numpy.float32(-8.608254)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(356.28125), numpy.float32(-8.476872)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(327.78125), numpy.float32(-8.356589)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(303.5), numpy.float32(-8.245553)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(282.5625), numpy.float32(-8.1424265)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(264.3125), numpy.float32(-8.046101)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(241.04688), numpy.float32(-7.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(215.67188), numpy.float32(-7.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(195.125), numpy.float32(-7.608255)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(178.14063), numpy.float32(-7.476873)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(163.89063), numpy.float32(-7.3565893)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(151.75), numpy.float32(-7.2455525)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(141.28125), numpy.float32(-7.142426)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(132.15625), numpy.float32(-7.0461006)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(120.52344), numpy.float32(-6.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(107.83594), numpy.float32(-6.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(97.5625), numpy.float32(-6.608255)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(89.07031), numpy.float32(-6.476873)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(81.94531), numpy.float32(-6.3565893)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(75.875), numpy.float32(-6.2455525)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(70.640625), numpy.float32(-6.142426)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(66.078125), numpy.float32(-6.0461006)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(60.26172), numpy.float32(-5.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(53.91797), numpy.float32(-5.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(48.78125), numpy.float32(-5.608255)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(44.535156), numpy.float32(-5.476873)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(40.972656), numpy.float32(-5.3565893)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(37.9375), numpy.float32(-5.2455525)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(35.320313), numpy.float32(-5.142426)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(33.039063), numpy.float32(-5.0461006)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(30.13086), numpy.float32(-4.91317)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(26.958984), numpy.float32(-4.752694)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(24.390625), numpy.float32(-4.608255)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(22.267578), numpy.float32(-4.476873)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(20.486328), numpy.float32(-4.3565893)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(18.96875), numpy.float32(-4.2455525)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(17.660156), numpy.float32(-4.142426)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(16.519531), numpy.float32(-4.0461006)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(15.06543), numpy.float32(-3.9131699)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(13.479492), numpy.float32(-3.7526941)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(12.1953125), numpy.float32(-3.608255)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(11.133789), numpy.float32(-3.4768727)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(10.243164), numpy.float32(-3.3565896)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(9.484375), numpy.float32(-3.2455528)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(8.830078), numpy.float32(-3.1424263)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(8.259766), numpy.float32(-3.0461009)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(7.532715), numpy.float32(-2.9131699)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(6.739746), numpy.float32(-2.7526941)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(6.0976563), numpy.float32(-2.608255)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(5.5668945), numpy.float32(-2.4768727)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(5.121582), numpy.float32(-2.3565896)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(4.7421875), numpy.float32(-2.2455528)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(4.415039), numpy.float32(-2.1424263)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(4.129883), numpy.float32(-2.0461009)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.7663574), numpy.float32(-1.9131699)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.369873), numpy.float32(-1.7526942)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.0488281), numpy.float32(-1.6082548)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.7834473), numpy.float32(-1.4768728)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.560791), numpy.float32(-1.3565896)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.3710938), numpy.float32(-1.2455527)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.2075195), numpy.float32(-1.1424263)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.0649414), numpy.float32(-1.0461009)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.8831787), numpy.float32(-0.9131699)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.6849365), numpy.float32(-0.75269425)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.5244141), numpy.float32(-0.60825485)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.3917236), numpy.float32(-0.47687274)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.2803955), numpy.float32(-0.35658953)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.1855469), numpy.float32(-0.2455527)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.1037598), numpy.float32(-0.14242621)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.0324707), numpy.float32(-0.046100847)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.94158936), numpy.float32(0.08683009)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.84246826), numpy.float32(0.24730575)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.76220703), numpy.float32(0.39174518)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.6958618), numpy.float32(0.52312726)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.64019775), numpy.float32(0.6434105)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.59277344), numpy.float32(0.7544473)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.5518799), numpy.float32(0.8575738)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.51623535), numpy.float32(0.95389915)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.47079468), numpy.float32(1.0868301)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.42123413), numpy.float32(1.2473056)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.38110352), numpy.float32(1.3917451)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.3479309), numpy.float32(1.5231272)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.32009888), numpy.float32(1.6434104)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.29638672), numpy.float32(1.7544473)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.27593994), numpy.float32(1.8575737)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.25811768), numpy.float32(1.9538991)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.23539734), numpy.float32(2.0868301)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.21061707), numpy.float32(2.2473059)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.19055176), numpy.float32(2.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.17396545), numpy.float32(2.5231273)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.16004944), numpy.float32(2.6434104)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.14819336), numpy.float32(2.7544472)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.13796997), numpy.float32(2.8575737)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.12905884), numpy.float32(2.9538991)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.11769867), numpy.float32(3.0868301)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.10530853), numpy.float32(3.2473059)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.09527588), numpy.float32(3.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.08698273), numpy.float32(3.5231273)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.08002472), numpy.float32(3.6434104)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.07409668), numpy.float32(3.7544472)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.068984985), numpy.float32(3.8575737)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.06452942), numpy.float32(3.9538991)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.058849335), numpy.float32(4.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.052654266), numpy.float32(4.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.04763794), numpy.float32(4.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.043491364), numpy.float32(4.523127)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.04001236), numpy.float32(4.6434107)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.03704834), numpy.float32(4.7544475)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.034492493), numpy.float32(4.857574)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.03226471), numpy.float32(4.9538994)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.029424667), numpy.float32(5.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.026327133), numpy.float32(5.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.02381897), numpy.float32(5.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.021745682), numpy.float32(5.523127)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.02000618), numpy.float32(5.6434107)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.01852417), numpy.float32(5.7544475)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.017246246), numpy.float32(5.857574)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.016132355), numpy.float32(5.9538994)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.014712334), numpy.float32(6.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.013163567), numpy.float32(6.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.011909485), numpy.float32(6.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.010872841), numpy.float32(6.523127)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.01000309), numpy.float32(6.6434107)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.009262085), numpy.float32(6.7544475)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.008623123), numpy.float32(6.857574)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.008066177), numpy.float32(6.9538994)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.007356167), numpy.float32(7.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0065817833), numpy.float32(7.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0059547424), numpy.float32(7.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0054364204), numpy.float32(7.523127)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.005001545), numpy.float32(7.6434107)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0046310425), numpy.float32(7.7544475)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0043115616), numpy.float32(7.857574)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0040330887), numpy.float32(7.9538994)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0036780834), numpy.float32(8.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0032908916), numpy.float32(8.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0029773712), numpy.float32(8.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0027182102), numpy.float32(8.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0025007725), numpy.float32(8.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0023155212), numpy.float32(8.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0021557808), numpy.float32(8.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0020165443), numpy.float32(8.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0018390417), numpy.float32(9.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0016454458), numpy.float32(9.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0014886856), numpy.float32(9.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0013591051), numpy.float32(9.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0012503862), numpy.float32(9.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0011577606), numpy.float32(9.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0010778904), numpy.float32(9.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0010082722), numpy.float32(9.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00091952085), numpy.float32(10.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0008227229), numpy.float32(10.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0007443428), numpy.float32(10.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00067955256), numpy.float32(10.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0006251931), numpy.float32(10.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0005788803), numpy.float32(10.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0005389452), numpy.float32(10.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0005041361), numpy.float32(10.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00045976043), numpy.float32(11.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00041136146), numpy.float32(11.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0003721714), numpy.float32(11.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00033977628), numpy.float32(11.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00031259656), numpy.float32(11.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00028944016), numpy.float32(11.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0002694726), numpy.float32(11.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00025206804), numpy.float32(11.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00022988021), numpy.float32(12.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00020568073), numpy.float32(12.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0001860857), numpy.float32(12.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00016988814), numpy.float32(12.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00015629828), numpy.float32(12.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00014472008), numpy.float32(12.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.0001347363), numpy.float32(12.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00012603402), numpy.float32(12.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.00011494011), numpy.float32(13.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(0.000102840364), numpy.float32(13.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(9.304285e-5), numpy.float32(13.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(8.494407e-5), numpy.float32(13.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(7.814914e-5), numpy.float32(13.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(7.236004e-5), numpy.float32(13.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(6.736815e-5), numpy.float32(13.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(6.301701e-5), numpy.float32(13.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(5.7470053e-5), numpy.float32(14.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(5.1420182e-5), numpy.float32(14.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(4.6521425e-5), numpy.float32(14.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(4.2472035e-5), numpy.float32(14.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.907457e-5), numpy.float32(14.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.618002e-5), numpy.float32(14.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.3684075e-5), numpy.float32(14.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(3.1508505e-5), numpy.float32(14.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.8735027e-5), numpy.float32(15.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.5710091e-5), numpy.float32(15.247306)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.3260713e-5), numpy.float32(15.391746)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(2.1236017e-5), numpy.float32(15.523128)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.9537285e-5), numpy.float32(15.643411)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.809001e-5), numpy.float32(15.754447)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.6842037e-5), numpy.float32(15.8575735)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.5754253e-5), numpy.float32(15.953899)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.4367513e-5), numpy.float32(16.08683)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.28550455e-5), numpy.float32(16.247305)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.1630356e-5), numpy.float32(16.391745)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(1.0618009e-5), numpy.float32(16.523127)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(9.7686425e-6), numpy.float32(16.64341)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(9.045005e-6), numpy.float32(16.754448)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(8.421019e-6), numpy.float32(16.857574)],
            shape=(2,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [numpy.float32(7.877126e-6), numpy.float32(16.9539)],
            shape=(2,),
            dtype=numpy.float32,
        ),
    ],
    shape=(
        224,
        2,
    ),
    dtype=numpy.float32,
)


def log2p1_small(x: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3 = numpy.array(
        _utils.mul_add_float32(
            numpy.array(x),
            numpy.array(numpy.float32(-0.25)),
            numpy.array(numpy.float32(0.33333334)),
        )
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c2 = numpy.array(
        _utils.mul_add_float32(
            numpy.array(x), numpy.array(c3), numpy.array(numpy.float32(-0.5))
        )
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    res = numpy.array(
        _utils.mul_add_float32(numpy.array(x), numpy.array((x) * (c2)), numpy.array(x))
    )
    return numpy.array((res) * (numpy.float32(1.442695)))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log2p1(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded base-2 biased logarithm function for binary16 value."""
    return log2p1_vectorised(x)  # type: ignore[return-value]


def log2p1_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    v = numpy.array((x).astype(numpy.float32, casting="safe"))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    u = numpy.array((v).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    au = numpy.array((u) & (numpy.uint32(2147483647)))
    if (u) >= (numpy.uint32(3212836864)):
        if (u) == (numpy.uint32(3212836864)):
            return numpy.array(numpy.float16(-numpy.inf))

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    if ((au) >> (numpy.uint32(23))) == (numpy.uint32(255)):
        return numpy.array((x) + (x))

    if (au) < (numpy.uint32(1023410176)):
        res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        res = numpy.array(log2p1_small(v))
        if (u) == (numpy.uint32(3114188800)):
            return numpy.array(numpy.float16(-0.000437))

        if (u) == (numpy.uint32(3131088896)):
            return numpy.array(numpy.float16(-0.001769))

        if (u) == (numpy.uint32(3166298112)):
            return numpy.array(numpy.float16(-0.0331))

        if (u) == (numpy.uint32(3091349504)):
            return numpy.array(numpy.float16(-6.68e-5))

        if (u) == (numpy.uint32(949379072)):
            return numpy.array(numpy.float16(0.0001034))

        if (u) == (numpy.uint32(963166208)):
            return numpy.array(numpy.float16(0.0003202))

        if (u) == (numpy.uint32(1019207680)):
            return numpy.array(numpy.float16(0.03342))

        if (u) == (numpy.uint32(972431360)):
            return numpy.array(numpy.float16(0.000677))

        if (u) == (numpy.uint32(1006592000)):
            return numpy.array(numpy.float16(0.0112))

        return numpy.array(
            (
                ((x).astype(numpy.float32, casting="safe"))
                if ((au) == (numpy.uint32(0)))
                else (res)
            ).astype(numpy.float16, casting="unsafe")
        )

    v = numpy.array((v) + (numpy.float32(1.0)))
    u = numpy.array((v).view(numpy.uint32))
    if (((u) << (numpy.uint32(9))) == (numpy.uint32(0))) and (
        (u) >= (numpy.uint32(973078528))
    ):
        return numpy.array(
            (
                (((u) >> (numpy.uint32(23))).view(numpy.int32)) - (numpy.int32(127))
            ).astype(numpy.float16, casting="unsafe")
        )

    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((((v).view(numpy.uint32)) >> (numpy.uint32(20))).view(numpy.int32))
    i = numpy.array((i) - (numpy.int32(928)))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    z = numpy.array(
        _utils.mul_add_float32(
            numpy.array(
                ((R)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(v),
            numpy.array(numpy.float32(-1.0)),
        )
    )
    return numpy.array(
        (
            (((R)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            + (log2p1_small(z))
        ).astype(numpy.float16, casting="unsafe")
    )


log2p1_vectorised = numpy.vectorize(
    log2p1_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
