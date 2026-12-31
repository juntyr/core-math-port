#![expect(clippy::unwrap_used)]
#![feature(f16)]

use std::{
    any::Any,
    fmt::{self, Write},
    fs,
    path::Path,
    process::Command,
};

#[allow(clippy::wildcard_imports)]
use core_math_port::*;
use ndarray::{ArrayView, Axis, IxDyn};

fn main() {
    let root = std::env::current_dir().unwrap();

    let core_math_path = core_math_src::src();
    let port_path = root.join("ports").join("core-math-numpy");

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
        let port = SplitSimpleDynamicArray::apply(port);
        let port = NoVariableShadowing::apply(port);
        let port = NoVariableShadowingWithoutScopes::apply(port);
        let port = ConstantFolder::apply(port);
        let port = LiftConstantTables::apply(port);
        let port = DeadCodeElimination::apply(port);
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

__all__ = [{name:?}]

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}f16");
        NumPyPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        writeln!(module_body, "from ._{name} import {name}").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("core_math_numpy")
                .join("float16")
                .join(format!("_{name}.py")),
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
        writeln!(tests, "import numpy").unwrap();
        writeln!(tests, "import core_math_pyo3_numpy as pyo3").unwrap();
        writeln!(tests, "from core_math_numpy.float16 import {name}").unwrap();
        if ["atan2", "atan2pi", "compound", "hypot", "pow"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import check_binary_float16, samples_float16"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample():").unwrap();
            writeln!(tests, "    xs1 = samples_float16()").unwrap();
            writeln!(tests, "    xs2 = samples_float16()").unwrap();
            writeln!(
                tests,
                "    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_binary_float16(xs1, xs2, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        } else if ["sincos"].contains(&name.as_str()) {
            writeln!(tests, "from .utils import check_unary_binary_float16").unwrap();
            writeln!(tests, "def test_{name}_exhaustive():").unwrap();
            writeln!(
                tests,
                "    xs = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_unary_binary_float16(xs, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        } else if ["lgamma"].contains(&name.as_str()) {
            writeln!(tests, "from .utils import check_unary_binary_float16_int32").unwrap();
            writeln!(tests, "def test_{name}_exhaustive():").unwrap();
            writeln!(
                tests,
                "    xs = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_unary_binary_float16_int32(xs, {name}, pyo3.float16.{name}, {name:?})"
            )
            .unwrap();
        } else {
            writeln!(tests, "from .utils import check_unary_float16").unwrap();
            writeln!(tests, "def test_{name}_exhaustive():").unwrap();
            writeln!(
                tests,
                "    xs = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_unary_float16(xs, {name}, pyo3.float16.{name}, {name:?})"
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
            .join("core_math_numpy")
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
            "pow",     // TODO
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
        let port = SplitSimpleDynamicArray::apply(port);
        let port = NoVariableShadowing::apply(port);
        let port = NoVariableShadowingWithoutScopes::apply(port);
        let port = ConstantFolder::apply(port);
        let port = LiftConstantTables::apply(port);
        let port = DeadCodeElimination::apply(port);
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

__all__ = [{name:?}]

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}f");
        NumPyPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        writeln!(module_body, "from ._{name} import {name}").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("core_math_numpy")
                .join("float32")
                .join(format!("_{name}.py")),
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
        writeln!(tests, "import numpy").unwrap();
        writeln!(tests, "import core_math_pyo3_numpy as pyo3").unwrap();
        writeln!(tests, "from core_math_numpy.float32 import {name}").unwrap();
        if ["atan2", "atan2pi", "compound", "hypot", "pow"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import check_binary_float32, parse_worst_cases_binary_float32, samples_float32"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample():").unwrap();
            writeln!(tests, "    xs1 = samples_float32()").unwrap();
            writeln!(tests, "    xs2 = samples_float32()").unwrap();
            writeln!(
                tests,
                "    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_binary_float32(xs1, xs2, {name}, pyo3.float32.{name}, {name:?})"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_worst_cases():").unwrap();
            writeln!(tests, "    xs1, xs2 = parse_worst_cases_binary_float32(Path(\"core-math-src\", \"core-math\", \"src\", \"binary32\", {name:?}, \"{name}f.wc\").read_text().splitlines())").unwrap();
            writeln!(
                tests,
                "    check_binary_float32(xs1, xs2, {name}, pyo3.float32.{name}, {name:?})"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "from .utils import check_unary_float32, samples_float32"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample():").unwrap();
            writeln!(tests, "    xs = samples_float32()").unwrap();
            writeln!(
                tests,
                "    check_unary_float32(xs, {name}, pyo3.float32.{name}, {name:?})"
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
            .join("core_math_numpy")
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
            "log2",    // see rust port
            "log2p1",  // see rust port
            "pow",     // see rust port
            "rsqrt",   // see rust port
            "sincos",  // see rust port
            "sinpi",   // see rust port
            "tan",     // see rust port
            "tgamma",  // see rust port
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
        let port = SplitSimpleDynamicArray::apply(port);
        let port = NoVariableShadowing::apply(port);
        let port = NoVariableShadowingWithoutScopes::apply(port);
        let port = ConstantFolder::apply(port);
        let port = LiftConstantTables::apply(port);
        let port = DeadCodeElimination::apply(port);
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

__all__ = [{name:?}]

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}");
        NumPyPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        writeln!(module_body, "from ._{name} import {name}").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("core_math_numpy")
                .join("float64")
                .join(format!("_{name}.py")),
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
        writeln!(tests, "import numpy").unwrap();
        writeln!(tests, "import core_math_pyo3_numpy as pyo3").unwrap();
        writeln!(tests, "from core_math_numpy.float64 import {name}").unwrap();
        if ["hypot"].contains(&name.as_str()) {
            writeln!(
                tests,
                "from .utils import check_binary_float64, parse_worst_cases_binary_float64, samples_float64"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample():").unwrap();
            writeln!(tests, "    xs1 = samples_float64()").unwrap();
            writeln!(tests, "    xs2 = samples_float64()").unwrap();
            writeln!(
                tests,
                "    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)"
            )
            .unwrap();
            writeln!(
                tests,
                "    check_binary_float64(xs1, xs2, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_worst_cases():").unwrap();
            writeln!(tests, "    xs1, xs2 = parse_worst_cases_binary_float64(Path(\"core-math-src\", \"core-math\", \"src\", \"binary64\", {name:?}, \"{name}.wc\").read_text().splitlines())").unwrap();
            writeln!(
                tests,
                "    check_binary_float64(xs1, xs2, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "from .utils import check_unary_float64, parse_worst_cases_unary_float64, samples_float64"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_sample():").unwrap();
            writeln!(tests, "    xs = samples_float64()").unwrap();
            writeln!(
                tests,
                "    check_unary_float64(xs, {name}, pyo3.float64.{name}, {name:?})"
            )
            .unwrap();
            writeln!(tests, "def test_{name}_worst_cases():").unwrap();
            writeln!(tests, "    xs = parse_worst_cases_unary_float64(Path(\"core-math-src\", \"core-math\", \"src\", \"binary64\", {name:?}, \"{name}.wc\").read_text().splitlines())").unwrap();
            writeln!(
                tests,
                "    check_unary_float64(xs, {name}, pyo3.float64.{name}, {name:?})"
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
            .join("core_math_numpy")
            .join("float64")
            .join("__init__.py"),
        module,
    )
    .unwrap();
}

trait NumPyPortWritable: 'static {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result;
}

impl NumPyPortWritable for ExpressionUnit {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_unit(self, writer)
    }
}

impl NumPyPortWritable for ExpressionF16 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_f16(self, writer)
    }
}

impl NumPyPortWritable for ExpressionF32 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_f32(self, writer)
    }
}

