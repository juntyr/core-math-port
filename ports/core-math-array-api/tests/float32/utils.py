from collections.abc import Callable, Generator
from itertools import cycle
from typing import Final, Literal, assert_never

import numpy
from array_api.latest import ArrayNamespace
from array_api_compat import array_namespace
from tqdm import tqdm

from core_math_array_api._utils import (
    Device,
    DType,
    ShapedArray,
    _view_float32_as_uint32,
    _view_uint32_as_float32,
    float32,
    float64,
    mul_add_float32,
    uint32,
    uint64,
)

type Backend = Literal["strict", "numpy"]
BACKENDS: Final[tuple[Backend, ...]] = ("strict", "numpy")


def get_xp(backend: Backend) -> ArrayNamespace[ShapedArray, DType, Device]:
    match backend:
        case "strict":
            xp = _setup_array_api_strict()
            return array_namespace(xp.zeros(()))  # type: ignore
        case "numpy":
            return array_namespace(numpy.zeros(()))  # type: ignore
        case _:
            assert_never(backend)
            raise ValueError(f"unsupported {backend} backend")


def _setup_array_api_strict():
    import array_api_strict as xp_

    if getattr(xp_, "_patched", False):
        return xp_

    def view(self, /, dtype):
        return self.__class__._new(
            self._array.view(dtype._np_dtype), device=self.device
        )

    xp_._array_object.Array.view = view

    def bitwise_count(x):
        return x.__class__._new(numpy.bitwise_count(x._array), device=x.device)

    xp_.bitwise_count = bitwise_count

    def exp2(x):
        return x.__class__._new(numpy.exp2(x._array), device=x.device)

    xp_.exp2 = exp2

    def fmax(x1, x2):
        return x1.__class__._new(numpy.fmax(x1._array, x2._array), device=x1.device)

    xp_.fmax = fmax

    def fmin(x1, x2):
        return x1.__class__._new(numpy.fmin(x1._array, x2._array), device=x1.device)

    xp_.fmin = fmin

    def frexp(x):
        return tuple(
            x.__class__._new(y, device=x.device) for y in numpy.frexp(x._array)
        )

    xp_.frexp = frexp

    xp_.patched = True

    return xp_


def _float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: float | ShapedArray[tuple[()], D, float64],
) -> ShapedArray[tuple[()], D, float32]:
    return xp.asarray(x, dtype=xp.float32)


def samples_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
) -> ShapedArray[tuple[int], D, float32]:
    MANTISSA_DIGITS = 24  # xp.finfo(xp.float32).nmant + 1

    xs: list[ShapedArray[tuple[()], D, float32]] = []

    _range_around_float32(xp, _float32(xp, 0.0), MANTISSA_DIGITS, xs)
    xs.append(_float32(xp, -0.0))

    for c in [
        _float32(xp, 1.0),
        _float32(xp, xp.e),
        _float32(xp, xp.pi / 2),
        _float32(xp, xp.pi),
        _float32(xp, xp.sqrt(xp.asarray(2, dtype=xp.float64))),
        _float32(xp, xp.pi * 2),
    ]:
        _range_around_float32(xp, c, MANTISSA_DIGITS, xs)
        _range_around_float32(xp, -c, MANTISSA_DIGITS, xs)

    xs += [
        _float32(xp, xp.finfo(xp.float32).eps),
        _float32(xp, -xp.finfo(xp.float32).eps),
        _float32(xp, xp.inf),
        _float32(xp, -xp.inf),
        _float32(xp, xp.finfo(xp.float32).max),
        _float32(xp, xp.finfo(xp.float32).min),
        _float32(xp, xp.finfo(xp.float32).smallest_normal),
        _float32(xp, -xp.finfo(xp.float32).smallest_normal),
        _float32(xp, xp.nan),
        _float32(xp, -xp.nan),
    ]

    return xp.stack(xs)


