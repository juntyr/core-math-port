import numpy
from core_math_numpy_port.f16 import cr_acospif16


def test_cr_acospif16():
    cr_acospif16(numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16))
