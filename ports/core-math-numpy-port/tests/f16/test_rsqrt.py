import numpy
from core_math_numpy_port.f16 import cr_rsqrtf16


def test_cr_rsqrtf16():
    cr_rsqrtf16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
