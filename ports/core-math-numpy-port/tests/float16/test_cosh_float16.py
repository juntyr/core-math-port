# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float16 import cosh

from .utils import check_unary_float16


def test_cosh_exhaustive():
    xs = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)
    check_unary_float16(xs, cosh, pyo3.float16.cosh, "cosh")
