# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy as pyo3
from tqdm import tqdm

from core_math_array_api.float16 import compound
from core_math_array_api.utils import _view_uint16_as_float16

from .utils import check_binary_float16, get_xp


def test_compound_exhaustive():
    xp = get_xp()
    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))
    for x in tqdm(xs, total=xs.size, desc="compound"):
        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)
        check_binary_float16(xp, xs1, xs2, compound, pyo3.float16.compound, "compound")
