import numpy
from core_math_numpy_port.f16 import cr_sinpif16


def test_cr_sinpif16():
    cr_sinpif16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
