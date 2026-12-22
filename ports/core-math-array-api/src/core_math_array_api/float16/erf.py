# Correctly-rounded error function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/erf/erff16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def erf[Shape: tuple[int, ...], Device: utils.Device](
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded error function for binary16 value."""
    xp = utils.array_namespace(xf16)
    device = xf16.device
    out = erf_impl(xp, device, xf16)
    return out


def erf_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    xf16 = xp.asarray(xf16, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    C: utils.ShapedArray[
        tuple[typing.Literal[56], typing.Literal[8]], Device, utils.float64
    ]
    C = xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 0.4926134732179379, dtype=xp.float64, device=device),
                    xp.full((), 0.905793136775116, dtype=xp.float64, device=device),
                    xp.full((), -0.4245905328608717, dtype=xp.float64, device=device),
                    xp.full((), -0.16924650407296887, dtype=xp.float64, device=device),
                    xp.full((), 0.18119731439766232, dtype=xp.float64, device=device),
                    xp.full((), 0.016799455750244524, dtype=xp.float64, device=device),
                    xp.full((), -0.05092353101494468, dtype=xp.float64, device=device),
                    xp.full((), 0.0028189848078158763, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5475284453995446, dtype=xp.float64, device=device),
                    xp.full((), 0.8509139048933373, dtype=xp.float64, device=device),
                    xp.full((), -0.4520480119724041, dtype=xp.float64, device=device),
                    xp.full((), -0.12353763072512959, dtype=xp.float64, device=device),
                    xp.full((), 0.18349734265047696, dtype=xp.float64, device=device),
                    xp.full((), -0.001931893142801651, dtype=xp.float64, device=device),
                    xp.full((), -0.04857222055475334, dtype=xp.float64, device=device),
                    xp.full((), 0.00782890459292042, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5989173865943507, dtype=xp.float64, device=device),
                    xp.full((), 0.7931389715344578, dtype=xp.float64, device=device),
                    xp.full((), -0.47092626434679835, dtype=xp.float64, device=device),
                    xp.full((), -0.07797134420899338, dtype=xp.float64, device=device),
                    xp.full((), 0.1801231551170506, dtype=xp.float64, device=device),
                    xp.full((), -0.01938784142771208, dtype=xp.float64, device=device),
                    xp.full((), -0.04418068310751306, dtype=xp.float64, device=device),
                    xp.full((), 0.012105413837424785, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6466327080067081, dtype=xp.float64, device=device),
                    xp.full((), 0.7335336365391646, dtype=xp.float64, device=device),
                    xp.full((), -0.48138144897751484, dtype=xp.float64, device=device),
                    xp.full((), -0.03390682825393348, dtype=xp.float64, device=device),
                    xp.full((), 0.1715861542963612, dtype=xp.float64, device=device),
                    xp.full((), -0.03486931103952922, dtype=xp.float64, device=device),
                    xp.full((), -0.03811764092997663, dtype=xp.float64, device=device),
                    xp.full((), 0.01544200123525656, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6905924687003268, dtype=xp.float64, device=device),
                    xp.full((), 0.6731283024985062, dtype=xp.float64, device=device),
                    xp.full((), -0.4838109674200044, dtype=xp.float64, device=device),
                    xp.full((), 0.007449987720410431, dtype=xp.float64, device=device),
                    xp.full((), 0.15859297905578715, dtype=xp.float64, device=device),
                    xp.full((), -0.04783047088142809, dtype=xp.float64, device=device),
                    xp.full((), -0.030825391703067067, dtype=xp.float64, device=device),
                    xp.full((), 0.01771005274651081, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7307772924108472, dtype=xp.float64, device=device),
                    xp.full((), 0.6128902939630438, dtype=xp.float64, device=device),
                    xp.full((), -0.47882054215834935, dtype=xp.float64, device=device),
                    xp.full((), 0.04508893438412494, dtype=xp.float64, device=device),
                    xp.full((), 0.14199398096472582, dtype=xp.float64, device=device),
                    xp.full((), -0.057899791962494104, dtype=xp.float64, device=device),
                    xp.full((), -0.022784650917334715, dtype=xp.float64, device=device),
                    xp.full((), 0.018862586408709678, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.7672256612323416, dtype=xp.float64, device=device),
                    xp.full((), 0.5537002382507722, dtype=xp.float64, device=device),
                    xp.full((), -0.4671845760242959, dtype=xp.float64, device=device),
                    xp.full((), 0.07822457792771331, dtype=xp.float64, device=device),
                    xp.full((), 0.12272719925514923, dtype=xp.float64, device=device),
                    xp.full((), -0.06488779565448986, dtype=xp.float64, device=device),
                    xp.full((), -0.014479299072080593, dtype=xp.float64, device=device),
                    xp.full((), 0.018931025659311967, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8000278941642333, dtype=xp.float64, device=device),
                    xp.full((), 0.4963336857804947, dtype=xp.float64, device=device),
                    xp.full((), -0.449802402739206, dtype=xp.float64, device=device),
                    xp.full((), 0.10631105639249756, dtype=xp.float64, device=device),
                    xp.full((), 0.10176194005833371, dtype=xp.float64, device=device),
                    xp.full((), -0.06878201302498596, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0063639259802374245, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.018015881670963955, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8293191505933152, dtype=xp.float64, device=device),
                    xp.full((), 0.44144831841852705, dtype=xp.float64, device=device),
                    xp.full((), -0.42765305846892365, dtype=xp.float64, device=device),
                    xp.full((), 0.12904316078625924, dtype=xp.float64, device=device),
                    xp.full((), 0.08004574347896558, dtype=xp.float64, device=device),
                    xp.full((), -0.06973066731435396, dtype=xp.float64, device=device),
                    xp.full((), 0.0011634788440777004, dtype=xp.float64, device=device),
                    xp.full((), 0.016272717737345847, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8552718104429171, dtype=xp.float64, device=device),
                    xp.full((), 0.3895767736555283, dtype=xp.float64, device=device),
                    xp.full((), -0.40175104783348586, dtype=xp.float64, device=device),
                    xp.full((), 0.14634492083187892, dtype=xp.float64, device=device),
                    xp.full((), 0.05845792239887568, dtype=xp.float64, device=device),
                    xp.full((), -0.06801736362057527, dtype=xp.float64, device=device),
                    xp.full((), 0.0077819357929112525, dtype=xp.float64, device=device),
                    xp.full((), 0.01389503862883128, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.87808757515181, dtype=xp.float64, device=device),
                    xp.full((), 0.3411248209397411, dtype=xp.float64, device=device),
                    xp.full((), -0.37310527290420986, dtype=xp.float64, device=device),
                    xp.full((), 0.15834765451127528, dtype=xp.float64, device=device),
                    xp.full((), 0.03777205774476212, dtype=xp.float64, device=device),
                    xp.full((), -0.0640295670749994, dtype=xp.float64, device=device),
                    xp.full((), 0.013260088620566789, dtype=xp.float64, device=device),
                    xp.full((), 0.011095990722926325, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.8979896092070179, dtype=xp.float64, device=device),
                    xp.full((), 0.29637438049741344, dtype=xp.float64, device=device),
                    xp.full((), -0.34268287745155, dtype=xp.float64, device=device),
                    xp.full((), 0.16535992453533385, dtype=xp.float64, device=device),
                    xp.full((), 0.018628926693587164, dtype=xp.float64, device=device),
                    xp.full((), -0.058223852582126694, dtype=xp.float64, device=device),
                    xp.full((), 0.017460853750747827, dtype=xp.float64, device=device),
                    xp.full((), 0.008090554623560873, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9152150038717323, dtype=xp.float64, device=device),
                    xp.full((), 0.25549068578278905, dtype=xp.float64, device=device),
                    xp.full((), -0.31137927329914933, dtype=xp.float64, device=device),
                    xp.full((), 0.16783209762723653, dtype=xp.float64, device=device),
                    xp.full((), 0.0015204136487839254, dtype=xp.float64, device=device),
                    xp.full((), -0.05109082874887952, dtype=xp.float64, device=device),
                    xp.full((), 0.020338670246721237, dtype=xp.float64, device=device),
                    xp.full((), 0.00507974412321688, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9300077967861196, dtype=xp.float64, device=device),
                    xp.full((), 0.21853276425487753, dtype=xp.float64, device=device),
                    xp.full((), -0.2799951042028229, dtype=xp.float64, device=device),
                    xp.full((), 0.1663182300879168, dtype=xp.float64, device=device),
                    xp.full((), -0.013215908292348482, dtype=xp.float64, device=device),
                    xp.full((), -0.043122314960366406, dtype=xp.float64, device=device),
                    xp.full((), 0.021930485566038334, dtype=xp.float64, device=device),
                    xp.full((), 0.0022379234421607075, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9426127272442785, dtype=xp.float64, device=device),
                    xp.full((), 0.18546634817174804, dtype=xp.float64, device=device),
                    xp.full((), -0.24922040535687803, dtype=xp.float64, device=device),
                    xp.full((), 0.16143783040824267, dtype=xp.float64, device=device),
                    xp.full((), -0.025392568264442042, dtype=xp.float64, device=device),
                    xp.full((), -0.03478284363015723, dtype=xp.float64, device=device),
                    xp.full((), 0.022342010346704643, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00029606380825509344, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9532698510280231, dtype=xp.float64, device=device),
                    xp.full((), 0.15617832355458153, dtype=xp.float64, device=device),
                    xp.full((), -0.21962576749951612, dtype=xp.float64, device=device),
                    xp.full((), 0.15383971584616857, dtype=xp.float64, device=device),
                    xp.full((), -0.034959956502336915, dtype=xp.float64, device=device),
                    xp.full((), -0.0264869400348791, dtype=xp.float64, device=device),
                    xp.full((), 0.021730977365108452, dtype=xp.float64, device=device),
                    xp.full((), -0.002423714217684135, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9622100841994912, dtype=xp.float64, device=device),
                    xp.full((), 0.13049187367280624, dtype=xp.float64, device=device),
                    xp.full((), -0.191659939457597, dtype=xp.float64, device=device),
                    xp.full((), 0.14416973282841652, dtype=xp.float64, device=device),
                    xp.full((), -0.04198799766641671, dtype=xp.float64, device=device),
                    xp.full((), -0.018582972719691608, dtype=xp.float64, device=device),
                    xp.full((), 0.020289153123537188, dtype=xp.float64, device=device),
                    xp.full((), -0.004087805040330698, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9696516951398423, dtype=xp.float64, device=device),
                    xp.full((), 0.10818156296067474, dtype=xp.float64, device=device),
                    xp.full((), -0.16565301828397275, dtype=xp.float64, device=device),
                    xp.full((), 0.13304360184528274, dtype=xp.float64, device=device),
                    xp.full((), -0.04664383265090778, dtype=xp.float64, device=device),
                    xp.full((), -0.011343735055122334, dtype=xp.float64, device=device),
                    xp.full((), 0.018224699511709484, dtype=xp.float64, device=device),
                    xp.full((), -0.00526995971729982, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9757977205900914, dtype=xp.float64, device=device),
                    xp.full((), 0.08898772635666947, dtype=xp.float64, device=device),
                    xp.full((), -0.1418241888811723, dtype=xp.float64, device=device),
                    xp.full((), 0.1210256252347472, dtype=xp.float64, device=device),
                    xp.full((), -0.049167564302606825, dtype=xp.float64, device=device),
                    xp.full((), -0.004963367644346534, dtype=xp.float64, device=device),
                    xp.full((), 0.015746207347497786, dtype=xp.float64, device=device),
                    xp.full((), -0.005985576790581464, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.980834245966551, dtype=xp.float64, device=device),
                    xp.full((), 0.07262966550325474, dtype=xp.float64, device=device),
                    xp.full((), -0.12029288348981136, dtype=xp.float64, device=device),
                    xp.full((), 0.10861350368635604, dtype=xp.float64, device=device),
                    xp.full((), -0.04984792967583504, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00044019984475663525, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.01304936946272983, dtype=xp.float64, device=device),
                    xp.full((), -0.006276985496513256, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9849294635082112, dtype=xp.float64, device=device),
                    xp.full((), 0.05881729557689575, dtype=xp.float64, device=device),
                    xp.full((), -0.10109222677268306, dtype=xp.float64, device=device),
                    xp.full((), 0.09622907798551632, dtype=xp.float64, device=device),
                    xp.full((), -0.048999455515149566, dtype=xp.float64, device=device),
                    xp.full((), 0.004818399805752653, dtype=xp.float64, device=device),
                    xp.full((), 0.010306874047771723, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0062056917467217644, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9882334039122952, dtype=xp.float64, device=device),
                    xp.full((), 0.04726102471937749, dtype=xp.float64, device=device),
                    xp.full((), -0.08418370028116746, dtype=xp.float64, device=device),
                    xp.full((), 0.08421446917817692, dtype=xp.float64, device=device),
                    xp.full((), -0.04694227933010032, dtype=xp.float64, device=device),
                    xp.full((), 0.008182030920952888, dtype=xp.float64, device=device),
                    xp.full((), 0.007661736915695447, dtype=xp.float64, device=device),
                    xp.full((), -0.005844578427291459, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9908782275068627, dtype=xp.float64, device=device),
                    xp.full((), 0.03767977408681662, dtype=xp.float64, device=device),
                    xp.full((), -0.06947208347226315, dtype=xp.float64, device=device),
                    xp.full((), 0.07283284457307204, dtype=xp.float64, device=device),
                    xp.full((), -0.043985418995012925, dtype=xp.float64, device=device),
                    xp.full((), 0.010589390996004632, dtype=xp.float64, device=device),
                    xp.full((), 0.0052239404602482855, dtype=xp.float64, device=device),
                    xp.full((), -0.005270641284931981, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9929789587439347, dtype=xp.float64, device=device),
                    xp.full((), 0.029807154664801713, dtype=xp.float64, device=device),
                    xp.full((), -0.05681988857942559, dtype=xp.float64, device=device),
                    xp.full((), 0.062272890182024226, dtype=xp.float64, device=device),
                    xp.full((), -0.04041388740060916, dtype=xp.float64, device=device),
                    xp.full((), 0.012133720215707683, dtype=xp.float64, device=device),
                    xp.full((), 0.0030700270046512936, dtype=xp.float64, device=device),
                    xp.full((), -0.004558840500791748, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9946345516338942, dtype=xp.float64, device=device),
                    xp.full((), 0.023395903761608296, dtype=xp.float64, device=device),
                    xp.full((), -0.046060685530295575, dtype=xp.float64, device=device),
                    xp.full((), 0.05265601517182094, dtype=xp.float64, device=device),
                    xp.full((), -0.03647970498958211, dtype=xp.float64, device=device),
                    xp.full((), 0.012930961556340355, dtype=xp.float64, device=device),
                    xp.full((), 0.0012450878786196438, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0037773205965664566, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.995929182294753, dtype=xp.float64, device=device),
                    xp.full((), 0.018220748170203777, dtype=xp.float64, device=device),
                    xp.full((), -0.03701089472036193, dtype=xp.float64, device=device),
                    xp.full((), 0.04404533721083494, dtype=xp.float64, device=device),
                    xp.full((), -0.03239658256412336, dtype=xp.float64, device=device),
                    xp.full((), 0.013108620909804976, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00023348258575818946, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0029841309437353475, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9969336766479545, dtype=xp.float64, device=device),
                    xp.full((), 0.014079902896030661, dtype=xp.float64, device=device),
                    xp.full((), -0.029479796688224556, dtype=xp.float64, device=device),
                    xp.full((), 0.036455581912286546, dtype=xp.float64, device=device),
                    xp.full((), -0.028337840157266567, dtype=xp.float64, device=device),
                    xp.full((), 0.012796265600024895, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0013711206608561846, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0022254020682695714, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.997706995124218, dtype=xp.float64, device=device),
                    xp.full((), 0.010795436020481278, dtype=xp.float64, device=device),
                    xp.full((), -0.023277658918860803, dtype=xp.float64, device=device),
                    xp.full((), 0.029863156022595917, dtype=xp.float64, device=device),
                    xp.full((), -0.024436996993197537, dtype=xp.float64, device=device),
                    xp.full((), 0.01211796242092659, dtype=xp.float64, device=device),
                    xp.full((), -0.002190720108715517, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0015348170953254647, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9982977108714055, dtype=xp.float64, device=device),
                    xp.full((), 0.008212734636995222, dtype=xp.float64, device=device),
                    xp.full((), -0.018222004975576418, dtype=xp.float64, device=device),
                    xp.full((), 0.02421580414752295, dtype=xp.float64, device=device),
                    xp.full((), -0.02079040738204356, dtype=xp.float64, device=device),
                    xp.full((), 0.011186744874436792, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0027272679424444036, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0009341362483086961, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9987454324070189, dtype=xp.float64, device=device),
                    xp.full((), 0.006199297344630813, dtype=xp.float64, device=device),
                    xp.full((), -0.014142147067230512, dtype=xp.float64, device=device),
                    xp.full((), 0.0194414162166166, dtype=xp.float64, device=device),
                    xp.full((), -0.017461317417300278, dtype=xp.float64, device=device),
                    xp.full((), 0.010101027053041023, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0030228888430427073, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0004344927763390742, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999082135181434, dtype=xp.float64, device=device),
                    xp.full((), 0.004643059175781691, dtype=xp.float64, device=device),
                    xp.full((), -0.010882169943077325, dtype=xp.float64, device=device),
                    xp.full((), 0.015455704144156798, dtype=xp.float64, device=device),
                    xp.full((), -0.01448476413726484, dtype=xp.float64, device=device),
                    xp.full((), 0.008942755077485971, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0031225730415550134, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00003817543522747409, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9993333785911928, dtype=xp.float64, device=device),
                    xp.full((), 0.0034504285962259303, dtype=xp.float64, device=device),
                    xp.full((), -0.008302593809551756, dtype=xp.float64, device=device),
                    xp.full((), 0.012168601370730614, dtype=xp.float64, device=device),
                    xp.full((), -0.011872817852758623, dtype=xp.float64, device=device),
                    xp.full((), 0.007777006842302898, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0030707423369344036, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00025936263705818297, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9995193952912413, dtype=xp.float64, device=device),
                    xp.full((), 0.0025441865040150146, dtype=xp.float64, device=device),
                    xp.full((), -0.006280960431709117, dtype=xp.float64, device=device),
                    xp.full((), 0.009489351875802042, dtype=xp.float64, device=device),
                    xp.full((), -0.009619765643548576, dtype=xp.float64, device=device),
                    xp.full((), 0.00665271317263209, dtype=xp.float64, device=device),
                    xp.full((), -0.002908703855881307, dtype=xp.float64, device=device),
                    xp.full((), 0.0004674865761667974, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9996560480693127, dtype=xp.float64, device=device),
                    xp.full((), 0.0018613666092925042, dtype=xp.float64, device=device),
                    xp.full((), -0.004711584229726473, dtype=xp.float64, device=device),
                    xp.full((), 0.007330342851164416, dtype=xp.float64, device=device),
                    xp.full((), -0.007706937325735031, dtype=xp.float64, device=device),
                    xp.full((), 0.005604171409808525, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0026729573762086668, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0005985179132377602, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999755656079938, dtype=xp.float64, device=device),
                    xp.full((), 0.0013512072527286062, dtype=xp.float64, device=device),
                    xp.full((), -0.003504693811745942, dtype=xp.float64, device=device),
                    xp.full((), 0.005609797298487618, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0061069746975710324, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0046530473160884, dtype=xp.float64, device=device),
                    xp.full((), -0.002394262167101102, dtype=xp.float64, device=device),
                    xp.full((), 0.0006661379181482972, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999827697014685, dtype=xp.float64, device=device),
                    xp.full((), 0.0009732380744602357, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0025851636352860526, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.004253481245918434, dtype=xp.float64, device=device),
                    xp.full((), -0.004787433562402309, dtype=xp.float64, device=device),
                    xp.full((), 0.0038106040477139265, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0020973327307732058, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006841185047966412, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9998793950076307, dtype=xp.float64, device=device),
                    xp.full((), 0.0006955418854786037, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0018910045011603846, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0031955983631085285, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0037136816121056512, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.003079949511136694, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0018010186419316083, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006653656152865374, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999162059806266, dtype=xp.float64, device=device),
                    xp.full((), 0.0004932130511370424, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0013717487984997085, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0023790465467580144, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0028511118775535536, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.002458148252430024, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0015188199114472608, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006213464495050986, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999422129760188, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00034701872224903227, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0009868344914258187, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.001755200815837088, dtype=xp.float64, device=device),
                    xp.full((), -0.002166731175259081, dtype=xp.float64, device=device),
                    xp.full((), 0.0019380966981796372, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0012596119625042153, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0005617107762629116, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999604440533668, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00024225811122990498, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0007040626357942019, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0012833686530412333, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0016302073633598833, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0015101056693959851, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0010284637718540465, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004942024239780144, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999731247687527, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00016780728923366131, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0004981778899445417, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0009300413107125055, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0012144706095426547, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0011631716338346787, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0008274657795117954, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004247146969207602, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999818763079931, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00011533215079327046, dtype=xp.float64, device=device
                    ),
                    xp.full((), -0.00034960058212242, dtype=xp.float64, device=device),
                    xp.full((), 0.0006680404593916813, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0008959651386624035, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0008859457441433629, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0006565046313891318, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00035746461922862524, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999878691717033, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00007864969354836071, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00024332248944276653, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004756360699180941, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0006546419082469353, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0006674286665156035, dtype=xp.float64, device=device),
                    xp.full((), -0.00051394552630094, dtype=xp.float64, device=device),
                    xp.full((), 0.0002952337204821917, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999919410390806, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00005321704464506805, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00016796629718520607, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.000335690068744768, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00047377200005840116, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0004974302325766282, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003972019337063714, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00023963641078976976, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999994686164009, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000035728233590487455, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00011500025189011397, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0002348619626231739, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003396474476539814, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0003668375830754914, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0003031874090858513, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001913865559115603, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999965224480856, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00002380013452802453, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00007809419143742666, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001628976655714613, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00024122249662388096, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00026773529294131634, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0002286549771307885, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001505422894208187, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999977412324873, dtype=xp.float64, device=device),
                    xp.full((), 0.0000157309283495336, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.00005260029168296787, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00011201117407626997, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00016973517832097345, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0001934175001772904, dtype=xp.float64, device=device),
                    xp.full(
                        (), -0.0001704364415821619, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00011671731569916309, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999985438768699, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00001031659468378863, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000351409006530862, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00007636026365851498, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0001183373819677336, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00013832664342989577, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00012559762473224564, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00008925352677013104, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999990683566102, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000006713136195683939, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000023286191187812652, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000051611605046464615, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000817517675216287, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00009794712602521396, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00009152666900249411, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00006735466331930696, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999994084071948, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000004334326492452907, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000015305590433498795, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000034587135307086044, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000055966011335462916, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00006867587301443768, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00006597187588899757, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00005018403856437541, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999996271670344, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000002776673790460282, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00000997867143984561, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00002298167572213864, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.00003796894721119876, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00004768587565057889, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000047043770337430147, dtype=xp.float64, device=device
                    ),
                    xp.full((), 0.0000369312731667477, dtype=xp.float64, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999997668041688, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.0000017649612458156294, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000064531395590728805, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000015141207255800815, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000025528952211500767, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00003279374270214562, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000033193703352104246, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000026853795581592947, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.999999855243107, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.0000011131471046973298, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004139515798614595, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000009891500546139689, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000017012154759834782, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000022338138923730696, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000023178752814561998, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.00001929891129454339, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999108201417, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000000696589658457181, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000026339796482601615, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006407627141663835, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000011236415488351412, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000015072796640709194, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000016020238500711028, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000013711750607540815, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999454743899, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000000432522354646929, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.0000016625078022828812, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000004116002123591578, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007356264077611018, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000010075459881387709, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000010961006204555806, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000009633629993370587, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.9999999669144919, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.00000026646929256788535, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000001040895675245179, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000002621842722345129, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000004773815444797242, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006672536965258597, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), -0.000007424843250365024, dtype=xp.float64, device=device
                    ),
                    xp.full(
                        (), 0.000006694478865307504, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = ax
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    s = xp.astype(x, xp.float64)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(ax, xp.float64)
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
                lambda ux: utils._cast_bool(
                    xp, (ux) > (xp.full((), 1081791556, dtype=xp.uint32, device=device))
                ),
                cond_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0):
                os: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                os = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda x: xp.copysign(
                        xp.full((), 1, dtype=xp.float32, device=device), x
                    ),
                    os,
                    ...,
                    x=x,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            > (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: xp.astype((x) + (x), utils._float16(xp)),
                                out,
                                ...,
                                x=x,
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
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda os: xp.astype(os, utils._float16(xp)),
                                out,
                                ...,
                                os=os,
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
                        lambda os: xp.astype(
                            (os)
                            - (
                                (
                                    xp.full(
                                        (),
                                        0.000000029802322,
                                        dtype=xp.float32,
                                        device=device,
                                    )
                                )
                                * (os)
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        os=os,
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
                            return out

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

        v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: xp.floor(
                (xp.full((), 16, dtype=xp.float64, device=device)) * (z)
            ),
            v,
            ...,
            z=z,
        )
        i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
            lambda ax: xp.astype(
                (xp.full((), 16, dtype=xp.float32, device=device)) * (ax), xp.uint32
            ),
            i,
            ...,
            ax=ax,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ux: utils._cast_bool(
                    xp, (ux) < (xp.full((), 1054867456, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0):
                c: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
                c = xp.stack(
                    [
                        xp.full(
                            (), 1.1283791670955126, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.3761263890317818, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.1128379167034242, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.026866170388309935, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.0052239723351509325, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), -0.0008547734406051549, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (), 0.00012018447509482211, dtype=xp.float64, device=device
                        ),
                        xp.full(
                            (),
                            -0.000013721145267025539,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ],
                    axis=0,
                )
                z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z2 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda s: (s) * (s), z2, ..., s=s
                )
                z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z4 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z2: (z2) * (z2), z4, ..., z2=z2
                )
                z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z8 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z4: (z4) * (z4), z8, ..., z4=z4
                )
                c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                c0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c, z2: (
                        (utils._index_flat(xp, c, 0))
                        + ((z2) * (utils._index_flat(xp, c, 1)))
                    ),
                    c0,
                    ...,
                    c=c,
                    z2=z2,
                )
                c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                c2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c, z2: (
                        (utils._index_flat(xp, c, 2))
                        + ((z2) * (utils._index_flat(xp, c, 3)))
                    ),
                    c2,
                    ...,
                    c=c,
                    z2=z2,
                )
                c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                c4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c, z2: (
                        (utils._index_flat(xp, c, 4))
                        + ((z2) * (utils._index_flat(xp, c, 5)))
                    ),
                    c4,
                    ...,
                    c=c,
                    z2=z2,
                )
                c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                c6 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c, z2: (
                        (utils._index_flat(xp, c, 6))
                        + ((z2) * (utils._index_flat(xp, c, 7)))
                    ),
                    c6,
                    ...,
                    c=c,
                    z2=z2,
                )
                c0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c0, z4, c2: (c0) + ((z4) * (c2)),
                    c0,
                    ...,
                    c0=c0,
                    z4=z4,
                    c2=c2,
                )
                c4 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c4, z4, c6: (c4) + ((z4) * (c6)),
                    c4,
                    ...,
                    c4=c4,
                    z4=z4,
                    c6=c6,
                )
                c0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda c0, z8, c4: (c0) + ((z8) * (c4)),
                    c0,
                    ...,
                    c0=c0,
                    z8=z8,
                    c4=c4,
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda s, c0: xp.astype((s) * (c0), utils._float16(xp)),
                        out,
                        ...,
                        s=s,
                        c0=c0,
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

        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, v: (
                ((z) - (xp.full((), 0.03125, dtype=xp.float64, device=device)))
                - ((xp.full((), 0.0625, dtype=xp.float64, device=device)) * (v))
            ),
            z,
            ...,
            z=z,
            v=v,
        )
        c_0: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
        c_0 = utils._index_flat(
            xp,
            C,
            xp.astype(
                (i) - (xp.full((), 7, dtype=xp.uint32, device=device)), xp.uint64
            ),
        )
        z2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2_0 = utils._apply_where_with_out(
            xp, cond, lambda z: (z) * (z), z2_0, ..., z=z
        )
        z4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4_0 = utils._apply_where_with_out(
            xp, cond, lambda z2_0: (z2_0) * (z2_0), z4_0, ..., z2_0=z2_0
        )
        c0_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c0_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c_0, z: (
                (utils._index_flat(xp, c_0, 0))
                + ((z) * (utils._index_flat(xp, c_0, 1)))
            ),
            c0_0,
            ...,
            c_0=c_0,
            z=z,
        )
        c2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c2_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c_0, z: (
                (utils._index_flat(xp, c_0, 2))
                + ((z) * (utils._index_flat(xp, c_0, 3)))
            ),
            c2_0,
            ...,
            c_0=c_0,
            z=z,
        )
        c4_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c4_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c_0, z: (
                (utils._index_flat(xp, c_0, 4))
                + ((z) * (utils._index_flat(xp, c_0, 5)))
            ),
            c4_0,
            ...,
            c_0=c_0,
            z=z,
        )
        c6_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c6_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c_0, z: (
                (utils._index_flat(xp, c_0, 6))
                + ((z) * (utils._index_flat(xp, c_0, 7)))
            ),
            c6_0,
            ...,
            c_0=c_0,
            z=z,
        )
        c0_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c0_0, z2_0, c2_0: (c0_0) + ((z2_0) * (c2_0)),
            c0_0,
            ...,
            c0_0=c0_0,
            z2_0=z2_0,
            c2_0=c2_0,
        )
        c4_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c4_0, z2_0, c6_0: (c4_0) + ((z2_0) * (c6_0)),
            c4_0,
            ...,
            c4_0=c4_0,
            z2_0=z2_0,
            c6_0=c6_0,
        )
        c0_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda c0_0, z4_0, c4_0: (c0_0) + ((z4_0) * (c4_0)),
            c0_0,
            ...,
            c0_0=c0_0,
            z4_0=z4_0,
            c4_0=c4_0,
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda c0_0, s: xp.astype(xp.copysign(c0_0, s), utils._float16(xp)),
                out,
                ...,
                c0_0=c0_0,
                s=s,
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
