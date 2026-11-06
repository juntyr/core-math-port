import core_math_pyo3_numpy_port as pyo3
import numpy
from core_math_numpy_port.f16 import cr_lgammaf16


def test_cr_lgammaf16():
    x = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)
    y11, y12 = cr_lgammaf16(x)
    y21, y22 = pyo3.f16.cr_lgammaf16(x)
    numpy.testing.assert_array_equal(y11.view(numpy.uint16), y21.view(numpy.uint16))
    numpy.testing.assert_array_equal(y12, y22)
