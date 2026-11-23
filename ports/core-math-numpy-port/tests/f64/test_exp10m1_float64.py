import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.f64 import cr_exp10m1


def test_cr_exp10m1_sample():
    from core_math_numpy_port.utils import _samples_float64

    x = _samples_float64()
    y1 = cr_exp10m1(x)
    y2 = pyo3.f64.cr_exp10m1(x)
    assert y1.shape == y2.shape
    assert y1.dtype == y2.dtype
    i = (y1.view(numpy.uint64) == y2.view(numpy.uint64)) | (
        numpy.isnan(y1) & numpy.isnan(y2)
    )
    assert numpy.all(i), f"{numpy.mean(~i):.2%} @ {x[numpy.argmax(~i)]}"