def _range_around_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[()], D, float32],
    n: int,
    out: list[ShapedArray[tuple[()], D, float32]],
) -> None:
    spacing_up = xp.nextafter(x, _float32(xp, xp.inf)) - x
    for i in range(n):
        out.append(mul_add_float32(xp, spacing_up, _float32(xp, i), x))

    spacing_down = xp.nextafter(x, _float32(xp, -xp.inf)) - x
    for i in range(n):
        out.append(mul_add_float32(xp, spacing_down, _float32(xp, i), x))


def check_unary_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs: ShapedArray[S, D, float32],
    ours: Callable[[ShapedArray[S, D, float32]], ShapedArray[S, D, float32]],
    reference: Callable[
        [numpy.ndarray[S, numpy.dtype[numpy.float32]]],
        numpy.ndarray[S, numpy.dtype[numpy.float32]],
    ],
    name: str,
) -> None:
    ys1 = ours(xs)
    ys2 = xp.asarray(reference(numpy.asarray(xs)))

    assert ys1.shape == xs.shape
    assert ys1.dtype == xp.float32
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (_view_float32_as_uint32(xp, ys1) == _view_float32_as_uint32(xp, ys2)) | (
        xp.isnan(ys1) & xp.isnan(ys2)
    )
    fi = xp.argmax(xp.astype(~i, xp.uint8))

    assert xp.all(i), (
        f"{numpy.asarray(xp.mean(xp.astype(~i, xp.float64))):.2%}: float32::{name}({xs[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, xs)[fi]):#08x}) = ({ys1[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, ys1)[fi]):#08x}) vs ({ys2[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, ys2)[fi]):#08x})"
    )


def check_binary_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs1: ShapedArray[S, D, float32],
    xs2: ShapedArray[S, D, float32],
    ours: Callable[
        [ShapedArray[S, D, float32], ShapedArray[S, D, float32]],
        ShapedArray[S, D, float32],
    ],
    reference: Callable[
        [
            numpy.ndarray[S, numpy.dtype[numpy.float32]],
            numpy.ndarray[S, numpy.dtype[numpy.float32]],
        ],
        numpy.ndarray[S, numpy.dtype[numpy.float32]],
    ],
    name: str,
) -> None:
    assert xs1.shape == xs2.shape

    ys1 = ours(xs1, xs2)
    ys2 = xp.asarray(reference(numpy.asarray(xs1), numpy.asarray(xs2)))

    assert ys1.shape == xs1.shape
    assert ys1.dtype == xp.float32
    assert ys1.shape == ys2.shape
    assert ys1.dtype == ys2.dtype

    i = (_view_float32_as_uint32(xp, ys1) == _view_float32_as_uint32(xp, ys2)) | (
        xp.isnan(ys1) & xp.isnan(ys2)
    )
    fi = xp.argmax(xp.astype(~i, xp.uint8))

    assert xp.all(i), (
        f"{numpy.asarray(xp.mean(xp.astype(~i, xp.float64))):.2%}: float32::{name}({xs1[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, xs1)[fi]):#08x}, {xs2[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, xs2)[fi]):#08x}) = ({ys1[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, ys1)[fi]):#08x}) vs ({ys2[fi]} @ "
        f"{numpy.asarray(_view_float32_as_uint32(xp, ys2)[fi]):#08x})"
    )


def _parse_float32(src: str) -> numpy.float32:
    match src:
        case "snan" | "+snan":
            return numpy.uint32(0x7F800001).view(numpy.float32)
        case "-snan":
            return numpy.uint32(0xFF800001).view(numpy.float32)
        case "inf" | "+inf":
            return numpy.float32(numpy.inf)
        case "-inf":
            return numpy.float32(-numpy.inf)
        case src:
            return numpy.float32(float.fromhex(src.removesuffix("f")))


def parse_worst_cases_binary_float32[S: tuple[int, ...], D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    src: list[str],
) -> tuple[ShapedArray[tuple[int], D, float32], ShapedArray[tuple[int], D, float32]]:
    xs1, xs2 = tuple(
        xp.asarray(x)
        for x in numpy.loadtxt(
            src,
            dtype=numpy.float32,
            delimiter=",",
            converters=_parse_float32,
            unpack=True,
        )
    )
    assert xs1.ndim == 1
    assert xs2.ndim == 1
    assert xs1.size == xs2.size
    return xs1, xs2


