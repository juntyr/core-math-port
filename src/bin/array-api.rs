#![expect(clippy::unwrap_used)]
#![feature(f16)]

use std::{
    fmt::{self, Write},
    fs,
    path::Path,
    process::Command,
};

#[allow(clippy::wildcard_imports)]
use core_math_port::*;
use ndarray::{ArrayView, Axis, IxDyn};
use vecmap::VecSet;

fn main() {
    let root = std::env::current_dir().unwrap();

    let core_math_path = core_math_src::src();
    let port_path = root.join("ports").join("core-math-array-api");

    port_f16(core_math_path, &port_path);
    port_f32(core_math_path, &port_path);
    port_f64(core_math_path, &port_path);

    run_ruff_fix_format(&port_path);
}

fn compute_core_math_commit(core_math_path: &Path, path: &Path) -> String {
    let mut git = Command::new("git");
    git.current_dir(core_math_path);
    git.arg("rev-list");
    git.arg("HEAD");
    git.arg("-1");
    git.arg("--");
    git.arg(path);
    let commit = String::from_utf8(git.output().unwrap().stdout).unwrap();
    String::from(commit.trim())
}

fn run_ruff_fix_format(port_path: &Path) {
    let mut uv = Command::new("uv");
    uv.arg("run");
    uv.arg("ruff");
    uv.arg("check");
    uv.arg("--fix");
    uv.arg(port_path);
    uv.status().unwrap();

    let mut uv = Command::new("uv");
    uv.arg("run");
    uv.arg("ruff");
    uv.arg("format");
    uv.arg(port_path);
    uv.status().unwrap();
}

fn port_f16(core_math_path: &Path, port_path: &Path) {
    let mut paths = Vec::new();
    for entry in std::fs::read_dir(core_math_path.join("src").join("binary16")).unwrap() {
        let entry = entry.unwrap();
        let name = entry.file_name().into_string().unwrap();
        let mut filename = name.clone();
        filename.push_str("f16.c");
        let parent = entry.path();
        let path = parent.join(filename);

        if path.exists() {
            paths.push((path, parent, name));
        }
    }
    paths.sort();

    let mut module = String::new();
    write!(
        module,
        "\
# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
    )
    .unwrap();
    writeln!(
        module,
        "\"\"\" Correctly-rounded functions for binary16 values. \"\"\""
    )
    .unwrap();

    let mut module_body = String::new();
    let mut module_all = Vec::with_capacity(paths.len());

    'skip: for (path, parent, name) in paths {
        if [].contains(&name.as_str()) {
            println!("| f16 | {name} | ❌ |");
            continue 'skip;
        }
        println!("| f16 | {name} | ✅ |");

        let source = std::fs::read_to_string(&path).unwrap();
        let comment = source
            .lines()
            .next()
            .map(|line| line.strip_prefix("/*").unwrap_or(line).trim());
        let commit = compute_core_math_commit(core_math_path, &path);
        let port = Port::parse(source.as_str(), |include| {
            std::fs::read_to_string(parent.join(include)).unwrap()
        });
        let port = MatchIntoIfs::apply(port);
        let port = LiftImpureExpressions::apply(port);
        let port = SplitSimpleDynamicArray::apply(port);
        let port = ExplicitSeparateElse::apply(port);
        let port = ExplicitBorrowInReadWrite::apply(port);
        let port = ExplicitReturnVariable::apply(port);
        let port = ExplicitControlFlowConditions::apply(port);
        let port = NoVariableShadowing::apply(port);
        let port = NoVariableShadowingWithoutScopes::apply(port);
        let port = ConstantFolder::apply(port);
        let port = LiftConstantTables::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = FlattenConstantArrayIndexing::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = FoldScopes::apply(port);
        let mut ported = String::new();
        if let Some(comment) = comment {
            write!(ported, "# {comment}\n#\n").unwrap();
        }
        write!(
            ported,
            "\
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/{commit}/src/binary16/{name}/{name}f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}f16");
        ArrayApiPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        writeln!(module_body, "from .{name} import {name}").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("core_math_array_api")
                .join("float16")
                .join(format!("{name}.py")),
            ported,
        )
        .unwrap();

        let mut tests = String::new();
        write!(
            tests,
            "\
# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
        )
        .unwrap();
        writeln!(tests, "import core_math_pyo3_numpy as pyo3").unwrap();
        writeln!(tests, "import numpy").unwrap();
        writeln!(tests, "import pytest").unwrap();
        writeln!(
            tests,
            "from core_math_array_api.utils import _view_uint16_as_float16"
        )
        .unwrap();
        writeln!(tests, "from core_math_array_api.float16 import {name}").unwrap();
        writeln!(tests, "from tqdm import tqdm").unwrap();
        if ["atan2", "atan2pi", "compound", "hypot", "pow"].contains(&name.as_str()) {
            // TODO: maybe use some internal blocking?
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_binary_float16, get_xp"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_exhaustive(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(
                tests,
                "    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))"
            )
            .unwrap();
            writeln!(
                tests,
                "    for x in tqdm(xs, total=xs.size, desc={name:?}):"
            )
            .unwrap();
            writeln!(tests, "        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)").unwrap();
            writeln!(
                tests,
                "        check_binary_float16(xp, xs1, xs2, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        } else if ["sincos"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_unary_binary_float16, get_xp"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_exhaustive(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(
                tests,
                "    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_unary_binary_float16(xp, xs, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        } else if ["lgamma"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_unary_binary_float16_int32, get_xp"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_exhaustive(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(
                tests,
                "    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_unary_binary_float16_int32(xp, xs, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_unary_float16, get_xp"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_exhaustive(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(
                tests,
                "    xs = _view_uint16_as_float16(xp, xp.arange(2**16, dtype=xp.uint16))"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_unary_float16(xp, xs, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        }

        fs::write(
            port_path
                .join("tests")
                .join("float16")
                .join(format!("test_{name}_float16.py")),
            tests,
        )
        .unwrap();

        module_all.push(name);
    }

    writeln!(module, "__all__ = {module_all:?}").unwrap();
    module.push('\n');
    module.push_str(module_body.as_str());

    fs::write(
        port_path
            .join("src")
            .join("core_math_array_api")
            .join("float16")
            .join("__init__.py"),
        module,
    )
    .unwrap();
}

fn port_f32(core_math_path: &Path, port_path: &Path) {
    let mut paths = Vec::new();
    for entry in std::fs::read_dir(core_math_path.join("src").join("binary32")).unwrap() {
        let entry = entry.unwrap();
        let name = entry.file_name().into_string().unwrap();
        let mut filename = name.clone();
        filename.push_str("f.c");
        let parent = entry.path();
        let path = parent.join(filename);

        if path.exists() {
            paths.push((path, parent, name));
        }
    }
    paths.sort();

    let mut module = String::new();
    write!(
        module,
        "\
# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
    )
    .unwrap();
    writeln!(
        module,
        "\"\"\" Correctly-rounded functions for binary32 values. \"\"\""
    )
    .unwrap();

    let mut module_body = String::new();
    let mut module_all = Vec::with_capacity(paths.len());

    'skip: for (path, parent, name) in paths {
        if [
            "cos",     // see rust port
            "lgamma",  // see rust port
            "log10p1", // see rust port
            "log2p1",  // see rust port
            "sin",     // see rust port
            "sincos",  // see rust port
            "sinh",    // see rust port
            "tan",     // see rust port
            "tgamma",  // see rust port
        ]
        .contains(&name.as_str())
        {
            println!("| f32 | {name} | ❌ |");
            continue 'skip;
        }
        println!("| f32 | {name} | ✅ |");

        let source = std::fs::read_to_string(&path).unwrap();
        let comment = source
            .lines()
            .next()
            .map(|line| line.strip_prefix("/*").unwrap_or(line).trim());
        let commit = compute_core_math_commit(core_math_path, &path);
        let port = Port::parse(source.as_str(), |include| {
            std::fs::read_to_string(parent.join(include)).unwrap()
        });
        let port = MatchIntoIfs::apply(port);
        let port = LiftImpureExpressions::apply(port);
        let port = SplitSimpleDynamicArray::apply(port);
        let port = ExplicitSeparateElse::apply(port);
        let port = ExplicitBorrowInReadWrite::apply(port);
        let port = ExplicitReturnVariable::apply(port);
        let port = ExplicitControlFlowConditions::apply(port);
        let port = NoVariableShadowing::apply(port);
        let port = NoVariableShadowingWithoutScopes::apply(port);
        let port = ConstantFolder::apply(port);
        let port = LiftConstantTables::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = FlattenConstantArrayIndexing::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = FoldScopes::apply(port);
        let mut ported = String::new();
        if let Some(comment) = comment {
            write!(ported, "# {comment}\n#\n").unwrap();
        }
        write!(
            ported,
            "\
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/{commit}/src/binary32/{name}/{name}f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}f");
        ArrayApiPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        writeln!(module_body, "from .{name} import {name}").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("core_math_array_api")
                .join("float32")
                .join(format!("{name}.py")),
            ported,
        )
        .unwrap();

        let mut tests = String::new();
        write!(
            tests,
            "\
# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
        )
        .unwrap();
        writeln!(tests, "from pathlib import Path").unwrap();
        writeln!(tests, "import core_math_pyo3_numpy as pyo3").unwrap();
        writeln!(tests, "import numpy").unwrap();
        writeln!(tests, "import pytest").unwrap();
        writeln!(
            tests,
            "from core_math_array_api.utils import _view_uint32_as_float32"
        )
        .unwrap();
        writeln!(tests, "from core_math_array_api.float32 import {name}").unwrap();
        writeln!(tests, "from tqdm import tqdm").unwrap();
        if ["atan2", "atan2pi", "compound", "hypot", "pow"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_binary_float32, get_xp, parse_worst_cases_binary_float32, samples_float32"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    xs = samples_float32(xp)").unwrap();
            writeln!(
                tests,
                "    for x in tqdm(xs, total=xs.size, desc={name:?}):"
            )
            .unwrap();
            writeln!(tests, "        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)").unwrap();
            writeln!(
                tests,
                "        check_binary_float32(xp, xs1, xs2, {name}, pyo3.float32.{name}, {name:?})"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_worst_cases(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    xs1, xs2 = parse_worst_cases_binary_float32(xp, Path(\"core-math-src\", \"core-math\", \"src\", \"binary32\", {name:?}, \"{name}f.wc\").read_text().splitlines())").unwrap();
            writeln!(
                tests,
                "    check_binary_float32(xp, xs1, xs2, {name}, pyo3.float32.{name}, {name:?})"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_unary_float32, get_xp"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_exhaustive(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    for i in tqdm(range(2**16), desc={name:?}):").unwrap();
            writeln!(tests, "        xs = _view_uint32_as_float32(xp, xp.arange((i)*(2**16), (i+1)*(2**16), dtype=xp.uint32))").unwrap();
            writeln!(
                tests,
                "        check_unary_float32(xp, xs, {name}, pyo3.float32.{name}, {name:?})"
            )
            .unwrap();
        }

        fs::write(
            port_path
                .join("tests")
                .join("float32")
                .join(format!("test_{name}_float32.py")),
            tests,
        )
        .unwrap();

        module_all.push(name);
    }

    writeln!(module, "__all__ = {module_all:?}").unwrap();
    module.push('\n');
    module.push_str(module_body.as_str());

    fs::write(
        port_path
            .join("src")
            .join("core_math_array_api")
            .join("float32")
            .join("__init__.py"),
        module,
    )
    .unwrap();
}

fn port_f64(core_math_path: &Path, port_path: &Path) {
    let mut paths = Vec::new();
    for entry in std::fs::read_dir(core_math_path.join("src").join("binary64")).unwrap() {
        let entry = entry.unwrap();
        let name = entry.file_name().into_string().unwrap();
        let mut filename = name.clone();
        filename.push_str(".c");
        let parent = entry.path();
        let path = parent.join(filename);

        if path.exists() {
            paths.push((path, parent, name));
        }
    }
    paths.sort();

    let mut module = String::new();
    write!(
        module,
        "\
# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
    )
    .unwrap();
    writeln!(
        module,
        "\"\"\" Correctly-rounded functions for binary64 values. \"\"\""
    )
    .unwrap();

    let mut module_body = String::new();
    let mut module_all = Vec::with_capacity(paths.len());

    'skip: for (path, parent, name) in paths {
        if [
            "acosh",   // see rust port
            "acospi",  // see rust port
            "asinh",   // see rust port
            "asinpi",  // see rust port
            "atan2",   // see rust port
            "atan2pi", // see rust port
            "atanh",   // see rust port
            "cbrt",    // see rust port
            "cospi",   // see rust port
            "lgamma",  // see rust port
            "log",     // see rust port
            "log10",   // see rust port
            "log10p1", // see rust port
            // "log1p",   // dynamic n-d array
            "log2",   // see rust port
            "log2p1", // see rust port
            "pow",    // see rust port
            "rsqrt",  // see rust port
            "sincos", // see rust port
            "sinpi",  // see rust port
            "tan",    // see rust port
            "tgamma", // see rust port
        ]
        .contains(&name.as_str())
        {
            println!("| f64 | {name} | ❌ |");
            continue 'skip;
        }
        println!("| f64 | {name} | ✅ |");

        let source = std::fs::read_to_string(&path).unwrap();
        let comment = source
            .lines()
            .next()
            .map(|line| line.strip_prefix("/*").unwrap_or(line).trim());
        let commit = compute_core_math_commit(core_math_path, &path);
        let port = Port::parse(source.as_str(), |include| {
            std::fs::read_to_string(parent.join(include)).unwrap()
        });
        let port = MatchIntoIfs::apply(port);
        let port = LiftImpureExpressions::apply(port);
        let port = SplitSimpleDynamicArray::apply(port);
        let port = ExplicitSeparateElse::apply(port);
        let port = ExplicitBorrowInReadWrite::apply(port);
        let port = ExplicitReturnVariable::apply(port);
        let port = ExplicitControlFlowConditions::apply(port);
        let port = NoVariableShadowing::apply(port);
        let port = NoVariableShadowingWithoutScopes::apply(port);
        let port = ConstantFolder::apply(port);
        let port = LiftConstantTables::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = FlattenConstantArrayIndexing::apply(port);
        let port = DeadCodeElimination::apply(port);
        let port = FoldScopes::apply(port);
        let mut ported = String::new();
        if let Some(comment) = comment {
            write!(ported, "# {comment}\n#\n").unwrap();
        }
        write!(
            ported,
            "\
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/{commit}/src/binary64/{name}/{name}.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}");
        ArrayApiPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        writeln!(module_body, "from .{name} import {name}").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("core_math_array_api")
                .join("float64")
                .join(format!("{name}.py")),
            ported,
        )
        .unwrap();

        let mut tests = String::new();
        write!(
            tests,
            "\
# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

"
        )
        .unwrap();
        writeln!(tests, "from pathlib import Path").unwrap();
        writeln!(tests, "import core_math_pyo3_numpy as pyo3").unwrap();
        writeln!(tests, "import numpy").unwrap();
        writeln!(tests, "import pytest").unwrap();
        writeln!(tests, "from core_math_array_api.float64 import {name}").unwrap();
        writeln!(tests, "from tqdm import tqdm").unwrap();
        if ["hypot"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_binary_float64, get_xp, parse_worst_cases_binary_float64, samples_float64"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    xs = samples_float64(xp)").unwrap();
            writeln!(
                tests,
                "    for x in tqdm(xs, total=xs.size, desc={name:?}):"
            )
            .unwrap();
            writeln!(tests, "        xs1, xs2 = xs, xp.broadcast_to(x, xs.shape)").unwrap();
            writeln!(
                tests,
                "        check_binary_float64(xp, xs1, xs2, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_worst_cases(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    xs1, xs2 = parse_worst_cases_binary_float64(xp, Path(\"core-math-src\", \"core-math\", \"src\", \"binary64\", {name:?}, \"{name}.wc\").read_text().splitlines())").unwrap();
            writeln!(
                tests,
                "    check_binary_float64(xp, xs1, xs2, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "from .utils import BACKENDS, Backend, check_unary_float64, get_xp, parse_worst_cases_unary_float64, samples_float64"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    xs = samples_float64(xp)").unwrap();
            writeln!(
                tests,
                "    check_unary_float64(xp, xs, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
            writeln!(tests, "@pytest.mark.parametrize('backend', BACKENDS)").unwrap();
            writeln!(
                tests,
                "@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_worst_cases(backend: Backend):").unwrap();
            writeln!(tests, "    xp = get_xp(backend)").unwrap();
            writeln!(tests, "    xs = parse_worst_cases_unary_float64(xp, Path(\"core-math-src\", \"core-math\", \"src\", \"binary64\", {name:?}, \"{name}.wc\").read_text().splitlines())").unwrap();
            writeln!(
                tests,
                "    check_unary_float64(xp, xs, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
        }

        fs::write(
            port_path
                .join("tests")
                .join("float64")
                .join(format!("test_{name}_float64.py")),
            tests,
        )
        .unwrap();

        module_all.push(name);
    }

    writeln!(module, "__all__ = {module_all:?}").unwrap();
    module.push('\n');
    module.push_str(module_body.as_str());

    fs::write(
        port_path
            .join("src")
            .join("core_math_array_api")
            .join("float64")
            .join("__init__.py"),
        module,
    )
    .unwrap();
}

trait ArrayApiPortWritable: 'static {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result;
}

impl ArrayApiPortWritable for ExpressionUnit {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_unit(self)
    }
}

impl ArrayApiPortWritable for ExpressionF16 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_f16(self)
    }
}

