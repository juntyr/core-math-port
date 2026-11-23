import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.f16 import cr_exp10m1f16


def test_cr_exp10m1f16_exhaustive():
    x = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)
    y1 = cr_exp10m1f16(x)
    y2 = pyo3.f16.cr_exp10m1f16(x)
    assert y1.shape == y2.shape
    assert y1.dtype == y2.dtype
    i = (y1.view(numpy.uint16) == y2.view(numpy.uint16)) | (
        numpy.isnan(y1) & numpy.isnan(y2)
    )
    assert numpy.all(i), f"{numpy.mean(~i):.2%} @ {x[numpy.argmax(~i)]}"
