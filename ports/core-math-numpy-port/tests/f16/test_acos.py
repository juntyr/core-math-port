import numpy
from core_math_numpy_port.f16 import cr_acosf16


def test_cr_acosf16():
    cr_acosf16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
