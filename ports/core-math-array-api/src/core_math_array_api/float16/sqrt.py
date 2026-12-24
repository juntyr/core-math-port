# Correctly-rounded square root function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ab72c7588dd7a65314688efb6c2cacd134a2460c/src/binary16/sqrt/sqrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def sqrt[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded square root function for binary16 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = sqrt_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def sqrt_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    if True:  # scope
        out = xp.astype(xp.sqrt(xp.astype(x, xp.float32)), utils._float16(xp))
        return out

    return out
