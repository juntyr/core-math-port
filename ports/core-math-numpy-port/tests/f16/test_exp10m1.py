import numpy
from core_math_numpy_port.f16 import cr_exp10m1f16


def test_cr_exp10m1f16():
    cr_exp10m1f16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