impl NumPyPortWritable for ExpressionF64 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_f64(self, writer)
    }
}

impl NumPyPortWritable for ExpressionU16 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_u16(self, writer)
    }
}

impl NumPyPortWritable for ExpressionU32 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_u32(self, writer)
    }
}

impl NumPyPortWritable for ExpressionI32 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_i32(self, writer)
    }
}

impl NumPyPortWritable for ExpressionU64 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_u64(self, writer)
    }
}

impl NumPyPortWritable for ExpressionI64 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_i64(self, writer)
    }
}

impl NumPyPortWritable for ExpressionU128 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_u128(self, writer)
    }
}

impl NumPyPortWritable for ExpressionFloatingException {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        NumPyPort::write_expression_floating_exception(self, writer)
    }
}

struct NumPyPort;

impl NumPyPort {
    fn write_any<T: NumPyPortWritable>(x: &T, writer: &mut impl fmt::Write) -> fmt::Result {
        x.write(writer)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    pub fn write<'a>(
        port: &Port,
        export_function: impl Fn(&str) -> Option<&'a str>,
        export_comment: Option<&str>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        writer.write_str("import typing\n")?;
        writer.write_str("import numpy\n")?;
        writer.write_str("from .. import _utils\n")?;

        for (name, constant) in &port.constants {
            match constant {
                ConstantExpression::F16(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::F16, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_f16(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::F32(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::F32, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_f32(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::F64(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::F64, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_f64(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::U16(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::U16, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_u16(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::U32(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::U32, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_u32(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::I32(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::I32, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_i32(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::U64(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::U64, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_u64(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::I64(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::I64, writer)?;
                    writer.write_str("]]] = numpy.array(")?;
                    Self::write_i64(*x, writer)?;
                    writer.write_str(")\n")?;
                }
                ConstantExpression::U128(x) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[numpy.ndarray[tuple[()], numpy.dtype[")?;
                    Self::write_type(&Type::U128, writer)?;
                    writer.write_str("]]] = ")?;
                    Self::write_u128(*x, writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableU16(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayU16 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_u16(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableU32(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayU32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_u32(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableI32(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayI32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_i32(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableU64(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayU64 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_u64(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableU128(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayU128 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_u128(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableF16(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayF16 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_f16(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableF32(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayF32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_f32(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
                ConstantExpression::TableF64(array) => {
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": typing.Final[")?;
                    Self::write_type(
                        &Type::ArrayF64 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str("] = ")?;
                    Self::write_array_f64(array.view(), writer)?;
                    writer.write_char('\n')?;
                }
            }
        }

        for (name, function) in &port.functions {
            let export = export_function(name.as_str());
            if export.is_some() {
                writer.write_str("@numpy.errstate(divide='ignore', over='ignore', under='ignore', invalid='ignore')\n")?;
            }
            writer.write_str("def ")?;
            let mut signature = String::new();
            let mut out_parameters = Vec::with_capacity(1);
            if let Some(name) = export {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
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
                                    if i > 0 {
                                        writer.write_str(", ")?;
                                    }
                                    Self::write_identifier(name, writer)?;
                                    writer.write_str(": ")?;
                                    writer.write_str("numpy.ndarray[_utils.S_co, numpy.dtype[")?;
                                    Self::write_type(ty, writer)?;
                                    writer.write_str("]]")?;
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
                writer.write_str(") -> ")?;
                if out_parameters.is_empty() {
                    writer.write_str("None")?;
                } else if out_parameters.len() > 1 {
                    writer.write_str("tuple[")?;
                }
                for (i, (_name, ty)) in out_parameters.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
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
                            writer.write_str("numpy.ndarray[_utils.S_co, numpy.dtype[")?;
                            Self::write_type(ty, writer)?;
                            writer.write_str("]]")?;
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
                    writer.write_char(']')?;
                }
                writer.write_str(":\n")?;
                if let Some(comment) = export_comment {
                    writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                    writer.write_fmt(format_args!("\"\"\"{comment}\"\"\"\n"))?;
                }
                writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                writer.write_str("return ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str("_vectorised(")?;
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
                                | Type::Usize => {
                                    if i > 0 {
                                        writer.write_str(", ")?;
                                    }
                                    Self::write_identifier(name, writer)?;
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
                                Type::Out(_) => (),
                            }
                        }
                    }
                }
                writer.write_str(")  # type: ignore[return-value]\n")?;
                writer.write_str("def ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str("_scalar")?;
                if out_parameters.is_empty()
                    || matches!(out_parameters.as_slice(), [(name, _ty), _rest @ ..] if *name != "out")
                    || matches!(out_parameters.as_slice(), [(name, _ty), _next, _rest @ ..] if *name == "out")
                {
                    writer.write_char('(')?;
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
                                        if i > 0 {
                                            writer.write_str(", ")?;
                                            signature.push(',');
                                        }
                                        Self::write_identifier(name, writer)?;
                                        writer.write_str(": _utils.Scalar[")?;
                                        Self::write_type(ty, writer)?;
                                        writer.write_char(']')?;
                                        signature.push_str("()");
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
                                        unimplemented!(
                                            "unsupported exported function parameter type"
                                        )
                                    }
                                    Type::Out(_) => (),
                                }
                            }
                        }
                    }
                    signature.push_str("->");
                    writer.write_str(") -> ")?;
                    if out_parameters.is_empty() {
                        writer.write_str("None")?;
                    } else if out_parameters.len() > 1 {
                        writer.write_str("tuple[")?;
                    }
                    for (i, (_name, ty)) in out_parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                            signature.push(',');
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
                                writer.write_str("_utils.Scalar[")?;
                                Self::write_type(ty, writer)?;
                                writer.write_char(']')?;
                                signature.push_str("()");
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
                        writer.write_char(']')?;
                    }
                    writer.write_str(":\n")?;
                    for (name, ty) in &out_parameters {
                        if *name == "out" {
                            continue;
                        }
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.zeros(shape=(), dtype=")?;
                        Self::write_type(ty, writer)?;
                        writer.write_str(")\n")?;
                    }
                    writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                    if matches!(out_parameters.as_slice(), [(name, _), _rest @ ..] if *name == "out")
                    {
                        writer.write_str("out = ")?;
                    }
                    Self::write_identifier(name, writer)?;
                    writer.write_str("_scalar_impl(")?;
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
                            for (i, (name, _ty)) in parameters.iter().enumerate() {
                                if i > 0 {
                                    writer.write_str(", ")?;
                                }
                                Self::write_identifier(name, writer)?;
                            }
                        }
                    }
                    writer.write_str(")\n")?;
                    writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                    writer.write_str("return ")?;
                    for (i, (name, _ty)) in out_parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        Self::write_identifier(name, writer)?;
                    }
                    if out_parameters.is_empty() {
                        writer.write_str("None")?;
                    }
                    writer.write_char('\n')?;
                    writer.write_str("def ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str("_scalar_impl")?;
                } else {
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
                            for (i, _) in parameters.iter().enumerate() {
                                if i > 0 {
                                    signature.push(',');
                                }
                                signature.push_str("()");
                            }
                        }
                    }
                    signature.push_str("->");
                    if !matches!(function, Function::Unit { .. }) {
                        signature.push_str("()");
                    }
                }
            } else {
                Self::write_identifier(name, writer)?;
            }
            writer.write_char('(')?;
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
                    for (i, (name, ty)) in parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        Self::write_identifier(name, writer)?;
                        writer.write_str(": ")?;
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
                                | Type::Out(_)
                        ) {
                            writer.write_str("_utils.Scalar[")?;
                        }
                        Self::write_type(ty, writer)?;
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
                                | Type::Out(_)
                        ) {
                            writer.write_char(']')?;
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
                    writer.write_str(") -> None:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                    if statements.is_empty() {
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        writer.write_str("pass\n")?;
                    }
                }
                Function::F16 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::F16, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::F32 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::F32, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::F64 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::F64, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U16 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::U16, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U32 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::U32, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::I32 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::I32, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U64 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::U64, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::I64 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::I64, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U128 {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    writer.write_str("_utils.Scalar[")?;
                    Self::write_type(&Type::U128, writer)?;
                    writer.write_str("]:\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::FloatingException {
                    parameters,
                    statements,
                    ..
                } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::FloatingException, writer)?;
                    writer.write_str(":\n")?;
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
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(" = numpy.array(")?;
                        Self::write_identifier(name, writer)?;
                        writer.write_str(", copy=True)\n")?;
                    }
                    for statement in statements {
                        Self::write_statement(statement, writer, 4)?;
                        writer.write_char('\n')?;
                    }
                    if statements.is_empty() {
                        writer.write_fmt(format_args!("{:indent$}", "", indent = 4))?;
                        writer.write_str("pass\n")?;
                    }
                }
            }
            writer.write_char('\n')?;
            if let Some(name) = export {
                Self::write_identifier(name, writer)?;
                writer.write_str("_vectorised = numpy.vectorize(")?;
                Self::write_identifier(name, writer)?;
                writer.write_str("_scalar, otypes=[")?;
                for (i, (_name, ty)) in out_parameters.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    writer.write_str("numpy.dtype(")?;
                    Self::write_type(ty, writer)?;
                    writer.write_char(')')?;
                }
                writer.write_str("], signature=\"")?;
                writer.write_str(&signature)?;
                writer.write_str("\")\n")?;
            }
        }

        Ok(())
    }

    fn write_f16(x: f16, writer: &mut impl fmt::Write) -> fmt::Result {
        if x.is_nan() {
            return writer.write_fmt(format_args!(
                "numpy.uint16({}).view(numpy.float16)",
                x.to_bits()
            ));
        }
        if x == f16::INFINITY {
            return writer.write_str("numpy.float16(numpy.inf)");
        }
        if x == f16::NEG_INFINITY {
            return writer.write_str("numpy.float16(-numpy.inf)");
        }
        writer.write_fmt(format_args!("numpy.float16({x:?})"))
    }

    fn write_f32(x: f32, writer: &mut impl fmt::Write) -> fmt::Result {
        if x.is_nan() {
            return writer.write_fmt(format_args!(
                "numpy.uint32({}).view(numpy.float32)",
                x.to_bits()
            ));
        }
        if x == f32::INFINITY {
            return writer.write_str("numpy.float32(numpy.inf)");
        }
        if x == f32::NEG_INFINITY {
            return writer.write_str("numpy.float32(-numpy.inf)");
        }
        writer.write_fmt(format_args!("numpy.float32({x:?})"))
    }

    fn write_f64(x: f64, writer: &mut impl fmt::Write) -> fmt::Result {
        if x.is_nan() {
            return writer.write_fmt(format_args!(
                "numpy.uint64({}).view(numpy.float64)",
                x.to_bits()
            ));
        }
        if x == f64::INFINITY {
            return writer.write_str("numpy.float64(numpy.inf)");
        }
        if x == f64::NEG_INFINITY {
            return writer.write_str("numpy.float64(-numpy.inf)");
        }
        writer.write_fmt(format_args!("numpy.float64({x:?})"))
    }

    fn write_u16(x: u16, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("numpy.uint16({x})"))
    }

    fn write_u32(x: u32, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("numpy.uint32({x})"))
    }

    fn write_i32(x: i32, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("numpy.int32({x})"))
    }

    fn write_u64(x: u64, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("numpy.uint64({x})"))
    }

    fn write_i64(x: i64, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("numpy.int64({x})"))
    }

    fn write_u128(x: u128, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("_utils.uint128_from_high_low(numpy.array(numpy.uint64({h:#016X})), numpy.array(numpy.uint64({l:#016X})))", h = x >> u64::BITS, l = x & u128::from(u64::MAX)))
    }

    fn write_usize(x: usize, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("numpy.uintp({x})"))
    }

    fn write_bool(x: bool, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_str(if x { "numpy.True_" } else { "numpy.False_" })
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_type(ty: &Type, writer: &mut impl fmt::Write) -> fmt::Result {
        match ty {
            Type::Bool => writer.write_str("bool"),
            Type::F16 => writer.write_str("numpy.float16"),
            Type::F32 => writer.write_str("numpy.float32"),
            Type::F64 => writer.write_str("numpy.float64"),
            Type::U16 => writer.write_str("numpy.uint16"),
            Type::U32 => writer.write_str("numpy.uint32"),
            Type::I32 => writer.write_str("numpy.int32"),
            Type::U64 => writer.write_str("numpy.uint64"),
            Type::I64 => writer.write_str("numpy.int64"),
            Type::U128 => writer.write_str("_utils.uint128"),
            Type::Usize => writer.write_str("numpy.uintp"),
            Type::ArrayU16 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::U16, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayU32 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayI32 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayU64 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayU128 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::U128, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayF16 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::F16, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayF32 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str("]]")
            }
            Type::ArrayF64 { shape } => {
                writer.write_str("numpy.ndarray[tuple[")?;
                if let TableShapeVec::Slice(shape) = shape {
                    writer.write_str("int")?;
                    if !shape.is_empty() {
                        writer.write_str(", ")?;
                    }
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for (i, s) in shape.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        writer.write_fmt(format_args!("typing.Literal[{s}]"))?;
                    }
                }
                writer.write_str("], numpy.dtype[")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str("]]")
            }
            Type::FloatingException => writer.write_str("None"),
            Type::Out(ty) => Self::write_type(ty, writer),
        }
    }

    fn write_shape_tuple(shape: &[usize], writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_char('(')?;
        for s in shape {
            writer.write_fmt(format_args!("{s},"))?;
        }
        writer.write_char(')')
    }

    fn write_array_u16(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u16, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_u16(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u16(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::U16, writer)?;
        writer.write_char(')')
    }

    fn write_array_u32(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u32, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_u32(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u32(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::U32, writer)?;
        writer.write_char(')')
    }

    fn write_array_i32(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<i32, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_i32(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_i32(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::I32, writer)?;
        writer.write_char(')')
    }

    fn write_array_u64(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u64, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_u64(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u64(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::U64, writer)?;
        writer.write_char(')')
    }

    fn write_array_u128(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<u128, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_u128(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u128(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::U128, writer)?;
        writer.write_char(')')
    }

    fn write_array_f16(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<f16, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_f16(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_f16(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::F16, writer)?;
        writer.write_char(')')
    }

    fn write_array_f32(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<f32, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_f32(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_f32(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::F32, writer)?;
        writer.write_char(')')
    }

    fn write_array_f64(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<f64, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_f64(*scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_f64(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::F64, writer)?;
        writer.write_char(')')
    }

    fn write_dynamic_array_f64(
        #[expect(clippy::needless_pass_by_value)] array: ArrayView<ExpressionF64, IxDyn>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        if array.shape().is_empty()
            && let Ok(scalar) = array.clone().into_shape_with_order(())
        {
            return Self::write_expression_f64(scalar.into_scalar(), writer);
        }

        writer.write_str("_utils.stack_into([")?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_dynamic_array_f64(array, writer)?;
        }
        writer.write_str("], shape=")?;
        Self::write_shape_tuple(array.shape(), writer)?;
        writer.write_str(", dtype=")?;
        Self::write_type(&Type::F64, writer)?;
        writer.write_char(')')
    }

    fn write_identifier(name: &str, writer: &mut impl fmt::Write) -> fmt::Result {
        if [
            // Python keywords, from `import keyword; print(keyword.kwlist)`
            "False", "None", "True", "and", "as", "assert", "async", "await", "break", "class",
            "continue", "def", "del", "elif", "else", "except", "finally", "for", "from", "global",
            "if", "import", "in", "is", "lambda", "nonlocal", "not", "or", "pass", "raise",
            "return", "try", "while", "with", "yield",
            // public modules
            //
            "numpy", "typing", "_utils",
        ]
        .contains(&name)
        {
            writer.write_str("r_")?;
        }
        writer.write_str(name)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_statement<T: TypedExpression + NumPyPortWritable>(
        statement: &PortedStatement<T>,
        writer: &mut impl fmt::Write,
        indent: usize,
    ) -> fmt::Result {
        match statement {
            PortedStatement::Noop => Ok(()),
            PortedStatement::VariableDeclaration(declaration) => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                Self::write_variable_declaration(declaration, writer)
            }
            PortedStatement::VariableAssignment(assignment) => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                Self::write_variable_assignment(assignment, writer)
            }
            PortedStatement::Scope(statements) => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("if True:  # scope\n")?;
                for statement in statements {
                    Self::write_statement(statement, writer, indent + 4)?;
                    writer.write_char('\n')?;
                }
                if statements.is_empty() {
                    writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    writer.write_str("pass\n")?;
                }
                Ok(())
            }
            PortedStatement::Unscoped(statements) => {
                for statement in statements {
                    Self::write_statement(statement, writer, indent)?;
                    writer.write_char('\n')?;
                }
                Ok(())
            }
            PortedStatement::If {
                condition,
                then,
                r#else,
            } => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str("):\n")?;
                for statement in then {
                    Self::write_statement(statement, writer, indent + 4)?;
                    writer.write_char('\n')?;
                }
                if then.is_empty() {
                    writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    writer.write_str("pass\n")?;
                }
                if let Some(r#else) = r#else {
                    writer.write_fmt(format_args!("{:indent$}", ""))?;
                    writer.write_str("else:\n")?;
                    for statement in r#else {
                        Self::write_statement(statement, writer, indent + 4)?;
                        writer.write_char('\n')?;
                    }
                    if r#else.is_empty() {
                        writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                        writer.write_str("pass\n")?;
                    }
                }
                Ok(())
            }
            PortedStatement::Return(expr) => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("return ")?;
                let any_expr: &dyn Any = &**expr;
                if any_expr.is::<ExpressionF16>()
                    || any_expr.is::<ExpressionF32>()
                    || any_expr.is::<ExpressionF64>()
                    || any_expr.is::<ExpressionU16>()
                    || any_expr.is::<ExpressionU32>()
                    || any_expr.is::<ExpressionI32>()
                    || any_expr.is::<ExpressionU64>()
                    || any_expr.is::<ExpressionI64>()
                    || any_expr.is::<ExpressionU128>()
                {
                    writer.write_str("numpy.array")?;
                }
                writer.write_char('(')?;
                Self::write_any(&**expr, writer)?;
                writer.write_char(')')
            }
            PortedStatement::MatchI32 { expression, cases } => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("match (")?;
                Self::write_expression_i32(expression, writer)?;
                writer.write_str("):\n")?;
                let mut has_default = false;
                for (case, branch) in cases {
                    writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    writer.write_str("case ")?;
                    match case {
                        None => {
                            has_default = true;
                            writer.write_char('_')?;
                        }
                        Some(case) => writer.write_fmt(format_args!("{case}"))?,
                    }
                    writer.write_str(":\n")?;
                    for statement in branch {
                        Self::write_statement(statement, writer, indent + 8)?;
                        writer.write_char('\n')?;
                    }
                    if branch.is_empty() {
                        writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 8))?;
                        writer.write_str("pass\n")?;
                    }
                }
                if !has_default {
                    writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    writer.write_str("case _:\n")?;
                    writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 8))?;
                    writer.write_str("pass\n")?;
                }
                Ok(())
            }
            PortedStatement::Loop(body) => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("while True:\n")?;
                for statement in body {
                    Self::write_statement(statement, writer, indent + 4)?;
                    writer.write_char('\n')?;
                }
                if body.is_empty() {
                    writer.write_fmt(format_args!("{:indent$}", "", indent = indent + 4))?;
                    writer.write_str("pass\n")?;
                }
                Ok(())
            }
            PortedStatement::FunctionCall { name, arguments } => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
            PortedStatement::Print { format, arguments } => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("print(\"")?;
                for msg in format {
                    writer.write_str(msg)?;
                }
                writer.write_str("\"")?;
                if !arguments.is_empty() {
                    writer.write_str(" % (")?;
                    for (i, arg) in arguments.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        Self::write_any_expression(arg, writer)?;
                    }
                    writer.write_char(')')?;
                }
                writer.write_str(", end='')")
            }
            PortedStatement::Break => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("break")
            }
            PortedStatement::Panic => {
                writer.write_fmt(format_args!("{:indent$}", ""))?;
                writer.write_str("raise RuntimeError()")
            }
        }
    }

    fn write_variable_declaration(
        declaration: &VariableDeclaration,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        let VariableDeclaration { name, ty } = declaration;
        let mut ty = ty;
        while let Type::Out(oty) = ty {
            ty = &**oty;
        }
        Self::write_identifier(name, writer)?;
        writer.write_str(": ")?;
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
            | Type::Usize => {
                writer.write_str("numpy.ndarray[tuple[()], numpy.dtype[")?;
                Self::write_type(ty, writer)?;
                writer.write_str("]] = numpy.zeros((), dtype=")?;
                Self::write_type(ty, writer)?;
                writer.write_char(')')
            }
            Type::ArrayF16 { .. }
            | Type::ArrayF32 { .. }
            | Type::ArrayF64 { .. }
            | Type::ArrayU16 { .. }
            | Type::ArrayU32 { .. }
            | Type::ArrayI32 { .. }
            | Type::ArrayU64 { .. }
            | Type::ArrayU128 { .. } => Self::write_type(ty, writer),
            Type::FloatingException => {
                Self::write_type(ty, writer)?;
                writer.write_str(" = None")
            }
            #[expect(clippy::unreachable)]
            Type::Out(_) => unreachable!(),
        }
    }

    fn write_variable_assignment(
        assignment: &VariableAssignment,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match assignment {
            VariableAssignment::Normal { name, expr } => {
                Self::write_identifier(name, writer)?;
                writer.write_str(" = ")?;
                if matches!(
                    &**expr,
                    AnyExpression::F16(_)
                        | AnyExpression::F32(_)
                        | AnyExpression::F64(_)
                        | AnyExpression::U16(_)
                        | AnyExpression::U32(_)
                        | AnyExpression::I32(_)
                        | AnyExpression::U64(_)
                        | AnyExpression::I64(_)
                        | AnyExpression::U128(_)
                ) {
                    writer.write_str("numpy.array(")?;
                }
                Self::write_any_expression(expr, writer)?;
                if matches!(
                    &**expr,
                    AnyExpression::F16(_)
                        | AnyExpression::F32(_)
                        | AnyExpression::F64(_)
                        | AnyExpression::U16(_)
                        | AnyExpression::U32(_)
                        | AnyExpression::I32(_)
                        | AnyExpression::U64(_)
                        | AnyExpression::I64(_)
                        | AnyExpression::U128(_)
                ) {
                    writer.write_char(')')?;
                }
                if matches!(&**expr, AnyExpression::FloatingException(_)) {
                    writer.write_str("  # type: ignore[func-returns-value]")?;
                }
                Ok(())
            }
            VariableAssignment::Out { name, expr } => {
                Self::write_identifier(name, writer)?;
                writer.write_str("[()] = ")?;
                Self::write_any_expression(expr, writer)
            }
        }
    }

    fn write_any_expression(expr: &AnyExpression, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            AnyExpression::Bool(expr) => Self::write_expression_bool(expr, writer),
            AnyExpression::F16(expr) => Self::write_expression_f16(expr, writer),
            AnyExpression::F32(expr) => Self::write_expression_f32(expr, writer),
            AnyExpression::F64(expr) => Self::write_expression_f64(expr, writer),
            AnyExpression::U16(expr) => Self::write_expression_u16(expr, writer),
            AnyExpression::U32(expr) => Self::write_expression_u32(expr, writer),
            AnyExpression::I32(expr) => Self::write_expression_i32(expr, writer),
            AnyExpression::U64(expr) => Self::write_expression_u64(expr, writer),
            AnyExpression::I64(expr) => Self::write_expression_i64(expr, writer),
            AnyExpression::U128(expr) => Self::write_expression_u128(expr, writer),
            AnyExpression::Usize(expr) => Self::write_expression_usize(expr, writer),
            AnyExpression::TableF16(expr) => Self::write_expression_table_f16(expr, writer),
            AnyExpression::TableF32(expr) => Self::write_expression_table_f32(expr, writer),
            AnyExpression::TableF64(expr) => Self::write_expression_table_f64(expr, writer),
            AnyExpression::TableU16(expr) => Self::write_expression_table_u16(expr, writer),
            AnyExpression::TableU32(expr) => Self::write_expression_table_u32(expr, writer),
            AnyExpression::TableI32(expr) => Self::write_expression_table_i32(expr, writer),
            AnyExpression::TableU64(expr) => Self::write_expression_table_u64(expr, writer),
            AnyExpression::TableU128(expr) => Self::write_expression_table_u128(expr, writer),
            AnyExpression::FloatingException(expr) => {
                Self::write_expression_floating_exception(expr, writer)
            }
        }
    }

    fn write_expression_unit(expr: &ExpressionUnit, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionUnit::Unit => writer.write_str("None"),
            ExpressionUnit::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f16(expr: &ExpressionF16, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionF16::Constant(value) => Self::write_f16(*value, writer),
            ExpressionF16::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionF16::F16FromBits(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::F16, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::F32AsF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F16, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF16::F64AsF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F16, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF16::I32AsF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F16, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF16::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_f16(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_f16(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionF16::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") / (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_f16(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionF16::Negate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_f16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f32(expr: &ExpressionF32, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionF32::Constant(value) => Self::write_f32(*value, writer),
            ExpressionF32::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionF32::F32FromBits(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::F32FromF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionF32::F64AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF32::U32AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF32::I32AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF32::I64AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_f32(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_f32(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionF32::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") / (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::FusedMultiplyAdd { a, b, c } => {
                writer.write_str("_utils.mul_add_float32(numpy.array(")?;
                Self::write_expression_f32(a, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_f32(b, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_f32(c, writer)?;
                writer.write_str("))")
            }
            ExpressionF32::Copysign { left, right } => {
                writer.write_str("numpy.copysign(")?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::FMin { left, right } => {
                // fmin ignores NaNs
                writer.write_str("numpy.fmin(")?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::FMax { left, right } => {
                // fmax ignores NaNs
                writer.write_str("numpy.fmax(")?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Negate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Sqrt(expr) => {
                writer.write_str("numpy.sqrt(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Abs(expr) => {
                writer.write_str("numpy.abs(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Floor(expr) => {
                writer.write_str("numpy.floor(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::RoundTiesEven(expr) => {
                writer.write_str("numpy.rint(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::RoundTiesAwayFromZero(expr) => {
                writer.write_str("_utils.round_ties_away_from_zero_float32(numpy.array(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionF32::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_f32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionF32::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f64(expr: &ExpressionF64, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionF64::Constant(value) => Self::write_f64(*value, writer),
            ExpressionF64::Identifier(name)
            | ExpressionF64::AsMut(name)
            | ExpressionF64::Deref(name) => Self::write_identifier(name, writer),
            ExpressionF64::F64FromBits(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::F64FromF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionF64::F64FromF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionF64::F64FromI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionF64::U64AsF64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF64::I64AsF64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionF64::Negate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Sqrt(expr) => {
                writer.write_str("numpy.sqrt(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Abs(expr) => {
                writer.write_str("numpy.abs(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Floor(expr) => {
                writer.write_str("numpy.floor(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::RoundTiesEven(expr) => {
                writer.write_str("numpy.rint(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::RoundTiesAwayFromZero(expr) => {
                writer.write_str("_utils.round_ties_away_from_zero_float64(numpy.array(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionF64::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") / (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::FusedMultiplyAdd { a, b, c } => {
                writer.write_str("_utils.mul_add_float64(numpy.array(")?;
                Self::write_expression_f64(a, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_f64(b, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_f64(c, writer)?;
                writer.write_str("))")
            }
            ExpressionF64::Copysign { left, right } => {
                writer.write_str("numpy.copysign(")?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::FMax { left, right } => {
                // fmax ignores NaNs
                writer.write_str("numpy.fmax(")?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::LoadExponent { x, exp } => {
                writer.write_str("numpy.ldexp(")?;
                Self::write_expression_f64(x, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_i32(exp, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_f64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionF64::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_f64(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_f64(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionF64::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    fn write_expression_u16(expr: &ExpressionU16, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU16::Constant(value) => Self::write_u16(*value, writer),
            ExpressionU16::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionU16::U32AsU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U16, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU16::I32AsU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U16, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU16::F16ToBits(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f16(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::U16, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::BinaryAnd { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") & (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::BinaryOr { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") | (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::BinaryXor { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::ShiftLeft { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") << (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::ShiftRight { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") >> (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::Modulo { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") % (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU16::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u16(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionU16::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u32(expr: &ExpressionU32, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU32::Constant(value) => Self::write_u32(*value, writer),
            ExpressionU32::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionU32::U32FromBool(expr) => {
                writer.write_char('(')?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionU32::U32FromU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionU32::I32AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::F32ToBits(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::F32AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU32::F64AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU32::U64AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU32::BinaryNot(expr) => {
                writer.write_str("~(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::BinaryAnd { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") & (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::BinaryOr { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") | (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::BinaryXor { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::ShiftLeft { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") << (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::ShiftRight { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") >> (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::PostIncrement(name) => {
                writer.write_str("((")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" := ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" + 1) - 1)")
            }
            ExpressionU32::PostDecrement(name) => {
                writer.write_str("((")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" := ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" - 1) + 1)")
            }
            ExpressionU32::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") // (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Modulo { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") % (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::WrappingNegate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_u32(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_u32(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionU32::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionU32::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
            ExpressionU32::CountLeadingZerosU32(expr) => {
                writer.write_str("_utils.count_leading_zeros_uint32(numpy.array(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU32::CountLeadingZerosU64(expr) => {
                writer.write_str("_utils.count_leading_zeros_uint64(numpy.array(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU32::CountTrailingZerosU32(expr) => {
                writer.write_str("_utils.count_trailing_zeros_uint32(numpy.array(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU32::CountTrailingZerosU64(expr) => {
                writer.write_str("_utils.count_trailing_zeros_uint64(numpy.array(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU32::CountOnesU32(expr) => {
                writer.write_str("numpy.bitwise_count(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(", casting='safe')")
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_i32(expr: &ExpressionI32, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionI32::Constant(value) => Self::write_i32(*value, writer),
            ExpressionI32::Identifier(name)
            | ExpressionI32::AsMut(name)
            | ExpressionI32::Deref(name) => Self::write_identifier(name, writer),
            ExpressionI32::U32AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::U64AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionI32::I64AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionI32::U128AsI32(expr) => {
                writer.write_str("_utils.uint128_as_int32(numpy.array(")?;
                Self::write_expression_u128(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionI32::I32FromBool(expr) => {
                writer.write_char('(')?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionI32::I32FromU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionI32::F32AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionI32::F64AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionI32::BinaryNot(expr) => {
                writer.write_str("~(")?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::BinaryAnd { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") & (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::BinaryOr { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") | (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::BinaryXor { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::ShiftLeft { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") << (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::ShiftRight { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") >> (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::PreDecrement(name) => {
                writer.write_char('(')?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" := ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" - 1)")
            }
            ExpressionI32::PostIncrement(name) => {
                writer.write_str("((")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" := ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" + 1) - 1)")
            }
            ExpressionI32::PostDecrement(name) => {
                writer.write_str("((")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" := ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" - 1) + 1)")
            }
            ExpressionI32::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") // (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::Modulo { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") % (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::Negate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_i32(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_i32(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionI32::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_i32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionI32::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u64(expr: &ExpressionU64, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU64::Constant(value) => Self::write_u64(*value, writer),
            ExpressionU64::Identifier(name)
            | ExpressionU64::AsMut(name)
            | ExpressionU64::Deref(name) => Self::write_identifier(name, writer),
            ExpressionU64::F64ToBits(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::I32AsU64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU64::I64AsU64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::F64AsU64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionU64::U64FromBool(expr) => {
                writer.write_char('(')?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionU64::U64FromU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionU64::U64FromU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionU64::U128AsU64(expr) => {
                writer.write_str("_utils.uint128_as_uint64(numpy.array(")?;
                Self::write_expression_u128(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU64::ShiftLeft { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") << (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::ShiftRight { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") >> (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::BinaryNot(expr) => {
                writer.write_str("~(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::BinaryAnd { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") & (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::BinaryOr { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") | (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::BinaryXor { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") // (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionU64::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_u64(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_u64(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionU64::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_i64(expr: &ExpressionI64, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionI64::Constant(value) => Self::write_i64(*value, writer),
            ExpressionI64::Identifier(name)
            | ExpressionI64::AsMut(name)
            | ExpressionI64::Deref(name) => Self::write_identifier(name, writer),
            ExpressionI64::I64FromBool(expr) => {
                writer.write_char('(')?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionI64::I64FromU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionI64::I64FromI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionI64::I64FromU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionI64::U64AsI64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::F64AsI64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionI64::BinaryAnd { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") & (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::BinaryOr { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") | (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::BinaryXor { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::ShiftLeft { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") << (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::ShiftRight { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") >> (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::Subtract { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") - (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::Negate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_i64(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_i64(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionI64::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u128(expr: &ExpressionU128, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU128::Constant(value) => Self::write_u128(*value, writer),
            ExpressionU128::Identifier(name)
            | ExpressionU128::AsMut(name)
            | ExpressionU128::Deref(name) => Self::write_identifier(name, writer),
            ExpressionU128::I32AsU128(expr) => {
                writer.write_str("_utils.int32_as_uint128(numpy.array(")?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::I64AsU128(expr) => {
                writer.write_str("_utils.int64_as_uint128(numpy.array(")?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::U128FromU64(expr) => {
                writer.write_str("_utils.uint128_from_uint64(numpy.array(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::BinaryAnd { left, right } => {
                writer.write_str("_utils.uint128_bitwise_and(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::BinaryOr { left, right } => {
                writer.write_str("_utils.uint128_bitwise_or(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::BinaryXor { left, right } => {
                writer.write_str("_utils.uint128_bitwise_xor(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::ShiftLeft { left, right } => {
                writer.write_str("_utils.uint128_shift_left(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::ShiftRight { left, right } => {
                writer.write_str("_utils.uint128_shift_right(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::Add { left, right } => {
                writer.write_str("_utils.uint128_add(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::Subtract { left, right } => {
                writer.write_str("_utils.uint128_subtract(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::Multiply { left, right } => {
                writer.write_str("_utils.uint128_multiply(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionU128::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u128(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionU128::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_u128(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_u128(r#else, writer)?;
                writer.write_str(" )")
            }
            ExpressionU128::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    fn write_expression_usize(expr: &ExpressionUsize, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionUsize::Constant(value) => Self::write_usize(*value, writer),
            ExpressionUsize::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionUsize::UsizeFromU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::Usize, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionUsize::U32AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::Usize, writer)?;
                writer.write_str(", casting='safe')")
            }
            ExpressionUsize::I32AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::Usize, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionUsize::U64AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::Usize, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionUsize::I64AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(").astype(")?;
                Self::write_type(&Type::Usize, writer)?;
                writer.write_str(", casting='unsafe')")
            }
            ExpressionUsize::Add { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_usize(left, writer)?;
                writer.write_str(") + (")?;
                Self::write_expression_usize(right, writer)?;
                writer.write_char(')')
            }
            ExpressionUsize::Multiply { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_usize(left, writer)?;
                writer.write_str(") * (")?;
                Self::write_expression_usize(right, writer)?;
                writer.write_char(')')
            }
            ExpressionUsize::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_usize(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_usize(r#else, writer)?;
                writer.write_str(" )")
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_bool(expr: &ExpressionBool, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionBool::Constant(value) => Self::write_bool(*value, writer),
            ExpressionBool::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionBool::Not(expr) => {
                writer.write_str("not (")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::F16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::F32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::F64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::U16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::U32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::I32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::U64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::I64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Greater(Comparison::U128 { left, right }) => {
                writer.write_str("_utils.uint128_greater(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionBool::GreaterOrEqual(Comparison::F16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::F32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::F64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::U16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::U32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::I32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::U64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::I64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::GreaterOrEqual(Comparison::U128 { left, right }) => {
                writer.write_str("_utils.uint128_greater_equal(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionBool::Less(Comparison::F16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::F32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::F64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::U16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::U32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::I32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::U64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::I64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Less(Comparison::U128 { left, right }) => {
                writer.write_str("_utils.uint128_less(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionBool::LessOrEqual(Comparison::F16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::F32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::F64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::U16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::U32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::I32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::U64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::I64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LessOrEqual(Comparison::U128 { left, right }) => {
                writer.write_str("_utils.uint128_less_equal(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionBool::Equals(Comparison::F16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::F32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::F64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::U16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::U32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::I32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::U64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::I64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Equals(Comparison::U128 { left, right }) => {
                writer.write_str("_utils.uint128_equal(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionBool::NotEqual(Comparison::F16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f16(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_f16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::F32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::F64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::U16 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u16(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_u16(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::U32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::I32 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i32(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_i32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::U64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::I64 { left, right }) => {
                writer.write_char('(')?;
                Self::write_expression_i64(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_i64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::NotEqual(Comparison::U128 { left, right }) => {
                writer.write_str("_utils.uint128_not_equal(numpy.array(")?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str("), numpy.array(")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_str("))")
            }
            ExpressionBool::LogicalAnd { lhs, rhs } => {
                writer.write_char('(')?;
                Self::write_expression_bool(lhs, writer)?;
                writer.write_str(") and (")?;
                Self::write_expression_bool(rhs, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LogicalOr { lhs, rhs } => {
                writer.write_char('(')?;
                Self::write_expression_bool(lhs, writer)?;
                writer.write_str(") or (")?;
                Self::write_expression_bool(rhs, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LogicalXor { lhs, rhs } => {
                writer.write_char('(')?;
                Self::write_expression_bool(lhs, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_bool(rhs, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Likely(expr) | ExpressionBool::Unlikely(expr) => {
                Self::write_expression_bool(expr, writer)
            }
        }
    }

    fn write_expression_table_u16(
        expr: &ExpressionTableU16,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU16::Constant(value) => Self::write_array_u16(value.view(), writer),
            ExpressionTableU16::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU16::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u16(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_u32(
        expr: &ExpressionTableU32,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU32::Constant(value) => Self::write_array_u32(value.view(), writer),
            ExpressionTableU32::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU32::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_i32(
        expr: &ExpressionTableI32,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableI32::Constant(value) => Self::write_array_i32(value.view(), writer),
            ExpressionTableI32::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableI32::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_i32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_u64(
        expr: &ExpressionTableU64,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU64::Constant(value) => Self::write_array_u64(value.view(), writer),
            ExpressionTableU64::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU64::TableF64ToBits(table) => {
                writer.write_char('(')?;
                Self::write_expression_table_f64(table, writer)?;
                writer.write_str(").view(")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_char(')')
            }
            ExpressionTableU64::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_u128(
        expr: &ExpressionTableU128,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU128::Constant(value) => Self::write_array_u128(value.view(), writer),
            ExpressionTableU128::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU128::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_u128(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_f16(
        expr: &ExpressionTableF16,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableF16::Constant(value) => Self::write_array_f16(value.view(), writer),
            ExpressionTableF16::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableF16::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_f16(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
            ExpressionTableF16::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_table_f16(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_table_f16(r#else, writer)?;
                writer.write_str(" )")
            }
        }
    }

    fn write_expression_table_f32(
        expr: &ExpressionTableF32,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableF32::Constant(value) => Self::write_array_f32(value.view(), writer),
            ExpressionTableF32::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableF32::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_f32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
            ExpressionTableF32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("( ")?;
                Self::write_expression_table_f32(then, writer)?;
                writer.write_str(") if (")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(") else (")?;
                Self::write_expression_table_f32(r#else, writer)?;
                writer.write_str(" )")
            }
        }
    }

    fn write_expression_table_f64(
        expr: &ExpressionTableF64,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableF64::Constant(value) => Self::write_array_f64(value.view(), writer),
            ExpressionTableF64::Dynamic(value) => {
                Self::write_dynamic_array_f64(value.view(), writer)
            }
            ExpressionTableF64::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableF64::Index { table, index } => {
                writer.write_char('(')?;
                Self::write_expression_table_f64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                for _ in 1..table.shape().ndim() {
                    writer.write_str(", :")?;
                }
                writer.write_char(']')
            }
            ExpressionTableF64::SliceFrom { table, start } => {
                writer.write_char('(')?;
                Self::write_expression_table_f64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(start, writer)?;
                writer.write_str(":]")
            }
        }
    }

    fn write_expression_floating_exception(
        expr: &ExpressionFloatingException,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionFloatingException::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionFloatingException::FunctionCall { name, arguments } => {
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    if Self::needs_argument_wrap(arg) {
                        writer.write_str("numpy.array(")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                    if Self::needs_argument_wrap(arg) {
                        writer.write_char(')')?;
                    }
                }
                writer.write_char(')')
            }
        }
    }

    const fn needs_argument_wrap(expr: &AnyExpression) -> bool {
        match expr {
            AnyExpression::Bool(_)
            | AnyExpression::F16(ExpressionF16::Identifier(_))
            | AnyExpression::F32(ExpressionF32::Identifier(_))
            | AnyExpression::F64(ExpressionF64::Identifier(_) | ExpressionF64::AsMut(_))
            | AnyExpression::U16(ExpressionU16::Identifier(_))
            | AnyExpression::U32(ExpressionU32::Identifier(_))
            | AnyExpression::I32(ExpressionI32::Identifier(_) | ExpressionI32::AsMut(_))
            | AnyExpression::U64(ExpressionU64::Identifier(_) | ExpressionU64::AsMut(_))
            | AnyExpression::I64(ExpressionI64::Identifier(_) | ExpressionI64::AsMut(_))
            | AnyExpression::U128(ExpressionU128::Identifier(_) | ExpressionU128::AsMut(_))
            | AnyExpression::Usize(ExpressionUsize::Identifier(_))
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::FloatingException(_) => false,
            AnyExpression::F16(_)
            | AnyExpression::F32(_)
            | AnyExpression::F64(_)
            | AnyExpression::U16(_)
            | AnyExpression::U32(_)
            | AnyExpression::I32(_)
            | AnyExpression::U64(_)
            | AnyExpression::I64(_)
            | AnyExpression::U128(_)
            | AnyExpression::Usize(_) => true,
        }
    }
}