impl ArrayApiPortWritable for ExpressionF32 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_f32(self)
    }
}

impl ArrayApiPortWritable for ExpressionF64 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_f64(self)
    }
}

impl ArrayApiPortWritable for ExpressionU16 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_u16(self)
    }
}

impl ArrayApiPortWritable for ExpressionU32 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_u32(self)
    }
}

impl ArrayApiPortWritable for ExpressionI32 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_i32(self)
    }
}

impl ArrayApiPortWritable for ExpressionU64 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_u64(self)
    }
}

impl ArrayApiPortWritable for ExpressionI64 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_i64(self)
    }
}

impl ArrayApiPortWritable for ExpressionU128 {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_u128(self)
    }
}

impl ArrayApiPortWritable for ExpressionFloatingException {
    fn write<T: fmt::Write>(&self, port: &mut ArrayApiPort<T>) -> fmt::Result {
        port.write_expression_floating_exception(self)
    }
}

struct ArrayApiPort<'a, T: fmt::Write> {
    writer: &'a mut T,
    constants: VecSet<String>,
    conditions: Vec<String>,
}

impl<'a, T: fmt::Write> ArrayApiPort<'a, T> {
    fn write_any<S: ArrayApiPortWritable>(&mut self, x: &S) -> fmt::Result {
        x.write(self)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    pub fn write<'b>(
        port: &Port,
        export_function: impl Fn(&str) -> Option<&'b str>,
        export_comment: Option<&str>,
        writer: &'a mut T,
    ) -> fmt::Result {
        let mut porter = ArrayApiPort {
            writer,
            constants: VecSet::new(),
            conditions: Vec::new(),
        };

        porter.writer.write_str("import typing\n")?;
        porter.writer.write_str("from .. import utils\n")?;

        for (name, constant) in &port.constants {
            match constant {
                ConstantExpression::F16(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::F16)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_f16(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::F32(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::F32)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_f32(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::F64(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::F64)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_f64(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::U16(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::U16)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_u16(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::U32(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::U32)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_u32(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::I32(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::I32)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_i32(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::U64(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::U64)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_u64(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::I64(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::I64)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_i64(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::U128(x) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(
                        ": typing.Final[utils.Constant[utils.ShapedArray[tuple[()], utils.Device, ",
                    )?;
                    porter.write_type(&Type::U128)?;
                    porter
                        .writer
                        .write_str("]]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_u128(*x)?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableU16(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayU16 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_u16(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableU32(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayU32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_u32(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableI32(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayI32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_i32(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableU64(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayU64 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_u64(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableU128(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayU128 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_u128(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableF16(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayF16 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_f16(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableF32(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayF32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_f32(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
                ConstantExpression::TableF64(array) => {
                    porter.write_identifier(name)?;
                    porter.writer.write_str(": typing.Final[utils.Constant[")?;
                    porter.write_type_for_device(
                        &Type::ArrayF64 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        "utils.Device",
                    )?;
                    porter
                        .writer
                        .write_str("]] = utils.Constant(lambda xp, device, shape=(): ")?;
                    porter.write_array_f64(array.view())?;
                    porter.writer.write_str(")\n")?;
                }
            }
            porter.constants.insert(name.clone());
        }

        for (name, function) in &port.functions {
            let export = export_function(name.as_str());
            porter.writer.write_str("def ")?;
            let mut out_parameters = Vec::with_capacity(1);
            if let Some(name) = export {
                porter.write_identifier(name)?;
                porter
                    .writer
                    .write_str("[Shape: tuple[int, ...], Device: utils.Device](")?;
                match function {
                    Function::Unit { .. } => (),
                    Function::F16 { .. } => out_parameters.push(("out", &Type::F16)),
                    Function::F32 { .. } => out_parameters.push(("out", &Type::F32)),
                    Function::F64 { .. } => out_parameters.push(("out", &Type::F64)),
                    Function::U16 { .. } => out_parameters.push(("out", &Type::U16)),
                    Function::U32 { .. } => out_parameters.push(("out", &Type::U32)),
                    Function::I32 { .. } => out_parameters.push(("out", &Type::I32)),
                    Function::U64 { .. } => out_parameters.push(("out", &Type::U64)),
                    Function::I64 { .. } => out_parameters.push(("out", &Type::I64)),
                    Function::U128 { .. } => out_parameters.push(("out", &Type::U128)),
                    #[expect(clippy::unimplemented)]
                    Function::FloatingException { .. } => {
                        unimplemented!("unsupported exported function return type")
                    }
                }
                let mut reference_param = None;
                match function {
                    Function::Unit { parameters, .. }
                    | Function::F16 { parameters, .. }
                    | Function::F32 { parameters, .. }
                    | Function::F64 { parameters, .. }
                    | Function::U16 { parameters, .. }
                    | Function::U32 { parameters, .. }
                    | Function::I32 { parameters, .. }
                    | Function::U64 { parameters, .. }
                    | Function::I64 { parameters, .. }
                    | Function::U128 { parameters, .. }
                    | Function::FloatingException { parameters, .. } => {
                        let mut i: usize = 0;
                        for (name, ty) in parameters {
                            #[expect(clippy::unimplemented)]
                            if name == "out" {
                                unimplemented!("out parameter name is reserved");
                            }
                            match ty {
                                ty @ (Type::Bool
                                | Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                                | Type::Usize) => {
                                    reference_param.get_or_insert(name.as_str());
                                    if i > 0 {
                                        porter.writer.write_str(", ")?;
                                    }
                                    porter.write_identifier(name)?;
                                    porter.writer.write_str(": ")?;
                                    porter
                                        .writer
                                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                                    porter.write_type(ty)?;
                                    porter.writer.write_char(']')?;
                                    i += 1;
                                }
                                #[expect(clippy::unimplemented)]
                                Type::ArrayU16 { .. }
                                | Type::ArrayU32 { .. }
                                | Type::ArrayI32 { .. }
                                | Type::ArrayU64 { .. }
                                | Type::ArrayU128 { .. }
                                | Type::ArrayF16 { .. }
                                | Type::ArrayF32 { .. }
                                | Type::ArrayF64 { .. }
                                | Type::FloatingException => {
                                    unimplemented!("unsupported exported function parameter type")
                                }
                                Type::Out(ty) => out_parameters.push((name.as_str(), &**ty)),
                            }
                        }
                    }
                }
                porter.writer.write_str(") -> ")?;
                if out_parameters.is_empty() {
                    porter.writer.write_str("None")?;
                } else if out_parameters.len() > 1 {
                    porter.writer.write_str("tuple[")?;
                }
                for (i, (_name, ty)) in out_parameters.iter().enumerate() {
                    if i > 0 {
                        porter.writer.write_str(", ")?;
                    }
                    match *ty {
                        ty @ (Type::Bool
                        | Type::F16
                        | Type::F32
                        | Type::F64
                        | Type::U16
                        | Type::U32
                        | Type::I32
                        | Type::U64
                        | Type::I64
                        | Type::U128
                        | Type::Usize) => {
                            porter
                                .writer
                                .write_str("utils.ShapedArray[Shape, Device, ")?;
                            porter.write_type(ty)?;
                            porter.writer.write_char(']')?;
                        }
                        #[expect(clippy::unimplemented)]
                        Type::ArrayU16 { .. }
                        | Type::ArrayU32 { .. }
                        | Type::ArrayI32 { .. }
                        | Type::ArrayU64 { .. }
                        | Type::ArrayU128 { .. }
                        | Type::ArrayF16 { .. }
                        | Type::ArrayF32 { .. }
                        | Type::ArrayF64 { .. }
                        | Type::FloatingException
                        | Type::Out(_) => {
                            unimplemented!("unsupported exported function parameter type")
                        }
                    }
                }
                if out_parameters.len() > 1 {
                    porter.writer.write_char(']')?;
                }
                porter.writer.write_str(":\n")?;
                if let Some(comment) = export_comment {
                    porter
                        .writer
                        .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                    porter
                        .writer
                        .write_fmt(format_args!("\"\"\"{comment}\"\"\"\n"))?;
                }
                porter
                    .writer
                    .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                porter.writer.write_str("xp = utils.array_namespace(")?;
                match function {
                    Function::Unit { parameters, .. }
                    | Function::F16 { parameters, .. }
                    | Function::F32 { parameters, .. }
                    | Function::F64 { parameters, .. }
                    | Function::U16 { parameters, .. }
                    | Function::U32 { parameters, .. }
                    | Function::I32 { parameters, .. }
                    | Function::U64 { parameters, .. }
                    | Function::I64 { parameters, .. }
                    | Function::U128 { parameters, .. }
                    | Function::FloatingException { parameters, .. } => {
                        let mut i: usize = 0;
                        for (name, ty) in parameters {
                            if !matches!(ty, Type::Out(_)) {
                                if i > 0 {
                                    porter.writer.write_str(", ")?;
                                }
                                porter.write_identifier(name)?;
                                i += 1;
                            }
                        }
                    }
                }
                porter.writer.write_str(")  # type: ignore\n")?;
                porter
                    .writer
                    .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                match function {
                    Function::Unit { parameters, .. }
                    | Function::F16 { parameters, .. }
                    | Function::F32 { parameters, .. }
                    | Function::F64 { parameters, .. }
                    | Function::U16 { parameters, .. }
                    | Function::U32 { parameters, .. }
                    | Function::I32 { parameters, .. }
                    | Function::U64 { parameters, .. }
                    | Function::I64 { parameters, .. }
                    | Function::U128 { parameters, .. }
                    | Function::FloatingException { parameters, .. } => {
                        for (name, ty) in parameters {
                            if !matches!(ty, Type::Out(_)) {
                                porter.write_identifier(name)?;
                                porter.writer.write_str(", ")?;
                            }
                        }
                    }
                }
                porter.writer.write_str("= xp.broadcast_arrays(")?;
                match function {
                    Function::Unit { parameters, .. }
                    | Function::F16 { parameters, .. }
                    | Function::F32 { parameters, .. }
                    | Function::F64 { parameters, .. }
                    | Function::U16 { parameters, .. }
                    | Function::U32 { parameters, .. }
                    | Function::I32 { parameters, .. }
                    | Function::U64 { parameters, .. }
                    | Function::I64 { parameters, .. }
                    | Function::U128 { parameters, .. }
                    | Function::FloatingException { parameters, .. } => {
                        let mut i: usize = 0;
                        for (name, ty) in parameters {
                            if !matches!(ty, Type::Out(_)) {
                                if i > 0 {
                                    porter.writer.write_str(", ")?;
                                }
                                porter.write_identifier(name)?;
                                i += 1;
                            }
                        }
                    }
                }
                porter.writer.write_str(")\n")?;

                #[expect(clippy::unimplemented)]
                let Some(reference_param) = reference_param else {
                    unimplemented!("there must be at least one non-out parameter");
                };

                porter
                    .writer
                    .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                porter.writer.write_str("shape = ")?;
                porter.write_identifier(reference_param)?;
                porter.writer.write_str(".shape\n")?;
                porter
                    .writer
                    .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                porter.writer.write_str("device = ")?;
                porter.write_identifier(reference_param)?;
                porter.writer.write_str(".device\n")?;

                for (name, ty) in &out_parameters {
                    if *name == "out" {
                        continue;
                    }
                    porter
                        .writer
                        .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                    porter.write_identifier(name)?;
                    porter.writer.write_str(" = [xp.zeros(shape, dtype=")?;
                    porter.write_dtype(ty)?;
                    porter.writer.write_str(", device=device)]\n")?;
                }
                porter
                    .writer
                    .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                if matches!(out_parameters.as_slice(), [(name, _), _rest @ ..] if *name == "out") {
                    porter.writer.write_str("out = ")?;
                }
                porter.write_identifier(name)?;
                porter.writer.write_str("_impl(xp, shape, device")?;
                match function {
                    Function::Unit { parameters, .. }
                    | Function::F16 { parameters, .. }
                    | Function::F32 { parameters, .. }
                    | Function::F64 { parameters, .. }
                    | Function::U16 { parameters, .. }
                    | Function::U32 { parameters, .. }
                    | Function::I32 { parameters, .. }
                    | Function::U64 { parameters, .. }
                    | Function::I64 { parameters, .. }
                    | Function::U128 { parameters, .. }
                    | Function::FloatingException { parameters, .. } => {
                        for (name, _ty) in parameters {
                            porter.writer.write_str(", ")?;
                            porter.write_identifier(name)?;
                        }
                    }
                }
                porter.writer.write_str(")\n")?;
                porter
                    .writer
                    .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                porter.writer.write_str("return ")?;
                for (i, (name, _ty)) in out_parameters.iter().enumerate() {
                    if i > 0 {
                        porter.writer.write_str(", ")?;
                    }
                    porter.write_identifier(name)?;
                    if *name != "out" {
                        porter.writer.write_str("[0]")?;
                    }
                }
                if out_parameters.is_empty() {
                    porter.writer.write_str("None")?;
                }
                porter.writer.write_char('\n')?;
                porter.writer.write_str("def ")?;
                porter.write_identifier(name)?;
                porter.writer.write_str("_impl")?;
            } else {
                porter.write_identifier(name)?;
            }
            porter.writer.write_str("[Shape: tuple[int, ...], Device: utils.Device](xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device], shape: Shape, device: Device")?;
            match function {
                Function::Unit { parameters, .. }
                | Function::F16 { parameters, .. }
                | Function::F32 { parameters, .. }
                | Function::F64 { parameters, .. }
                | Function::U16 { parameters, .. }
                | Function::U32 { parameters, .. }
                | Function::I32 { parameters, .. }
                | Function::U64 { parameters, .. }
                | Function::I64 { parameters, .. }
                | Function::U128 { parameters, .. }
                | Function::FloatingException { parameters, .. } => {
                    for (name, ty) in parameters {
                        porter.writer.write_str(", ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(": ")?;
                        let (ty, out) = match ty {
                            Type::Out(ty) => (&**ty, true),
                            ty => (ty, false),
                        };
                        if out {
                            porter.writer.write_str("list[")?;
                        }
                        if matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                                | Type::Usize
                        ) {
                            porter
                                .writer
                                .write_str("utils.ShapedArray[Shape, Device, ")?;
                        }
                        porter.write_type(ty)?;
                        if matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                                | Type::Usize
                        ) {
                            porter.writer.write_char(']')?;
                        }
                        if out {
                            porter.writer.write_char(']')?;
                        }
                    }
                }
            }
            match function {
                Function::Unit {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> None:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                    if statements.is_empty() {
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.writer.write_str("pass\n")?;
                    }
                }
                Function::F16 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::F16)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::F32 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::F32)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::F64 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::F64)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::U16 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::U16)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::U32 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::U32)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::I32 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::I32)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::U64 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::U64)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::I64 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::I64)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::U128 {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter
                        .writer
                        .write_str("utils.ShapedArray[Shape, Device, ")?;
                    porter.write_type(&Type::U128)?;
                    porter.writer.write_str("]:\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                }
                Function::FloatingException {
                    parameters,
                    statements,
                    ..
                } => {
                    porter.writer.write_str(") -> ")?;
                    porter.write_type(&Type::FloatingException)?;
                    porter.writer.write_str(":\n")?;
                    for (name, ty) in parameters {
                        if !matches!(
                            ty,
                            Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128
                        ) {
                            continue;
                        }
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(" = utils._copy_array(xp, ")?;
                        porter.write_identifier(name)?;
                        porter.writer.write_str(")\n")?;
                    }
                    for statement in statements {
                        porter.write_statement(statement, 4)?;
                        porter.writer.write_char('\n')?;
                    }
                    if statements.is_empty() {
                        porter
                            .writer
                            .write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        porter.writer.write_str("pass\n")?;
                    }
                }
            }
            porter.writer.write_char('\n')?;
        }

        Ok(())
    }

    fn write_f16(&mut self, x: f16) -> fmt::Result {
        self.writer.write_str("xp.full(shape, ")?;
        if x.is_nan() {
            self.writer.write_str("float(\"nan\")")?;
        } else if x == f16::INFINITY {
            self.writer.write_str("float(\"inf\")")?;
        } else if x == f16::NEG_INFINITY {
            self.writer.write_str("float(\"-inf\")")?;
        } else {
            self.writer.write_fmt(format_args!("{x:?}"))?;
        }
        self.writer.write_str(", dtype=")?;
        self.write_dtype(&Type::F16)?;
        self.writer.write_str(", device=device)")
    }

    fn write_f32(&mut self, x: f32) -> fmt::Result {
        self.writer.write_str("xp.full(shape, ")?;
        if x.is_nan() {
            self.writer.write_str("float(\"nan\")")?;
        } else if x == f32::INFINITY {
            self.writer.write_str("float(\"inf\")")?;
        } else if x == f32::NEG_INFINITY {
            self.writer.write_str("float(\"-inf\")")?;
        } else {
            self.writer.write_fmt(format_args!("{x:?}"))?;
        }
        self.writer.write_str(", dtype=")?;
        self.write_dtype(&Type::F32)?;
        self.writer.write_str(", device=device)")
    }

    fn write_f64(&mut self, x: f64) -> fmt::Result {
        self.writer.write_str("xp.full(shape, ")?;
        if x.is_nan() {
            self.writer.write_str("float(\"nan\")")?;
        } else if x == f64::INFINITY {
            self.writer.write_str("float(\"inf\")")?;
        } else if x == f64::NEG_INFINITY {
            self.writer.write_str("float(\"-inf\")")?;
        } else {
            self.writer.write_fmt(format_args!("{x:?}"))?;
        }
        self.writer.write_str(", dtype=")?;
        self.write_dtype(&Type::F64)?;
        self.writer.write_str(", device=device)")
    }

    fn write_u16(&mut self, x: u16) -> fmt::Result {
        self.writer
            .write_fmt(format_args!("xp.full(shape, {x}, dtype="))?;
        self.write_dtype(&Type::U16)?;
        self.writer.write_str(", device=device)")
    }

    fn write_u32(&mut self, x: u32) -> fmt::Result {
        self.writer
            .write_fmt(format_args!("xp.full(shape, {x}, dtype="))?;
        self.write_dtype(&Type::U32)?;
        self.writer.write_str(", device=device)")
    }

    fn write_i32(&mut self, x: i32) -> fmt::Result {
        self.writer
            .write_fmt(format_args!("xp.full(shape, {x}, dtype="))?;
        self.write_dtype(&Type::I32)?;
        self.writer.write_str(", device=device)")
    }

    fn write_u64(&mut self, x: u64) -> fmt::Result {
        self.writer
            .write_fmt(format_args!("xp.full(shape, {x}, dtype="))?;
        self.write_dtype(&Type::U64)?;
        self.writer.write_str(", device=device)")
    }

    fn write_i64(&mut self, x: i64) -> fmt::Result {
        self.writer
            .write_fmt(format_args!("xp.full(shape, {x}, dtype="))?;
        self.write_dtype(&Type::I64)?;
        self.writer.write_str(", device=device)")
    }

    fn write_u128(&mut self, x: u128) -> fmt::Result {
        self.writer.write_str("utils.uint128_from_high_low(xp, ")?;
        self.writer.write_fmt(format_args!(
            "xp.full(shape, {h:#016X}, dtype=",
            h = x >> u64::BITS
        ))?;
        self.write_dtype(&Type::U64)?;
        self.writer.write_str(", device=device)")?;
        self.writer.write_str(", ")?;
        self.writer.write_fmt(format_args!(
            "xp.full(shape, {l:#016X}, dtype=",
            l = x & u128::from(u64::MAX)
        ))?;
        self.write_dtype(&Type::U64)?;
        self.writer.write_str(", device=device)")?;
        self.writer.write_char(')')
    }

    fn write_usize(&mut self, x: usize) -> fmt::Result {
        self.writer
            .write_fmt(format_args!("xp.full(shape, {x}, dtype="))?;
        self.write_dtype(&Type::Usize)?;
        self.writer.write_str(", device=device)")
    }

    fn write_bool(&mut self, x: bool) -> fmt::Result {
        self.writer.write_str("xp.full(shape, ")?;
        self.writer.write_str(if x { "True" } else { "False" })?;
        self.writer.write_str(", dtype=")?;
        self.write_dtype(&Type::Bool)?;
        self.writer.write_str(", device=device)")
    }

    fn write_type(&mut self, ty: &Type) -> fmt::Result {
        self.write_type_for_device(ty, "Device")
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_type_for_device(&mut self, ty: &Type, device: &str) -> fmt::Result {
        match ty {
            Type::Bool => self.writer.write_str("utils.bool"),
            Type::F16 => self.writer.write_str("utils.float16"),
            Type::F32 => self.writer.write_str("utils.float32"),
            Type::F64 => self.writer.write_str("utils.float64"),
            Type::U16 => self.writer.write_str("utils.uint16"),
            Type::U32 => self.writer.write_str("utils.uint32"),
            Type::I32 => self.writer.write_str("utils.int32"),
            Type::U64 => self.writer.write_str("utils.uint64"),
            Type::I64 => self.writer.write_str("utils.int64"),
            Type::U128 => self.writer.write_str("utils.uint128"),
            Type::Usize => self.writer.write_str("utils.usize"),
            Type::ArrayU16 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::U16)?;
                self.writer.write_char(']')
            }
            Type::ArrayU32 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::U32)?;
                self.writer.write_char(']')
            }
            Type::ArrayI32 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::I32)?;
                self.writer.write_char(']')
            }
            Type::ArrayU64 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::U64)?;
                self.writer.write_char(']')
            }
            Type::ArrayU128 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::U128)?;
                self.writer.write_char(']')
            }
            Type::ArrayF16 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::F16)?;
                self.writer.write_char(']')
            }
            Type::ArrayF32 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::F32)?;
                self.writer.write_char(']')
            }
            Type::ArrayF64 { shape } => {
                self.writer.write_str("utils.ShapedArray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    self.writer.write_str("int")?;
                    if !shape.is_empty() {
                        self.writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                self.writer.write_str("], ")?;
                self.writer.write_str(device)?;
                self.writer.write_str(", ")?;
                self.write_type(&Type::F64)?;
                self.writer.write_char(']')
            }
            Type::FloatingException => self.writer.write_str("utils.floating_exception"),
            Type::Out(ty) => {
                self.writer.write_str("list[")?;
                self.write_type(ty)?;
                self.writer.write_char(']')
            }
        }
    }

    fn write_dtype(&mut self, ty: &Type) -> fmt::Result {
        match ty {
            Type::Bool => self.writer.write_str("xp.bool"),
            Type::F16 => self.writer.write_str("utils._float16(xp)"),
            Type::F32 => self.writer.write_str("xp.float32"),
            Type::F64 => self.writer.write_str("xp.float64"),
            Type::U16 => self.writer.write_str("xp.uint16"),
            Type::U32 => self.writer.write_str("xp.uint32"),
            Type::I32 => self.writer.write_str("xp.int32"),
            Type::U64 | Type::Usize => self.writer.write_str("xp.uint64"),
            Type::I64 => self.writer.write_str("xp.int64"),
            Type::FloatingException => self.writer.write_str("xp.uint8"),
            #[expect(clippy::unimplemented)]
            Type::U128
            | Type::ArrayU16 { .. }
            | Type::ArrayU32 { .. }
            | Type::ArrayI32 { .. }
            | Type::ArrayU64 { .. }
            | Type::ArrayU128 { .. }
            | Type::ArrayF16 { .. }
            | Type::ArrayF32 { .. }
            | Type::ArrayF64 { .. }
            | Type::Out(_) => unimplemented!("unsupported dtype"),
        }
    }

    fn write_array_u16(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u16, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_u16(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_u16(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_array_u32(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u32, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_u32(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_u32(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_array_i32(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<i32, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_i32(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_i32(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_array_u64(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u64, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_u64(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_u64(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_array_u128(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u128, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_u128(*scalar.into_scalar());
        }

        self.writer.write_str("utils.uint128_stack(xp, [")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_u128(array)?;
        }
        self.writer.write_str("])")?;
        Ok(())
    }

    fn write_array_f16(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<f16, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_f16(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_f16(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_array_f32(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<f32, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_f32(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_f32(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_array_f64(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<f64, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_f64(*scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_array_f64(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_dynamic_array_f64(
        &mut self,
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<ExpressionF64, IxDyn>,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return self.write_expression_f64(scalar.into_scalar());
        }

        self.writer.write_str("xp.stack([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                self.writer.write_str(", ")?;
            }
            self.write_dynamic_array_f64(array)?;
        }
        self.writer.write_str("], axis=0)")?;
        Ok(())
    }

    fn write_identifier(&mut self, name: &str) -> fmt::Result {
        if [
            // Python keywords, from `import keyword; print(keyword.kwlist)`
            "False",
            "None",
            "True",
            "and",
            "as",
            "assert",
            "async",
            "await",
            "break",
            "class",
            "continue",
            "def",
            "del",
            "elif",
            "else",
            "except",
            "finally",
            "for",
            "from",
            "global",
            "if",
            "import",
            "in",
            "is",
            "lambda",
            "nonlocal",
            "not",
            "or",
            "pass",
            "raise",
            "return",
            "try",
            "while",
            "with",
            "yield",
            // public modules
            "array_api",
            "typing",
            "utils",
            // reserved parameter name
            "xp",
            "device",
            "Device",
            "shape",
            "Shape",
        ]
        .contains(&name)
        {
            self.writer.write_str("r_")?;
        }
        self.writer.write_str(name)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_statement<S: TypedExpression + ArrayApiPortWritable>(
        &mut self,
        statement: &PortedStatement<S>,
        indent: usize,
    ) -> fmt::Result {
        match statement {
            PortedStatement::Noop => Ok(()),
            PortedStatement::VariableDeclaration(declaration) => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.write_variable_declaration(declaration)
            }
            PortedStatement::VariableAssignment(assignment) => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.write_variable_assignment(assignment)
            }
            PortedStatement::Scope(statements) => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("if True:  # scope\n")?;
                for statement in statements {
                    self.write_statement(statement, indent + 4)?;
                    self.writer.write_char('\n')?;
                }
                if statements.is_empty() {
                    self.writer
                        .write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    self.writer.write_str("pass\n")?;
                }
                Ok(())
            }
            PortedStatement::Unscoped(statements) => {
                for statement in statements {
                    self.write_statement(statement, indent)?;
                    self.writer.write_char('\n')?;
                }
                Ok(())
            }
            PortedStatement::If {
                condition,
                then,
                r#else,
            } => {
                assert!(r#else.is_none());
                #[expect(clippy::unimplemented)]
                let ExpressionBool::Identifier(condition) = &**condition else {
                    unimplemented!("unsupported condition expression");
                };
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("if ")?;
                if matches!(
                    then.as_slice(),
                    [PortedStatement::Return(_) | PortedStatement::Break]
                ) {
                    self.writer.write_str("xp.all(")?;
                } else {
                    self.writer.write_str("xp.any(")?;
                }
                self.write_identifier(condition)?;
                self.writer.write_str("):\n")?;
                self.conditions.push(condition.clone());
                for statement in then {
                    self.write_statement(statement, indent + 4)?;
                    self.writer.write_char('\n')?;
                }
                if then.is_empty() {
                    self.writer
                        .write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    self.writer.write_str("pass\n")?;
                }
                self.conditions.pop();
                Ok(())
            }
            PortedStatement::Return(expr) => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("return ")?;
                self.writer.write_char('(')?;
                self.write_any(&**expr)?;
                self.writer.write_char(')')
            }
            #[expect(clippy::unimplemented)]
            PortedStatement::MatchI32 { .. } => unimplemented!("unsupported match statement"),
            PortedStatement::Loop(body) => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("while True:\n")?;
                for statement in body {
                    self.write_statement(statement, indent + 4)?;
                    self.writer.write_char('\n')?;
                }
                if body.is_empty() {
                    self.writer
                        .write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    self.writer.write_str("pass\n")?;
                }
                Ok(())
            }
            PortedStatement::FunctionCall { name, arguments } => {
                let mut variables = VecSet::new();
                for arg in arguments {
                    arg.variables(&mut variables);
                }
                let variables: VecSet<_> = variables
                    .into_iter()
                    .filter(|var| !self.constants.contains(*var))
                    .collect();

                self.writer.write_fmt(format_args!("{:indent$}", ""))?;

                let cond = self.conditions.last().cloned();
                if let Some(cond) = &cond {
                    self.writer
                        .write_str("utils._apply_where_unit_with_out(xp, ")?;
                    self.write_identifier(cond)?;
                    self.writer.write_str(", lambda shape")?;
                    for var in &variables {
                        self.writer.write_str(", ")?;
                        self.write_identifier(var)?;
                    }
                    self.writer.write_str(": ")?;
                }

                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')?;

                if cond.is_some() {
                    self.writer.write_str(", ..., shape=shape")?;
                    for var in variables {
                        self.writer.write_str(", ")?;
                        self.write_identifier(var)?;
                        self.writer.write_char('=')?;
                        self.write_identifier(var)?;
                    }
                    self.writer.write_char(')')?;
                }

                Ok(())
            }
            PortedStatement::Print { format, arguments } => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("print(\"")?;
                for msg in format {
                    self.writer.write_str(msg)?;
                }
                self.writer.write_str("\"")?;
                if !arguments.is_empty() {
                    self.writer.write_str(" % (")?;
                    for (i, arg) in arguments.iter().enumerate() {
                        if i > 0 {
                            self.writer.write_str(", ")?;
                        }
                        self.write_any_expression(arg)?;
                    }
                    self.writer.write_char(')')?;
                }
                self.writer.write_str(", end='')")
            }
            PortedStatement::Break => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("break")
            }
            PortedStatement::Panic => {
                self.writer.write_fmt(format_args!("{:indent$}", ""))?;
                self.writer.write_str("raise RuntimeError()")
            }
        }
    }

    fn write_variable_declaration(&mut self, declaration: &VariableDeclaration) -> fmt::Result {
        let VariableDeclaration { name, ty } = declaration;
        self.write_identifier(name)?;
        self.writer.write_str(": ")?;
        let (ty, out) = if let Type::Out(ty) = ty {
            (&**ty, true)
        } else {
            (ty, false)
        };
        if out {
            self.writer.write_str("list[")?;
        }
        match ty {
            Type::Bool
            | Type::F16
            | Type::F32
            | Type::F64
            | Type::U16
            | Type::U32
            | Type::I32
            | Type::U64
            | Type::I64
            | Type::U128
            | Type::Usize
            | Type::FloatingException => {
                self.writer.write_str("utils.ShapedArray[Shape, Device, ")?;
                self.write_type(ty)?;
                if out {
                    self.writer.write_char(']')?;
                }
                self.writer.write_char(']')?;
                if out {
                    Ok(())
                } else if matches!(ty, Type::U128) {
                    self.writer
                        .write_str(" = utils.uint128_zero(xp, shape, device)")
                } else if matches!(ty, Type::Bool) && name.starts_with("break") {
                    // TODO: this needs to be initialised to true
                    self.writer.write_str(" = xp.ones(shape, dtype=")?;
                    self.write_dtype(ty)?;
                    self.writer.write_str(", device=device)")
                } else {
                    self.writer.write_str(" = xp.zeros(shape, dtype=")?;
                    self.write_dtype(ty)?;
                    self.writer.write_str(", device=device)")
                }
            }
            #[expect(clippy::unimplemented)]
            Type::ArrayF16 { .. }
            | Type::ArrayF32 { .. }
            | Type::ArrayF64 { .. }
            | Type::ArrayU16 { .. }
            | Type::ArrayU32 { .. }
            | Type::ArrayI32 { .. }
            | Type::ArrayU64 { .. }
            | Type::ArrayU128 { .. } => unimplemented!("n-d assignment"),
            #[expect(clippy::unimplemented)]
            Type::Out(_) => unimplemented!("unsupported multi-out variable type"),
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_variable_assignment(&mut self, assignment: &VariableAssignment) -> fmt::Result {
        let (name, expr, out) = match assignment {
            VariableAssignment::Normal { name, expr } => (name, expr, false),
            VariableAssignment::Out { name, expr } => (name, expr, true),
        };

        self.write_identifier(name)?;
        if out {
            self.writer.write_str("[0]")?;
        }
        self.writer.write_str(" = ")?;

        if let AnyExpression::U32(ExpressionU32::PostDecrement(name)) = &**expr {
            assert!(!out);

            let cond = self.conditions.last().cloned();
            if let Some(cond) = &cond {
                self.writer.write_str("utils._apply_where_else(xp, ")?;
                self.write_identifier(cond)?;
                self.writer.write_str(", lambda ")?;
                self.write_identifier(name)?;
                self.writer.write_str(": ")?;
                self.write_identifier(name)?;
                self.writer.write_str(" + 1, lambda ")?;
                self.write_identifier(name)?;
                self.writer.write_str(": ")?;
                self.write_identifier(name)?;
                self.writer.write_str(", ..., ")?;
                self.write_identifier(name)?;
                self.writer.write_char('=')?;
            } else {
                self.writer.write_char('(')?;
            }

            self.writer.write_char('(')?;
            self.write_identifier(name)?;
            self.writer.write_str(" := ")?;

            if cond.is_some() {
                self.writer.write_str("utils._assign_pre_decrement(xp, ")?;
            }
            self.write_identifier(name)?;
            if let Some(cond) = &cond {
                self.writer.write_str(", ")?;
                self.write_identifier(cond)?;
                self.writer.write_char(')')?;
            } else {
                self.writer.write_str(" - 1")?;
            }
            self.writer.write_char(')')?;

            return if cond.is_some() {
                self.writer.write_char(')')
            } else {
                self.writer.write_str(" + 1)")
            };
        } else if let AnyExpression::I32(ExpressionI32::PreDecrement(name)) = &**expr {
            assert!(!out);

            self.writer.write_char('(')?;
            self.write_identifier(name)?;
            self.writer.write_str(" := ")?;
            let cond = self.conditions.last().cloned();
            if cond.is_some() {
                self.writer.write_str("utils._assign_pre_decrement(xp, ")?;
            }
            self.write_identifier(name)?;
            if let Some(cond) = &cond {
                self.writer.write_str(", ")?;
                self.write_identifier(cond)?;
                self.writer.write_char(')')?;
            } else {
                self.writer.write_str(" - 1")?;
            }
            return self.writer.write_char(')');
        } else if let AnyExpression::I32(ExpressionI32::PostIncrement(name)) = &**expr {
            assert!(!out);

            let cond = self.conditions.last().cloned();
            if let Some(cond) = &cond {
                self.writer.write_str("utils._apply_where_else(xp, ")?;
                self.write_identifier(cond)?;
                self.writer.write_str(", lambda ")?;
                self.write_identifier(name)?;
                self.writer.write_str(": ")?;
                self.write_identifier(name)?;
                self.writer.write_str(" - 1, lambda ")?;
                self.write_identifier(name)?;
                self.writer.write_str(": ")?;
                self.write_identifier(name)?;
                self.writer.write_str(", ..., ")?;
                self.write_identifier(name)?;
                self.writer.write_char('=')?;
            } else {
                self.writer.write_char('(')?;
            }

            self.writer.write_char('(')?;
            self.write_identifier(name)?;
            self.writer.write_str(" := ")?;

            if cond.is_some() {
                self.writer.write_str("utils._assign_pre_increment(xp, ")?;
            }
            self.write_identifier(name)?;
            if let Some(cond) = &cond {
                self.writer.write_str(", ")?;
                self.write_identifier(cond)?;
                self.writer.write_char(')')?;
            } else {
                self.writer.write_str(" + 1")?;
            }
            self.writer.write_char(')')?;

            return if cond.is_some() {
                self.writer.write_char(')')
            } else {
                self.writer.write_str(" - 1)")
            };
        } else if let AnyExpression::I32(ExpressionI32::PostDecrement(name)) = &**expr {
            assert!(!out);

            let cond = self.conditions.last().cloned();
            if let Some(cond) = &cond {
                self.writer.write_str("utils._apply_where_else(xp, ")?;
                self.write_identifier(cond)?;
                self.writer.write_str("lambda ")?;
                self.write_identifier(name)?;
                self.writer.write_str(": ")?;
                self.write_identifier(name)?;
                self.writer.write_str(" + 1, lambda ")?;
                self.write_identifier(name)?;
                self.writer.write_str(": ")?;
                self.write_identifier(name)?;
                self.writer.write_str(", ..., ")?;
                self.write_identifier(name)?;
                self.writer.write_char('=')?;
            } else {
                self.writer.write_char('(')?;
            }

            self.writer.write_char('(')?;
            self.write_identifier(name)?;
            self.writer.write_str(" := ")?;

            if cond.is_some() {
                self.writer.write_str("utils._assign_pre_decrement(xp, ")?;
            }
            self.write_identifier(name)?;
            if let Some(cond) = &cond {
                self.writer.write_str(", ")?;
                self.write_identifier(cond)?;
                self.writer.write_char(')')?;
            } else {
                self.writer.write_str(" - 1")?;
            }
            self.writer.write_char(')')?;

            return if cond.is_some() {
                self.writer.write_char(')')
            } else {
                self.writer.write_str(" + 1)")
            };
        }

        let mut variables = VecSet::new();
        expr.variables(&mut variables);
        let variables: VecSet<_> = variables
            .into_iter()
            .filter(|var| !self.constants.contains(*var))
            .collect();

        let cond = if matches!(
            &**expr,
            AnyExpression::F64(ExpressionF64::AsMut(_))
                | AnyExpression::I32(ExpressionI32::AsMut(_))
                | AnyExpression::U64(ExpressionU64::AsMut(_))
                | AnyExpression::I64(ExpressionI64::AsMut(_))
                | AnyExpression::U128(ExpressionU128::AsMut(_))
                | AnyExpression::TableF16(_)
                | AnyExpression::TableF32(_)
                | AnyExpression::TableF64(_)
                | AnyExpression::TableU16(_)
                | AnyExpression::TableU32(_)
                | AnyExpression::TableI32(_)
                | AnyExpression::TableU64(_)
                | AnyExpression::TableU128(_)
        ) {
            None
        } else {
            self.conditions.last().cloned()
        };
        if let Some(cond) = &cond {
            self.writer.write_str("utils._apply_where_with_out(xp, ")?;
            self.write_identifier(cond)?;
            self.writer.write_str(", lambda shape")?;
            for var in &variables {
                self.writer.write_str(", ")?;
                self.write_identifier(var)?;
            }
            self.writer.write_str(": ")?;
        }
        self.write_any_expression(expr)?;
        if cond.is_some() {
            self.writer.write_str(", ")?;
            self.write_identifier(name)?;
            if out {
                self.writer.write_str("[0]")?;
            }
            self.writer.write_str(", ..., shape=shape")?;
            for var in variables {
                self.writer.write_str(", ")?;
                self.write_identifier(var)?;
                self.writer.write_char('=')?;
                self.write_identifier(var)?;
            }
            self.writer.write_char(')')?;
        }

        Ok(())
    }

    fn write_any_expression(&mut self, expr: &AnyExpression) -> fmt::Result {
        match expr {
            AnyExpression::Bool(expr) => self.write_expression_bool(expr),
            AnyExpression::F16(expr) => self.write_expression_f16(expr),
            AnyExpression::F32(expr) => self.write_expression_f32(expr),
            AnyExpression::F64(expr) => self.write_expression_f64(expr),
            AnyExpression::U16(expr) => self.write_expression_u16(expr),
            AnyExpression::U32(expr) => self.write_expression_u32(expr),
            AnyExpression::I32(expr) => self.write_expression_i32(expr),
            AnyExpression::U64(expr) => self.write_expression_u64(expr),
            AnyExpression::I64(expr) => self.write_expression_i64(expr),
            AnyExpression::U128(expr) => self.write_expression_u128(expr),
            AnyExpression::Usize(expr) => self.write_expression_usize(expr),
            AnyExpression::TableF16(expr) => self.write_expression_table_f16(expr),
            AnyExpression::TableF32(expr) => self.write_expression_table_f32(expr),
            AnyExpression::TableF64(expr) => self.write_expression_table_f64(expr),
            AnyExpression::TableU16(expr) => self.write_expression_table_u16(expr),
            AnyExpression::TableU32(expr) => self.write_expression_table_u32(expr),
            AnyExpression::TableI32(expr) => self.write_expression_table_i32(expr),
            AnyExpression::TableU64(expr) => self.write_expression_table_u64(expr),
            AnyExpression::TableU128(expr) => self.write_expression_table_u128(expr),
            AnyExpression::FloatingException(expr) => {
                self.write_expression_floating_exception(expr)
            }
        }
    }

    fn write_expression_unit(&mut self, expr: &ExpressionUnit) -> fmt::Result {
        match expr {
            ExpressionUnit::Unit => self.writer.write_str("None"),
            ExpressionUnit::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f16(&mut self, expr: &ExpressionF16) -> fmt::Result {
        match expr {
            ExpressionF16::Constant(value) => self.write_f16(*value),
            ExpressionF16::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionF16::F16FromBits(expr) => {
                self.writer
                    .write_str("utils._view_uint16_as_float16(xp, ")?;
                self.write_expression_u16(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF16::F32AsF16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F16)?;
                self.writer.write_char(')')
            }
            ExpressionF16::F64AsF16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F16)?;
                self.writer.write_char(')')
            }
            ExpressionF16::I32AsF16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F16)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_f16(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_f16(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_f16(right)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_f16(right)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_f16(right)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Divide { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") / (")?;
                self.write_expression_f16(right)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_f16(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionF16::Negate(expr) => {
                self.writer.write_str("-(")?;
                self.write_expression_f16(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF16::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f32(&mut self, expr: &ExpressionF32) -> fmt::Result {
        match expr {
            ExpressionF32::Constant(value) => self.write_f32(*value),
            ExpressionF32::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionF32::F32FromBits(expr) => {
                self.writer
                    .write_str("utils._view_uint32_as_float32(xp, ")?;
                self.write_expression_u32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::F32FromF16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F32)?;
                self.writer.write_char(')')
            }
            ExpressionF32::F64AsF32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F32)?;
                self.writer.write_char(')')
            }
            ExpressionF32::U32AsF32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F32)?;
                self.writer.write_char(')')
            }
            ExpressionF32::I32AsF32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F32)?;
                self.writer.write_char(')')
            }
            ExpressionF32::I64AsF32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F32)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Divide { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") / (")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::FusedMultiplyAdd { a, b, c } => {
                self.writer.write_str("utils.mul_add_float32(xp, ")?;
                self.write_expression_f32(a)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(b)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(c)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Copysign { left, right } => {
                self.writer.write_str("xp.copysign(")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::FMin { left, right } => {
                // fmin ignores NaNs
                self.writer.write_str("utils._fmin(xp, ")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::FMax { left, right } => {
                // fmax ignores NaNs
                self.writer.write_str("utils._fmax(xp, ")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_f32(right)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Negate(expr) => {
                self.writer.write_str("-(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Sqrt(expr) => {
                self.writer.write_str("xp.sqrt(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Abs(expr) => {
                self.writer.write_str("xp.abs(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Floor(expr) => {
                self.writer.write_str("xp.floor(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::RoundTiesEven(expr) => {
                self.writer.write_str("xp.round(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::RoundTiesAwayFromZero(expr) => {
                self.writer
                    .write_str("utils.round_ties_away_from_zero_float32(xp, ")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF32::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_f32(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionF32::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f64(&mut self, expr: &ExpressionF64) -> fmt::Result {
        match expr {
            ExpressionF64::Constant(value) => self.write_f64(*value),
            ExpressionF64::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionF64::AsMut(name) => {
                self.writer.write_char('[')?;
                self.write_identifier(name)?;
                self.writer.write_char(']')
            }
            ExpressionF64::Deref(name) => {
                self.write_identifier(name)?;
                self.writer.write_str("[0]")
            }
            ExpressionF64::F64FromBits(expr) => {
                self.writer
                    .write_str("utils._view_uint64_as_float64(xp, ")?;
                self.write_expression_u64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::F64FromF16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F64)?;
                self.writer.write_char(')')
            }
            ExpressionF64::F64FromF32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F64)?;
                self.writer.write_char(')')
            }
            ExpressionF64::F64FromI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F64)?;
                self.writer.write_char(')')
            }
            ExpressionF64::U64AsF64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F64)?;
                self.writer.write_char(')')
            }
            ExpressionF64::I64AsF64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::F64)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Negate(expr) => {
                self.writer.write_str("-(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Sqrt(expr) => {
                self.writer.write_str("xp.sqrt(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Abs(expr) => {
                self.writer.write_str("xp.abs(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Floor(expr) => {
                self.writer.write_str("xp.floor(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::RoundTiesEven(expr) => {
                self.writer.write_str("xp.round(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::RoundTiesAwayFromZero(expr) => {
                self.writer
                    .write_str("utils.round_ties_away_from_zero_float64(xp, ")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_f64(right)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Divide { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") / (")?;
                self.write_expression_f64(right)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_f64(right)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_f64(right)?;
                self.writer.write_char(')')
            }
            ExpressionF64::FusedMultiplyAdd { a, b, c } => {
                self.writer.write_str("utils.mul_add_float64(xp, ")?;
                self.write_expression_f64(a)?;
                self.writer.write_str(", ")?;
                self.write_expression_f64(b)?;
                self.writer.write_str(", ")?;
                self.write_expression_f64(c)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Copysign { left, right } => {
                self.writer.write_str("xp.copysign(")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_f64(right)?;
                self.writer.write_char(')')
            }
            ExpressionF64::FMax { left, right } => {
                // fmax ignores NaNs
                self.writer.write_str("utils._fmax(xp, ")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_f64(right)?;
                self.writer.write_char(')')
            }
            ExpressionF64::LoadExponent { x, exp } => {
                self.writer.write_str("utils._ldexp_float64(xp, ")?;
                self.write_expression_f64(x)?;
                self.writer.write_str(", ")?;
                self.write_expression_i32(exp)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_f64(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionF64::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_f64(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_f64(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionF64::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    fn write_expression_u16(&mut self, expr: &ExpressionU16) -> fmt::Result {
        match expr {
            ExpressionU16::Constant(value) => self.write_u16(*value),
            ExpressionU16::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer
                        .write_str("utils.Constant.eval(xp, shape, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionU16::U32AsU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U16)?;
                self.writer.write_char(')')
            }
            ExpressionU16::I32AsU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U16)?;
                self.writer.write_char(')')
            }
            ExpressionU16::F16ToBits(expr) => {
                self.writer
                    .write_str("utils._view_float16_as_uint16(xp, ")?;
                self.write_expression_f16(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU16::BinaryAnd { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") & (")?;
                self.write_expression_u16(right)?;
                self.writer.write_char(')')
            }
            ExpressionU16::BinaryOr { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") | (")?;
                self.write_expression_u16(right)?;
                self.writer.write_char(')')
            }
            ExpressionU16::BinaryXor { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") ^ (")?;
                self.write_expression_u16(right)?;
                self.writer.write_char(')')
            }
            ExpressionU16::ShiftLeft { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") << (")?;
                self.write_expression_u16(right)?;
                self.writer.write_char(')')
            }
            ExpressionU16::ShiftRight { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") >> (")?;
                self.write_expression_u16(right)?;
                self.writer.write_char(')')
            }
            ExpressionU16::Modulo { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") % (")?;
                self.write_expression_u16(right)?;
                self.writer.write_char(')')
            }
            ExpressionU16::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_u16(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionU16::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u32(&mut self, expr: &ExpressionU32) -> fmt::Result {
        match expr {
            ExpressionU32::Constant(value) => self.write_u32(*value),
            ExpressionU32::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionU32::U32FromBool(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_bool(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U32)?;
                self.writer.write_char(')')
            }
            ExpressionU32::U32FromU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U32)?;
                self.writer.write_char(')')
            }
            ExpressionU32::I32AsU32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U32)?;
                self.writer.write_char(')')
            }
            ExpressionU32::F32ToBits(expr) => {
                self.writer
                    .write_str("utils._view_float32_as_uint32(xp, ")?;
                self.write_expression_f32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::F32AsU32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U32)?;
                self.writer.write_char(')')
            }
            ExpressionU32::F64AsU32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U32)?;
                self.writer.write_char(')')
            }
            ExpressionU32::U64AsU32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U32)?;
                self.writer.write_char(')')
            }
            ExpressionU32::BinaryNot(expr) => {
                self.writer.write_str("~(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::BinaryAnd { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") & (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::BinaryOr { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") | (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::BinaryXor { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") ^ (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::ShiftLeft { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") << (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::ShiftRight { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") >> (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            #[expect(clippy::unimplemented)]
            ExpressionU32::PostDecrement(_) => unimplemented!("nested post decrement"),
            ExpressionU32::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::Divide { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") // (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::Modulo { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") % (")?;
                self.write_expression_u32(right)?;
                self.writer.write_char(')')
            }
            ExpressionU32::WrappingNegate(expr) => {
                self.writer.write_str("-(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_u32(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_u32(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionU32::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_u32(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionU32::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
            ExpressionU32::CountLeadingZerosU32(expr) => {
                self.writer
                    .write_str("utils.count_leading_zeros_uint32(xp, ")?;
                self.write_expression_u32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::CountLeadingZerosU64(expr) => {
                self.writer
                    .write_str("utils.count_leading_zeros_uint64(xp, ")?;
                self.write_expression_u64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::CountTrailingZerosU32(expr) => {
                self.writer
                    .write_str("utils.count_trailing_zeros_uint32(xp, ")?;
                self.write_expression_u32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::CountTrailingZerosU64(expr) => {
                self.writer
                    .write_str("utils.count_trailing_zeros_uint64(xp, ")?;
                self.write_expression_u64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU32::CountOnesU32(expr) => {
                self.writer.write_str("utils._bitwise_count(xp, ")?;
                self.write_expression_u32(expr)?;
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_i32(&mut self, expr: &ExpressionI32) -> fmt::Result {
        match expr {
            ExpressionI32::Constant(value) => self.write_i32(*value),
            ExpressionI32::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer
                        .write_str("utils.Constant.eval(xp, shape, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionI32::AsMut(name) => {
                self.writer.write_char('[')?;
                self.write_identifier(name)?;
                self.writer.write_char(']')
            }
            ExpressionI32::Deref(name) => {
                self.write_identifier(name)?;
                self.writer.write_str("[0]")
            }
            ExpressionI32::U32AsI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::U64AsI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::I64AsI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::U128AsI32(expr) => {
                self.writer.write_str("utils.uint128_as_int32(xp, ")?;
                self.write_expression_u128(expr)?;
                self.writer.write_char(')')
            }
            ExpressionI32::I32FromBool(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_bool(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::I32FromU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::F32AsI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::F64AsI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I32)?;
                self.writer.write_char(')')
            }
            ExpressionI32::BinaryNot(expr) => {
                self.writer.write_str("~(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionI32::BinaryAnd { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") & (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::BinaryOr { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") | (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::BinaryXor { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") ^ (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::ShiftLeft { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") << (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::ShiftRight { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") >> (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            #[expect(clippy::unimplemented)]
            ExpressionI32::PreDecrement(_) => unimplemented!("nested pre decrement"),
            #[expect(clippy::unimplemented)]
            ExpressionI32::PostIncrement(_) => unimplemented!("nested post increment"),
            #[expect(clippy::unimplemented)]
            ExpressionI32::PostDecrement(_) => unimplemented!("nested post decrement"),
            ExpressionI32::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Divide { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") // (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Modulo { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") % (")?;
                self.write_expression_i32(right)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Negate(expr) => {
                self.writer.write_str("-(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_i32(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_i32(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionI32::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_i32(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionI32::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u64(&mut self, expr: &ExpressionU64) -> fmt::Result {
        match expr {
            ExpressionU64::Constant(value) => self.write_u64(*value),
            ExpressionU64::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionU64::AsMut(name) => {
                self.writer.write_char('[')?;
                self.write_identifier(name)?;
                self.writer.write_char(']')
            }
            ExpressionU64::Deref(name) => {
                self.write_identifier(name)?;
                self.writer.write_str("[0]")
            }
            ExpressionU64::F64ToBits(expr) => {
                self.writer
                    .write_str("utils._view_float64_as_uint64(xp, ")?;
                self.write_expression_f64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU64::I32AsU64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionU64::I64AsU64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionU64::F64AsU64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionU64::U64FromBool(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_bool(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionU64::U64FromU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionU64::U64FromU32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionU64::U128AsU64(expr) => {
                self.writer.write_str("utils.uint128_as_uint64(xp, ")?;
                self.write_expression_u128(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU64::ShiftLeft { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") << (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::ShiftRight { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") >> (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::BinaryNot(expr) => {
                self.writer.write_str("~(")?;
                self.write_expression_u64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU64::BinaryAnd { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") & (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::BinaryOr { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") | (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::BinaryXor { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") ^ (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::Divide { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") // (")?;
                self.write_expression_u64(right)?;
                self.writer.write_char(')')
            }
            ExpressionU64::Index { table, index } => {
                self.writer.write_str("utils._index_array(xp, ")?;
                self.write_expression_table_u64(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionU64::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_u64(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_u64(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionU64::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_i64(&mut self, expr: &ExpressionI64) -> fmt::Result {
        match expr {
            ExpressionI64::Constant(value) => self.write_i64(*value),
            ExpressionI64::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionI64::AsMut(name) => {
                self.writer.write_char('[')?;
                self.write_identifier(name)?;
                self.writer.write_char(']')
            }
            ExpressionI64::Deref(name) => {
                self.write_identifier(name)?;
                self.writer.write_str("[0]")
            }
            ExpressionI64::I64FromBool(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_bool(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I64)?;
                self.writer.write_char(')')
            }
            ExpressionI64::I64FromU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I64)?;
                self.writer.write_char(')')
            }
            ExpressionI64::I64FromI32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I64)?;
                self.writer.write_char(')')
            }
            ExpressionI64::I64FromU32(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I64)?;
                self.writer.write_char(')')
            }
            ExpressionI64::U64AsI64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I64)?;
                self.writer.write_char(')')
            }
            ExpressionI64::F64AsI64(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_f64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::I64)?;
                self.writer.write_char(')')
            }
            ExpressionI64::BinaryAnd { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") & (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::BinaryOr { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") | (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::BinaryXor { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") ^ (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::ShiftLeft { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") << (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::ShiftRight { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") >> (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::Subtract { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") - (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_i64(right)?;
                self.writer.write_char(')')
            }
            ExpressionI64::Negate(expr) => {
                self.writer.write_str("-(")?;
                self.write_expression_i64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionI64::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_i64(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_i64(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionI64::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u128(&mut self, expr: &ExpressionU128) -> fmt::Result {
        match expr {
            ExpressionU128::Constant(value) => self.write_u128(*value),
            ExpressionU128::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionU128::AsMut(name) => {
                self.writer.write_char('[')?;
                self.write_identifier(name)?;
                self.writer.write_char(']')
            }
            ExpressionU128::Deref(name) => {
                self.write_identifier(name)?;
                self.writer.write_str("[0]")
            }
            ExpressionU128::I32AsU128(expr) => {
                self.writer.write_str("utils.int32_as_uint128(xp, ")?;
                self.write_expression_i32(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU128::I64AsU128(expr) => {
                self.writer.write_str("utils.int64_as_uint128(xp, ")?;
                self.write_expression_i64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU128::U128FromU64(expr) => {
                self.writer.write_str("utils.uint128_from_uint64(xp, ")?;
                self.write_expression_u64(expr)?;
                self.writer.write_char(')')
            }
            ExpressionU128::BinaryAnd { left, right } => {
                self.writer.write_str("utils.uint128_bitwise_and(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::BinaryOr { left, right } => {
                self.writer.write_str("utils.uint128_bitwise_or(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::BinaryXor { left, right } => {
                self.writer.write_str("utils.uint128_bitwise_xor(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::ShiftLeft { left, right } => {
                self.writer.write_str("utils.uint128_shift_left(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::ShiftRight { left, right } => {
                self.writer.write_str("utils.uint128_shift_right(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::Add { left, right } => {
                self.writer.write_str("utils.uint128_add(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::Subtract { left, right } => {
                self.writer.write_str("utils.uint128_subtract(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::Multiply { left, right } => {
                self.writer.write_str("utils.uint128_multiply(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionU128::Index { table, index } => {
                self.writer.write_str("utils._index_array_uint128(xp, ")?;
                self.write_expression_table_u128(table)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(index)?;
                self.writer.write_char(')')
            }
            ExpressionU128::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("utils.uint128_where(xp, ")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(r#else)?;
                self.writer.write_char(')')
            }
            ExpressionU128::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }

    fn write_expression_usize(&mut self, expr: &ExpressionUsize) -> fmt::Result {
        match expr {
            ExpressionUsize::Constant(value) => self.write_usize(*value),
            ExpressionUsize::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionUsize::UsizeFromU16(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u16(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionUsize::U32AsUsize(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_u32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionUsize::I32AsUsize(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i32(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionUsize::U64AsUsize(expr) => self.write_expression_u64(expr),
            ExpressionUsize::I64AsUsize(expr) => {
                self.writer.write_str("xp.astype(")?;
                self.write_expression_i64(expr)?;
                self.writer.write_str(", ")?;
                self.write_dtype(&Type::U64)?;
                self.writer.write_char(')')
            }
            ExpressionUsize::Add { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_usize(left)?;
                self.writer.write_str(") + (")?;
                self.write_expression_usize(right)?;
                self.writer.write_char(')')
            }
            ExpressionUsize::Multiply { left, right } => {
                self.writer.write_char('(')?;
                self.write_expression_usize(left)?;
                self.writer.write_str(") * (")?;
                self.write_expression_usize(right)?;
                self.writer.write_char(')')
            }
            ExpressionUsize::Conditional {
                condition,
                then,
                r#else,
            } => {
                self.writer.write_str("xp.where(")?;
                self.write_expression_bool(condition)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(then)?;
                self.writer.write_str(", ")?;
                self.write_expression_usize(r#else)?;
                self.writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_bool(&mut self, expr: &ExpressionBool) -> fmt::Result {
        match expr {
            ExpressionBool::Constant(value) => self.write_bool(*value),
            ExpressionBool::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionBool::Not(expr) => {
                self.writer.write_str("~(")?;
                self.write_expression_bool(expr)?;
                self.writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::F16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_f16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::F32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_f32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::F64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_f64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::U16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_u16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::U32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_u32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::I32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_i32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::U64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_u64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::I64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") > (")?;
                self.write_expression_i64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Greater(Comparison::U128 { left, right }) => {
                self.writer.write_str("utils.uint128_greater(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::F16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_f16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::F32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_f32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::F64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_f64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::U16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_u16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::U32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_u32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::I32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_i32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::U64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_u64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::I64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") >= (")?;
                self.write_expression_i64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::U128 { left, right }) => {
                self.writer.write_str("utils.uint128_greater_equal(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::F16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_f16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::F32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_f32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::F64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_f64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::U16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_u16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::U32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_u32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::I32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_i32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::U64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_u64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::I64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") < (")?;
                self.write_expression_i64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::U128 { left, right }) => {
                self.writer.write_str("utils.uint128_less(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::F16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_f16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::F32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_f32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::F64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_f64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::U16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_u16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::U32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_u32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::I32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_i32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::U64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_u64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::I64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") <= (")?;
                self.write_expression_i64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::U128 { left, right }) => {
                self.writer.write_str("utils.uint128_less_equal(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::F16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_f16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::F32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_f32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::F64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_f64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::U16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_u16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::U32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_u32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::I32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_i32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::U64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_u64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::I64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") == (")?;
                self.write_expression_i64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::U128 { left, right }) => {
                self.writer.write_str("utils.uint128_equal(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::F16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f16(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_f16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::F32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f32(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_f32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::F64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_f64(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_f64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::U16 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u16(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_u16(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::U32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u32(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_u32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::I32 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i32(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_i32(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::U64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_u64(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_u64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::I64 { left, right }) => {
                self.writer.write_str("utils._cast_bool(xp, (")?;
                self.write_expression_i64(left)?;
                self.writer.write_str(") != (")?;
                self.write_expression_i64(right)?;
                self.writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::U128 { left, right }) => {
                self.writer.write_str("utils.uint128_not_equal(xp, ")?;
                self.write_expression_u128(left)?;
                self.writer.write_str(", ")?;
                self.write_expression_u128(right)?;
                self.writer.write_char(')')
            }
            ExpressionBool::LogicalAnd { lhs, rhs } => {
                self.writer.write_char('(')?;
                self.write_expression_bool(lhs)?;
                self.writer.write_str(") & (")?;
                self.write_expression_bool(rhs)?;
                self.writer.write_char(')')
            }
            ExpressionBool::LogicalOr { lhs, rhs } => {
                self.writer.write_char('(')?;
                self.write_expression_bool(lhs)?;
                self.writer.write_str(") | (")?;
                self.write_expression_bool(rhs)?;
                self.writer.write_char(')')
            }
            ExpressionBool::LogicalXor { lhs, rhs } => {
                self.writer.write_char('(')?;
                self.write_expression_bool(lhs)?;
                self.writer.write_str(") ^ (")?;
                self.write_expression_bool(rhs)?;
                self.writer.write_char(')')
            }
            ExpressionBool::Likely(expr) | ExpressionBool::Unlikely(expr) => {
                self.write_expression_bool(expr)
            }
        }
    }

    fn write_expression_table_u16(&mut self, expr: &ExpressionTableU16) -> fmt::Result {
        match expr {
            ExpressionTableU16::Constant(value) => self.write_array_u16(value.view()),
            ExpressionTableU16::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableU16::Index { .. } => unimplemented!("n-d index"),
        }
    }

    fn write_expression_table_u32(&mut self, expr: &ExpressionTableU32) -> fmt::Result {
        match expr {
            ExpressionTableU32::Constant(value) => self.write_array_u32(value.view()),
            ExpressionTableU32::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableU32::Index { .. } => unimplemented!("n-d index"),
        }
    }

    fn write_expression_table_i32(&mut self, expr: &ExpressionTableI32) -> fmt::Result {
        match expr {
            ExpressionTableI32::Constant(value) => self.write_array_i32(value.view()),
            ExpressionTableI32::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableI32::Index { .. } => unimplemented!("n-d index"),
        }
    }

    fn write_expression_table_u64(&mut self, expr: &ExpressionTableU64) -> fmt::Result {
        match expr {
            ExpressionTableU64::Constant(value) => self.write_array_u64(value.view()),
            ExpressionTableU64::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionTableU64::TableF64ToBits(table) => {
                self.writer.write_str("_view_float64_as_uint64(")?;
                self.write_expression_table_f64(table)?;
                self.writer.write_char(')')
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableU64::Index { .. } => unimplemented!("n-d index"),
        }
    }

    fn write_expression_table_u128(&mut self, expr: &ExpressionTableU128) -> fmt::Result {
        match expr {
            ExpressionTableU128::Constant(value) => self.write_array_u128(value.view()),
            ExpressionTableU128::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableU128::Index { .. } => unimplemented!("n-d index"),
        }
    }

    fn write_expression_table_f16(&mut self, expr: &ExpressionTableF16) -> fmt::Result {
        match expr {
            ExpressionTableF16::Constant(value) => self.write_array_f16(value.view()),
            ExpressionTableF16::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableF16::Index { .. } => unimplemented!("n-d index"),
            #[expect(clippy::unimplemented)]
            ExpressionTableF16::Conditional { .. } => unimplemented!("n-d conditional"),
        }
    }

    fn write_expression_table_f32(&mut self, expr: &ExpressionTableF32) -> fmt::Result {
        match expr {
            ExpressionTableF32::Constant(value) => self.write_array_f32(value.view()),
            ExpressionTableF32::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableF32::Index { .. } => unimplemented!("n-d index"),
            #[expect(clippy::unimplemented)]
            ExpressionTableF32::Conditional { .. } => unimplemented!("n-d conditional"),
        }
    }

    fn write_expression_table_f64(&mut self, expr: &ExpressionTableF64) -> fmt::Result {
        match expr {
            ExpressionTableF64::Constant(value) => self.write_array_f64(value.view()),
            ExpressionTableF64::Dynamic(value) => self.write_dynamic_array_f64(value.view()),
            ExpressionTableF64::Identifier { name, .. } => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            #[expect(clippy::unimplemented)]
            ExpressionTableF64::Index { .. } => unimplemented!("n-d index"),
            #[expect(clippy::unimplemented)]
            ExpressionTableF64::SliceFrom { .. } => unimplemented!("n-d slice-from"),
        }
    }

    fn write_expression_floating_exception(
        &mut self,
        expr: &ExpressionFloatingException,
    ) -> fmt::Result {
        match expr {
            ExpressionFloatingException::Identifier(name) => {
                if self.constants.contains(name) {
                    self.writer.write_str("utils.Constant.eval(xp, device, ")?;
                }
                self.write_identifier(name)?;
                if self.constants.contains(name) {
                    self.writer.write_char(')')?;
                }
                Ok(())
            }
            ExpressionFloatingException::FunctionCall { name, arguments } => {
                self.write_identifier(name)?;
                self.writer.write_str("(xp, shape, device")?;
                for arg in arguments {
                    self.writer.write_str(", ")?;
                    self.write_any_expression(arg)?;
                }
                self.writer.write_char(')')
            }
        }
    }
}
