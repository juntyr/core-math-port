import numpy
from core_math_numpy_port.f16 import cr_acoshf16


def test_cr_acoshf16():
    cr_acoshf16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
