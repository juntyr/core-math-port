import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.f32 import cr_atanpif


def test_cr_atanpif_sample():
    from core_math_numpy_port.utils import _samples_float32

    x = _samples_float32()
    y1 = cr_atanpif(x)
    y2 = pyo3.f32.cr_atanpif(x)
    assert y1.shape == y2.shape
    assert y1.dtype == y2.dtype
    i = (y1.view(numpy.uint32) == y2.view(numpy.uint32)) | (
        numpy.isnan(y1) & numpy.isnan(y2)
    )
    assert numpy.all(i), f"{numpy.mean(~i):.2%} @ {x[numpy.argmax(~i)]}"
