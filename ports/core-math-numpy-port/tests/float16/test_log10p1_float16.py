import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float16 import cr_log10p1f16


def test_cr_log10p1f16_exhaustive():
    from core_math_numpy_port.utils import _check_unary_float16

    xs = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)
    _check_unary_float16(xs, cr_log10p1f16, pyo3.float16.cr_log10p1f16, "cr_log10p1f16")