def random_seed() -> int:
    return int(numpy.random.randint(2**32, dtype=numpy.uint32))


def permuted_exhaustive_unary_float32[D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    name: str,
    *,
    seed: int,
) -> Generator[ShapedArray[tuple[int, ...], D, float32], None, None]:
    for i in tqdm(range(2**16), desc=name, unit_scale=2**16):
        xs = _view_uint32_as_float32(
            xp,
            permute_uint32(
                xp,
                xp.arange((i) * (2**16), (i + 1) * (2**16), dtype=xp.uint32),
                seed=seed,
            ),
        )
        yield xs


def permuted_samples_binary_float32[D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    name: str,
    *,
    seed: int,
) -> Generator[
    tuple[
        ShapedArray[tuple[int, ...], D, float32],
        ShapedArray[tuple[int, ...], D, float32],
    ],
    None,
    None,
]:
    xs = samples_float32(xp)

    n = xs.size
    assert isinstance(n, int)

    xs1, xs2 = xp.repeat(xs, n), xp.tile(xs, (n,))

    idx = permute_arange(xp, n * n, seed=seed)
    xs1, xs2 = xs1[idx], xs2[idx]

    for i in tqdm(range(n), desc=name, unit_scale=n):
        yield xs1[(i) * n : (i + 1) * n], xs2[(i) * n : (i + 1) * n]


def permuted_inputs_binary_float32[N: int, D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    xs1: ShapedArray[tuple[N], D, float32],
    xs2: ShapedArray[tuple[N], D, float32],
    name: str,
    *,
    seed: int,
) -> Generator[
    tuple[
        ShapedArray[tuple[int, ...], D, float32],
        ShapedArray[tuple[int, ...], D, float32],
    ],
    None,
    None,
]:
    n = xs1.size
    assert isinstance(n, int)

    idx = permute_arange(xp, n, seed=seed)
    xs1, xs2 = xs1[idx], xs2[idx]  # type: ignore

    yield xs1, xs2


def permute_arange[N: int, D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], n: N, *, seed: int
) -> ShapedArray[tuple[N], D, uint64]:
    rng = numpy.random.Generator(numpy.random.PCG64(seed=seed))
    i = numpy.arange(n, dtype=numpy.uint64)
    rng.shuffle(i)
    return xp.asarray(i)


def permute_uint32[N: int, D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D],
    x: ShapedArray[tuple[N], D, uint32],
    *,
    seed: int,
) -> ShapedArray[tuple[N], D, uint32]:
    x = x ^ xp.asarray(seed, dtype=xp.uint32)

    # triple32 from https://github.com/skeeto/hash-prospector/blob/ddb158c3ca12e00baf0fb25b719bf29f236a3c1d/README.md
    x = x ^ (x >> 17)
    x = x * 0xED5AD4BB
    x = x ^ (x >> 11)
    x = x * 0xAC4C1B51
    x = x ^ (x >> 15)
    x = x * 0x31848BAB
    x = x ^ (x >> 14)

    return x


def random_binary_float32[N: int, D: Device](
    xp: ArrayNamespace[ShapedArray, DType, D], name: str, *, seed: int
) -> Generator[
    tuple[
        ShapedArray[tuple[int, ...], D, float32],
        ShapedArray[tuple[int, ...], D, float32],
    ],
    None,
    None,
]:
    rng = numpy.random.Generator(numpy.random.PCG64(seed=seed))

    for _ in tqdm(cycle([0]), desc=name, unit_scale=2**16):
        xs1 = _view_uint32_as_float32(
            xp, xp.asarray(rng.integers(2**32, dtype=numpy.uint32, size=2**16))
        )
        xs2 = _view_uint32_as_float32(
            xp, xp.asarray(rng.integers(2**32, dtype=numpy.uint32, size=2**16))
        )

        yield xs1, xs2
