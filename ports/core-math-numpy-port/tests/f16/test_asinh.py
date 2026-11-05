import numpy
from core_math_numpy_port.f16 import cr_asinhf16


def test_cr_asinhf16():
    cr_asinhf16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
