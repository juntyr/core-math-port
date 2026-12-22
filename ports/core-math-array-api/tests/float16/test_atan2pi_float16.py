# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
from tqdm import tqdm

from core_math_array_api.float16 import atan2pi
from core_math_array_api.utils import _view_uint16_as_float16

from .utils import check_binary_float16, get_xp


def test_atan2pi_exhaustive():
    xp = get_xp()
    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))
    for x in tqdm(xs, total=xs.size, desc="atan2pi"):
        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
        check_binary_float16(xp, xs1, xs2, atan2pi, pyo3.float16.atan2pi, "atan2pi")
