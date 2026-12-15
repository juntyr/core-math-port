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

fn main() {
    let root = std::env::current_dir().unwrap();

    let core_math_path = core_math_src::src();
    let port_path = root.join("ports").join("core-math-rust");

    port_f16(core_math_path, &port_path);
    port_f32(core_math_path, &port_path);
    port_f64(core_math_path, &port_path);

    run_cargo_fix_format();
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

fn run_cargo_fix_format() {
    for _ in 0..2 {
        for (version, features) in [
            ("+nightly", Some("--all-features")),
            ("+stable", None),
            ("+1.87", None),
        ] {
            let mut cargo = Command::new("cargo");
            cargo.arg(version);
            cargo.arg("fix");
            cargo.arg("--allow-dirty");
            cargo.arg("-p");
            cargo.arg("core-math-rust");
            if let Some(features) = features {
                cargo.arg(features);
            }
            cargo.status().unwrap();

            let mut cargo = Command::new("cargo");
            cargo.arg(version);
            cargo.arg("clippy");
            cargo.arg("--fix");
            cargo.arg("--allow-dirty");
            cargo.arg("-p");
            cargo.arg("core-math-rust");
            if let Some(features) = features {
                cargo.arg(features);
            }
            cargo.status().unwrap();
        }
    }

    let mut cargo = Command::new("cargo");
    cargo.arg("fmt");
    cargo.arg("-p");
    cargo.arg("core-math-rust");
    cargo.status().unwrap();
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
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
    )
    .unwrap();
    writeln!(
        module,
        "//! Correctly-rounded functions for binary16 values."
    )
    .unwrap();

    let mut tests_module = String::new();
    write!(
        tests_module,
        "\
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
    )
    .unwrap();
    writeln!(tests_module, "mod utils;").unwrap();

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
            fs::read_to_string(parent.join(include)).unwrap()
        });
        let port = ReorderFunctionsBorrows::apply(port);
        let port = NoVariableShadowing::apply(port);
        let mut ported = String::new();
        if let Some(comment) = comment {
            write!(ported, "// {comment}\n//\n").unwrap();
        }
        write!(
            ported,
            "\
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/{commit}/src/binary16/{name}/{name}f16.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}f16");
        RustPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        fs::write(
            port_path.join("src").join("f16").join(format!("{name}.rs")),
            ported,
        )
        .unwrap();

        writeln!(module, "mod {name};").unwrap();
        writeln!(module, "pub use {name}::{name};").unwrap();

        let mut tests = String::new();
        write!(
            tests,
            "\
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
        )
        .unwrap();
        if ["atan2", "atan2pi", "compound", "hypot", "pow"].contains(&name.as_str()) {
            writeln!(
                tests,
                "\
#[test]
fn exhaustive() {{
    crate::f16::utils::check_binary_f16(
        itertools::Itertools::cartesian_product(
            (0..=u16::MAX).map(f16::from_bits),
            (0..=u16::MAX).map(f16::from_bits),
        ),
        core_math_rust::f16::{name},
        core_math::{name}f16,
        {name:?},
    );
}}
"
            )
            .unwrap();
        } else if ["sincos"].contains(&name.as_str()) {
            writeln!(
                tests,
                "\
#[test]
fn exhaustive() {{
    crate::f16::utils::check_unary_binary_f16(
        (0..=u16::MAX).map(f16::from_bits),
        core_math_rust::f16::{name},
        core_math::{name}f16,
        {name:?},
    );
}}
"
            )
            .unwrap();
        } else if ["lgamma"].contains(&name.as_str()) {
            writeln!(
                tests,
                "\
#[test]
fn exhaustive() {{
    unsafe extern \"C\" {{
        static mut signgam: core::ffi::c_int;
    }}

    crate::f16::utils::check_unary_binary_f16_i32(
        (0..=u16::MAX).map(f16::from_bits),
        core_math_rust::f16::{name},
        |x| {{
            unsafe {{ signgam = 0; }}
            let y1 = core_math::{name}f16(x);
            let y2 = unsafe {{ signgam }};
            (y1, y2)
        }},
        {name:?},
    );
}}
"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "\
#[test]
fn exhaustive() {{
    crate::f16::utils::check_unary_f16(
        (0..=u16::MAX).map(f16::from_bits),
        core_math_rust::f16::{name},
        core_math::{name}f16,
        {name:?},
    );
}}
"
            )
            .unwrap();
        }

        fs::write(
            port_path
                .join("tests")
                .join("f16")
                .join(format!("{name}.rs")),
            tests,
        )
        .unwrap();

        writeln!(tests_module, "mod {name};").unwrap();
    }

    fs::write(port_path.join("src").join("f16").join("mod.rs"), module).unwrap();

    fs::write(
        port_path.join("tests").join("f16").join("mod.rs"),
        tests_module,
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
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
    )
    .unwrap();
    writeln!(
        module,
        "//! Correctly-rounded functions for binary32 values."
    )
    .unwrap();

    let mut tests_module = String::new();
    write!(
        tests_module,
        "\
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
    )
    .unwrap();
    writeln!(tests_module, "mod utils;").unwrap();

    'skip: for (path, parent, name) in paths {
        if [
            "cos",     // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "lgamma",  // struct {b32u32_u x; float f, df;} tb[] = {...};
            "log10p1", // struct {b32u32_u x; float f, df;} tb[] = {...};
            "log2p1",  // struct {b32u32_u x; float f, df;} tb[] = {...};
            // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "sin", // ^^^
            // struct {union{float arg; uint32_t uarg;}; float sh, sl, ch, cl;} st[] = {...};
            "sincos", // ^^^
            // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "sinh", // ^^^
            // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "tan",    // ^^^
            "tgamma", // struct {b32u32_u x; float f, df;} tb[] = {...};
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
            fs::read_to_string(parent.join(include)).unwrap()
        });
        let port = ReorderFunctionsBorrows::apply(port);
        let port = NoVariableShadowing::apply(port);
        let mut ported = String::new();
        if let Some(comment) = comment {
            write!(ported, "// {comment}\n//\n").unwrap();
        }
        write!(
            ported,
            "\
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/{commit}/src/binary32/{name}/{name}f.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}f");
        RustPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        fs::write(
            port_path.join("src").join("f32").join(format!("{name}.rs")),
            ported,
        )
        .unwrap();

        writeln!(module, "mod {name};").unwrap();
        writeln!(module, "pub use {name}::{name};").unwrap();

        let mut tests = String::new();
        write!(
            tests,
            "\
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
        )
        .unwrap();
        if ["atan2", "atan2pi", "compound", "hypot", "pow"].contains(&name.as_str()) {
            // TODO: test also via fuzzing
            writeln!(
                tests,
                "\
#[test]
fn sample() {{
    let xs = crate::f32::utils::samples_f32();
    crate::f32::utils::check_binary_f32(
        itertools::Itertools::cartesian_product(
            xs.iter().copied(), xs.iter().copied()
        ),
        core_math_rust::f32::{name},
        core_math::{name}f,
        {name:?},
    );
}}

#[test]
fn worst_cases() {{
    crate::f32::utils::check_binary_f32(
        crate::f32::utils::parse_worst_cases_binary_f32(include_str!(concat!(
            core_math_src::SRC!(), \"/src/binary32/{name}/{name}f.wc\"
        ))),
        core_math_rust::f32::{name},
        core_math::{name}f,
        {name:?},
    );
}}
"
            )
            .unwrap();
        } else {
            writeln!(
                tests,
                "\
#[test]
fn exhaustive() {{
    crate::f32::utils::check_unary_f32(
        (0..=u32::MAX).map(f32::from_bits),
        core_math_rust::f32::{name},
        core_math::{name}f,
        {name:?},
    );
}}
"
            )
            .unwrap();
        }

        fs::write(
            port_path
                .join("tests")
                .join("f32")
                .join(format!("{name}.rs")),
            tests,
        )
        .unwrap();

        writeln!(tests_module, "mod {name};").unwrap();
    }

    fs::write(port_path.join("src").join("f32").join("mod.rs"), module).unwrap();

    fs::write(
        port_path.join("tests").join("f32").join("mod.rs"),
        tests_module,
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
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
    )
    .unwrap();
    writeln!(
        module,
        "//! Correctly-rounded functions for binary64 values."
    )
    .unwrap();

    let mut tests_module = String::new();
    write!(
        tests_module,
        "\
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
    )
    .unwrap();
    writeln!(tests_module, "mod utils;").unwrap();

    'skip: for (path, parent, name) in paths {
        if [
            "acosh",   // struct {ushort c0; short c1;} B[] = {...};
            "acospi",  // typedef union { double x; uint32_t i[2]; } union_t;
            "asinh",   // struct {ushort c0; short c1;} B[] = {...};
            "asinpi",  // typedef struct {...} fpcr_bitfield;
            "atan2",   // typedef union { struct {...}; struct {...}; } tint_t;
            "atan2pi", // typedef union { struct {...}; struct {...}; } tint_t;
            "atanh",   // struct {ushort c0; short c1;} B[] = {...};
            "cbrt",    // typedef struct {...} fpcr_bitfield;
            "cospi",   // struct {int iq; double x, r, d;} db[] = {...};
            "lgamma",  // struct {ushort c0; short c1;} B[] = {...};
            "log",     // typedef union { u128 r; struct { uint64_t l; uint64_t h; }; } uint128_t;
            "log10",   // typedef union { u128 r; struct { uint64_t l; uint64_t h; }; } uint128_t;
            "log10p1", // typedef union { u128 r; struct { uint64_t l; uint64_t h; }; } uint128_t;
            "log2",    // struct {ushort c0; short c1;} B[] = {...};
            "log2p1",  // typedef union { u128 r; struct { uint64_t l; uint64_t h; }; } uint128_t;
            "pow",     // typedef union { u128 r; struct { uint64_t l; uint64_t h; }; } uint128_t;
            "rsqrt",   // typedef struct {...} fpcr_bitfield;
            "sincos",  // optional out parameter
            "sinpi",   // struct {int iq; double x, r, d;} db[] = {...};
            "tan",     // typedef union {...} dint64_t;
            "tgamma",  // struct {ushort c0; short c1;} B[] = {...};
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
            fs::read_to_string(parent.join(include)).unwrap()
        });
        let port = ReorderFunctionsBorrows::apply(port);
        let port = NoVariableShadowing::apply(port);
        let mut ported = String::new();
        if let Some(comment) = comment {
            write!(ported, "// {comment}\n//\n").unwrap();
        }
        write!(
            ported,
            "\
// Automatically ported from
// https://gitlab.inria.fr/core-math/core-math/-/blob/{commit}/src/binary64/{name}/{name}.c
// using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
        )
        .unwrap();
        let cr_func = format!("cr_{name}");
        RustPort::write(
            &port,
            |func| (func == cr_func).then_some(name.as_str()),
            comment,
            &mut ported,
        )
        .unwrap();

        fs::write(
            port_path.join("src").join("f64").join(format!("{name}.rs")),
            ported,
        )
        .unwrap();

        writeln!(module, "mod {name};").unwrap();
        writeln!(module, "pub use {name}::{name};").unwrap();

        let mut tests = String::new();
        write!(
            tests,
            "\
// Automatically generated using https://github.com/juntyr/core-math-port.
//
// DO NOT EDIT

"
        )
        .unwrap();
        if ["hypot"].contains(&name.as_str()) {
            // TODO: test also via fuzzing
            writeln!(
                tests,
                "\
#[test]
fn sample() {{
    let xs = crate::f64::utils::samples_f64();
    crate::f64::utils::check_binary_f64(
        itertools::Itertools::cartesian_product(
            xs.iter().copied(), xs.iter().copied()
        ),
        core_math_rust::f64::{name},
        core_math::{name},
        {name:?},
    );
}}

#[test]
fn worst_cases() {{
    crate::f64::utils::check_binary_f64(
        crate::f64::utils::parse_worst_cases_binary_f64(include_str!(concat!(
            core_math_src::SRC!(), \"/src/binary64/{name}/{name}.wc\"
        ))),
        core_math_rust::f64::{name},
        core_math::{name},
        {name:?},
    );
}}
"
            )
            .unwrap();
        } else {
            // TODO: test also via fuzzing
            writeln!(
                tests,
                "\
#[test]
fn sample() {{
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::samples_f64(),
        core_math_rust::f64::{name},
        core_math::{name},
        {name:?},
    );
}}

#[test]
fn worst_cases() {{
    crate::f64::utils::check_unary_f64(
        crate::f64::utils::parse_worst_cases_unary_f64(include_str!(concat!(
            core_math_src::SRC!(), \"/src/binary64/{name}/{name}.wc\"
        ))),
        core_math_rust::f64::{name},
        core_math::{name},
        {name:?},
    );
}}
"
            )
            .unwrap();
        }

        fs::write(
            port_path
                .join("tests")
                .join("f64")
                .join(format!("{name}.rs")),
            tests,
        )
        .unwrap();

        writeln!(tests_module, "mod {name};").unwrap();
    }

    fs::write(port_path.join("src").join("f64").join("mod.rs"), module).unwrap();

    fs::write(
        port_path.join("tests").join("f64").join("mod.rs"),
        tests_module,
    )
    .unwrap();
}

trait RustPortWritable {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result;
}

impl RustPortWritable for ExpressionUnit {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_unit(self, writer)
    }
}

impl RustPortWritable for ExpressionF16 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_f16(self, writer)
    }
}

impl RustPortWritable for ExpressionF32 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_f32(self, writer)
    }
}

impl RustPortWritable for ExpressionF64 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_f64(self, writer)
    }
}

impl RustPortWritable for ExpressionU16 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_u16(self, writer)
    }
}

impl RustPortWritable for ExpressionU32 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_u32(self, writer)
    }
}

impl RustPortWritable for ExpressionI32 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_i32(self, writer)
    }
}

impl RustPortWritable for ExpressionU64 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_u64(self, writer)
    }
}

impl RustPortWritable for ExpressionI64 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_i64(self, writer)
    }
}

impl RustPortWritable for ExpressionU128 {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_u128(self, writer)
    }
}

impl RustPortWritable for ExpressionFloatingException {
    fn write(&self, writer: &mut impl fmt::Write) -> fmt::Result {
        RustPort::write_expression_floating_exception(self, writer)
    }
}

struct RustPort;

impl RustPort {
    fn write_any<T: RustPortWritable>(x: &T, writer: &mut impl fmt::Write) -> fmt::Result {
        x.write(writer)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    pub fn write<'a>(
        port: &Port,
        export_function: impl Fn(&str) -> Option<&'a str>,
        export_comment: Option<&str>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        for (name, constant) in &port.constants {
            match constant {
                ConstantExpression::F16(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::F16, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_f16(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::F32(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::F32, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_f32(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::F64(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::F64, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_f64(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::U16(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::U16, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_u16(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::U32(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::U32, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_u32(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::I32(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::I32, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_i32(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::U64(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::U64, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_u64(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::I64(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::I64, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_i64(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::U128(x) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": ")?;
                    Self::write_type(&Type::U128, writer)?;
                    writer.write_str(" = ")?;
                    Self::write_u128(*x, writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableU16(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayU16 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_u16(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableU32(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayU32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_u32(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableI32(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayI32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_i32(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableU64(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayU64 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_u64(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableU128(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayU128 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_u128(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableF16(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayF16 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_f16(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableF32(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayF32 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_f32(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
                ConstantExpression::TableF64(array) => {
                    writer.write_str("const ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str(": &")?;
                    Self::write_type(
                        &Type::ArrayF64 {
                            shape: TableShapeVec::Array(Vec::from(array.shape())),
                        },
                        writer,
                    )?;
                    writer.write_str(" = &")?;
                    Self::write_array_f64(array.view(), writer)?;
                    writer.write_str(";\n")?;
                }
            }
        }

        for (name, function) in &port.functions {
            let export = export_function(name.as_str());
            if export.is_some() {
                if let Some(comment) = export_comment {
                    writer.write_fmt(format_args!("/// {comment}\n"))?;
                }
                writer.write_str("pub ")?;
            }
            writer.write_str("fn ")?;
            let mut out_parameters = Vec::with_capacity(1);
            if let Some(name) = export {
                Self::write_identifier(name, writer)?;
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
                        for (name, ty) in parameters {
                            #[expect(clippy::unimplemented)]
                            if name == "out" {
                                unimplemented!("out parameter name is reserved");
                            }
                            if let Type::Out(ty) = ty {
                                out_parameters.push((name.as_str(), &**ty));
                            }
                        }
                    }
                }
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
                                    | Type::U128) => {
                                        if i > 0 {
                                            writer.write_str(", ")?;
                                        }
                                        Self::write_identifier(name, writer)?;
                                        writer.write_str(": ")?;
                                        Self::write_type(ty, writer)?;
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
                    writer.write_char(')')?;
                    if !out_parameters.is_empty() {
                        writer.write_str(" -> (")?;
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
                            | Type::U128) => {
                                Self::write_type(ty, writer)?;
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
                    if !out_parameters.is_empty() {
                        writer.write_char(')')?;
                    }
                    writer.write_str(" {\n")?;

                    for (name, ty) in &out_parameters {
                        if *name == "out" {
                            continue;
                        }
                        let name = String::from(*name);
                        Self::write_variable_declaration(
                            &match *ty {
                                Type::Bool => VariableDeclaration::Bool { name },
                                Type::F16 => VariableDeclaration::F16 { name },
                                Type::F32 => VariableDeclaration::F32 { name },
                                Type::F64 => VariableDeclaration::F64 { name },
                                Type::U16 => VariableDeclaration::U16 { name },
                                Type::U32 => VariableDeclaration::U32 { name },
                                Type::I32 => VariableDeclaration::I32 { name },
                                Type::U64 => VariableDeclaration::U64 { name },
                                Type::I64 => VariableDeclaration::I64 { name },
                                Type::U128 => VariableDeclaration::U128 { name },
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
                            },
                            writer,
                        )?;
                        writer.write_char('\n')?;
                    }
                    writer.write_str("let out = ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str("_impl(")?;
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
                                if matches!(ty, Type::Out(_)) {
                                    writer.write_str("&mut ")?;
                                }
                                Self::write_identifier(name, writer)?;
                            }
                        }
                    }
                    writer.write_str(");\n")?;
                    writer.write_char('(')?;
                    for (i, (name, _ty)) in out_parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        Self::write_identifier(name, writer)?;
                    }
                    writer.write_str(")\n}\n")?;
                    writer.write_str("fn ")?;
                    Self::write_identifier(name, writer)?;
                    writer.write_str("_impl")?;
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
                        if let Type::F16
                        | Type::F32
                        | Type::F64
                        | Type::U16
                        | Type::U32
                        | Type::I32
                        | Type::U64
                        | Type::I64 = ty
                        {
                            writer.write_str("mut ")?;
                        }
                        Self::write_identifier(name, writer)?;
                        writer.write_str(": ")?;
                        if let Type::ArrayF16 { .. }
                        | Type::ArrayF32 { .. }
                        | Type::ArrayF64 { .. }
                        | Type::ArrayU16 { .. }
                        | Type::ArrayU32 { .. }
                        | Type::ArrayI32 { .. }
                        | Type::ArrayU64 { .. } = ty
                        {
                            writer.write_char('&')?;
                        }
                        Self::write_type(ty, writer)?;
                    }
                }
            }
            match function {
                Function::Unit { statements, .. } => {
                    writer.write_str(") {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::F16 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::F16, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::F32 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::F32, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::F64 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::F64, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U16 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::U16, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U32 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::U32, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::I32 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::I32, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U64 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::U64, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::I64 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::I64, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::U128 { statements, .. } => {
                    writer.write_str(") -> ")?;
                    Self::write_type(&Type::U128, writer)?;
                    writer.write_str(" {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                Function::FloatingException { statements, .. } => {
                    writer.write_str(") {\n")?;
                    for statement in statements {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
            }
            writer.write_str("}\n")?;
        }

        Ok(())
    }

    fn write_f16(x: f16, writer: &mut impl fmt::Write) -> fmt::Result {
        if x.is_nan() {
            return writer.write_str("f16::NAN");
        }
        if x == f16::INFINITY {
            return writer.write_str("f16::INFINITY");
        }
        if x == f16::NEG_INFINITY {
            return writer.write_str("f16::NEG_INFINITY");
        }
        writer.write_fmt(format_args!("{x:?}"))?;
        writer.write_str("_f16")
    }

    fn write_f32(x: f32, writer: &mut impl fmt::Write) -> fmt::Result {
        if x.is_nan() {
            return writer.write_str("f32::NAN");
        }
        if x == f32::INFINITY {
            return writer.write_str("f32::INFINITY");
        }
        if x == f32::NEG_INFINITY {
            return writer.write_str("f32::NEG_INFINITY");
        }
        writer.write_fmt(format_args!("{x:?}"))?;
        writer.write_str("_f32")
    }

    fn write_f64(x: f64, writer: &mut impl fmt::Write) -> fmt::Result {
        if x.is_nan() {
            return writer.write_str("f64::NAN");
        }
        if x == f64::INFINITY {
            return writer.write_str("f64::INFINITY");
        }
        if x == f64::NEG_INFINITY {
            return writer.write_str("f64::NEG_INFINITY");
        }
        writer.write_fmt(format_args!("{x:?}"))?;
        writer.write_str("_f64")
    }

    fn write_u16(x: u16, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_u16")
    }

    fn write_u32(x: u32, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_u32")
    }

    fn write_i32(x: i32, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_i32")
    }

    fn write_u64(x: u64, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_u64")
    }

    fn write_i64(x: i64, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_i64")
    }

    fn write_u128(x: u128, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_u128")
    }

    fn write_usize(x: usize, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))?;
        writer.write_str("_usize")
    }

    fn write_bool(x: bool, writer: &mut impl fmt::Write) -> fmt::Result {
        writer.write_fmt(format_args!("{x}"))
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_type(ty: &Type, writer: &mut impl fmt::Write) -> fmt::Result {
        match ty {
            Type::Bool => writer.write_str("bool"),
            Type::F16 => writer.write_str("f16"),
            Type::F32 => writer.write_str("f32"),
            Type::F64 => writer.write_str("f64"),
            Type::U16 => writer.write_str("u16"),
            Type::U32 => writer.write_str("u32"),
            Type::I32 => writer.write_str("i32"),
            Type::U64 => writer.write_str("u64"),
            Type::I64 => writer.write_str("i64"),
            Type::U128 => writer.write_str("u128"),
            Type::ArrayU16 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::U16, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayU32 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::U32, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayI32 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::I32, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayU64 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::U64, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayU128 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::U128, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayF16 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::F16, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayF32 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::F32, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::ArrayF64 { shape } => {
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char('[')?;
                }
                {
                    let (TableShapeVec::Array(shape) | TableShapeVec::Slice(shape)) = shape;
                    for _ in shape {
                        writer.write_char('[')?;
                    }
                    Self::write_type(&Type::F64, writer)?;
                    for s in shape.iter().rev() {
                        writer.write_fmt(format_args!("; {s}]"))?;
                    }
                }
                if let TableShapeVec::Slice(_) = shape {
                    writer.write_char(']')?;
                }
                Ok(())
            }
            Type::FloatingException => writer.write_str("()"),
            Type::Out(ty) => {
                writer.write_str("&mut ")?;
                Self::write_type(ty, writer)
            }
        }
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u16(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u32(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_i32(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u64(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_u128(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_f16(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_f32(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_array_f64(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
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

        writer.write_char('[')?;
        for (i, array) in array.axis_iter(Axis(0)).enumerate() {
            if i > 0 {
                writer.write_str(", ")?;
            }
            Self::write_dynamic_array_f64(array, writer)?;
        }
        writer.write_char(']')?;
        Ok(())
    }

    fn write_identifier(name: &str, writer: &mut impl fmt::Write) -> fmt::Result {
        if [
            // Rust strict keywords, see
            // https://doc.rust-lang.org/reference/keywords.html#r-lex.keywords.strict.list
            "_",
            "as",
            "async",
            "await",
            "break",
            "const",
            "continue",
            "crate",
            "dyn",
            "else",
            "enum",
            "extern",
            "false",
            "fn",
            "for",
            "if",
            "impl",
            "in",
            "let",
            "loop",
            "match",
            "mod",
            "move",
            "mut",
            "pub",
            "ref",
            "return",
            "self",
            "Self",
            "static",
            "struct",
            "super",
            "trait",
            "true",
            "type",
            "unsafe",
            "use",
            "where",
            "while",
            // Rust reserved keywords, see
            // https://doc.rust-lang.org/reference/keywords.html#r-lex.keywords.reserved.list
            "abstract",
            "become",
            "box",
            "do",
            "final",
            "gen",
            "macro",
            "override",
            "priv",
            "try",
            "typeof",
            "unsized",
            "virtual",
            "yield",
            // Rust weak keywords, see
            // https://doc.rust-lang.org/reference/keywords.html#r-lex.keywords.weak
            "'static",
            "macro_rules",
            "raw",
            "safe",
            "union",
        ]
        .contains(&name)
        {
            writer.write_str("r#")?;
        }
        writer.write_str(name)?;
        if ["Ok", "Err", "Some", "None"].contains(&name) {
            writer.write_char('_')?;
        }
        Ok(())
    }

    #[allow(clippy::too_many_lines)] // FIXME
    fn write_statement<T: TypedExpression + RustPortWritable>(
        statement: &PortedStatement<T>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match statement {
            PortedStatement::VariableDeclaration(declaration) => {
                Self::write_variable_declaration(declaration, writer)
            }
            PortedStatement::VariableAssignment(assignment) => {
                Self::write_variable_assignment(assignment, writer)
            }
            PortedStatement::Scope(statements) => {
                writer.write_str("{\n")?;
                for statement in statements {
                    Self::write_statement(statement, writer)?;
                    writer.write_char('\n')?;
                }
                writer.write_char('}')
            }
            PortedStatement::If {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" {\n")?;
                for statement in then {
                    Self::write_statement(statement, writer)?;
                    writer.write_char('\n')?;
                }
                if let Some(r#else) = r#else {
                    writer.write_str("} else {\n")?;
                    for statement in r#else {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                }
                writer.write_char('}')
            }
            PortedStatement::Return(expr) => {
                writer.write_str("return ")?;
                Self::write_any(&**expr, writer)?;
                writer.write_char(';')
            }
            PortedStatement::MatchI32 { expression, cases } => {
                writer.write_str("match ")?;
                Self::write_expression_i32(expression, writer)?;
                writer.write_str("{\n")?;
                let mut has_default = false;
                for (case, branch) in cases {
                    match case {
                        None => {
                            has_default = true;
                            writer.write_char('_')?;
                        }
                        Some(case) => Self::write_i32(*case, writer)?,
                    }
                    writer.write_str(" => {\n")?;
                    for statement in branch {
                        Self::write_statement(statement, writer)?;
                        writer.write_char('\n')?;
                    }
                    writer.write_str("},\n")?;
                }
                if !has_default {
                    writer.write_str("_ => (),")?;
                }
                writer.write_str("\n}")
            }
            PortedStatement::Loop(body) => {
                writer.write_str("loop {\n")?;
                for statement in body {
                    Self::write_statement(statement, writer)?;
                    writer.write_char('\n')?;
                }
                writer.write_char('}')
            }
            PortedStatement::FunctionCall { name, arguments } => {
                writer.write_str("let _: () = ")?;
                Self::write_identifier(name, writer)?;
                writer.write_char('(')?;
                for (i, arg) in arguments.iter().enumerate() {
                    if i > 0 {
                        writer.write_str(", ")?;
                    }
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_str(");")
            }
            PortedStatement::Print { format, arguments } => {
                writer.write_str("eprint!(\"")?;
                for msg in format {
                    if msg == "%%" {
                        writer.write_char('%')?;
                    } else if msg.starts_with('%') {
                        writer.write_str("{}")?;
                    } else {
                        writer.write_str(&msg.replace('{', "{{").replace('}', "}}"))?;
                    }
                }
                writer.write_str("\"")?;
                for arg in arguments {
                    writer.write_str(", ")?;
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_str(");")
            }
            PortedStatement::Break => writer.write_str("break;"),
            PortedStatement::Panic => {
                writer.write_str("#[expect(clippy::unreachable)] { unreachable!(); }")
            }
        }
    }

    #[allow(clippy::too_many_lines)] // FIXME
    fn write_variable_declaration(
        declaration: &VariableDeclaration,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match declaration {
            VariableDeclaration::Bool { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::Bool, writer)?;
                writer.write_str(" = ")?;
                Self::write_bool(false, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::F16 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::F16, writer)?;
                writer.write_str(" = ")?;
                Self::write_f16(0.0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::F32 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::F32, writer)?;
                writer.write_str(" = ")?;
                Self::write_f32(0.0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::F64 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::F64, writer)?;
                writer.write_str(" = ")?;
                Self::write_f64(0.0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::U16 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::U16, writer)?;
                writer.write_str(" = ")?;
                Self::write_u16(0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::U32 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::U32, writer)?;
                writer.write_str(" = ")?;
                Self::write_u32(0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::I32 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::I32, writer)?;
                writer.write_str(" = ")?;
                Self::write_i32(0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::U64 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::U64, writer)?;
                writer.write_str(" = ")?;
                Self::write_u64(0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::I64 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::I64, writer)?;
                writer.write_str(" = ")?;
                Self::write_i64(0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::U128 { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::U128, writer)?;
                writer.write_str(" = ")?;
                Self::write_u128(0, writer)?;
                writer.write_char(';')
            }
            VariableDeclaration::TableU16 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayU16 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableU32 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayU32 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableI32 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayI32 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableU64 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayU64 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableU128 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayU128 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableF16 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayF16 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableF32 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayF32 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::TableF64 { name, shape } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": &")?;
                Self::write_type(
                    &Type::ArrayF64 {
                        shape: shape.clone(),
                    },
                    writer,
                )?;
                writer.write_char(';')
            }
            VariableDeclaration::FloatingException { name } => {
                writer.write_str("let mut ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(": ")?;
                Self::write_type(&Type::FloatingException, writer)?;
                writer.write_str(" = ();")
            }
        }
    }

    fn write_variable_assignment(
        assignment: &VariableAssignment,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        #[expect(clippy::branches_sharing_code)]
        match assignment {
            VariableAssignment::Normal { name, expr } => {
                if matches!(
                    &**expr,
                    AnyExpression::TableF64(ExpressionTableF64::Dynamic(_))
                ) {
                    writer.write_str("let my_rust_port_array_scratch;\n")?; // FIXME
                }
                Self::write_identifier(name, writer)?;
                writer.write_str(" = ")?;
                Self::write_any_expression(expr, writer)?;
                writer.write_char(';')
            }
            VariableAssignment::Out { name, expr } => {
                writer.write_char('*')?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" = ")?;
                Self::write_any_expression(expr, writer)?;
                writer.write_char(';')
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
            ExpressionUnit::Unit => writer.write_str("()"),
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

    fn write_expression_f16(expr: &ExpressionF16, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionF16::Constant(value) => Self::write_f16(*value, writer),
            ExpressionF16::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionF16::F16FromBits(expr) => {
                writer.write_str("f16::from_bits(")?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF16::F32AsF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(") as f16")
            }
            ExpressionF16::F64AsF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(") as f16")
            }
            ExpressionF16::I32AsF16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(") as f16")
            }
            ExpressionF16::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_f16(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_f16(r#else, writer)?;
                writer.write_str(" }")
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
                    Self::write_any_expression(arg, writer)?;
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
                writer.write_str("f32::from_bits(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::F32FromF16(expr) => {
                writer.write_str("f32::from(")?;
                Self::write_expression_f16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::F64AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(") as f32")
            }
            ExpressionF32::U32AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(") as f32")
            }
            ExpressionF32::I32AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(") as f32")
            }
            ExpressionF32::I64AsF32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(") as f32")
            }
            ExpressionF32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_f32(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_f32(r#else, writer)?;
                writer.write_str(" }")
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
                writer.write_str("f32::mul_add(")?;
                Self::write_expression_f32(a, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(b, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(c, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Copysign { left, right } => {
                writer.write_str("f32::copysign(")?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::FMin { left, right } => {
                // fmin ignores NaNs
                writer.write_str("f32::min(")?;
                Self::write_expression_f32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::FMax { left, right } => {
                // fmax ignores NaNs
                writer.write_str("f32::max(")?;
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
                writer.write_str("f32::sqrt(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Abs(expr) => {
                writer.write_str("f32::abs(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::Floor(expr) => {
                writer.write_str("f32::floor(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::RoundTiesEven(expr) => {
                writer.write_str("f32::round_ties_even(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF32::RoundTiesAwayFromZero(expr) => {
                writer.write_str("f32::round(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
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
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_f64(expr: &ExpressionF64, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionF64::Constant(value) => Self::write_f64(*value, writer),
            ExpressionF64::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionF64::AsMut(name) => {
                writer.write_str("&mut ")?;
                Self::write_identifier(name, writer)
            }
            ExpressionF64::Deref(name) => {
                writer.write_char('*')?;
                Self::write_identifier(name, writer)
            }
            ExpressionF64::F64FromBits(expr) => {
                writer.write_str("f64::from_bits(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::F64FromF16(expr) => {
                writer.write_str("f64::from(")?;
                Self::write_expression_f16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::F64FromF32(expr) => {
                writer.write_str("f64::from(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::F64FromI32(expr) => {
                writer.write_str("f64::from(")?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::U64AsF64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(") as f64")
            }
            ExpressionF64::I64AsF64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(") as f64")
            }
            ExpressionF64::Negate(expr) => {
                writer.write_str("-(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Sqrt(expr) => {
                writer.write_str("f64::sqrt(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Abs(expr) => {
                writer.write_str("f64::abs(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Floor(expr) => {
                writer.write_str("f64::floor(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::RoundTiesEven(expr) => {
                writer.write_str("f64::round_ties_even(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::RoundTiesAwayFromZero(expr) => {
                writer.write_str("f64::round(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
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
                writer.write_str("f64::mul_add(")?;
                Self::write_expression_f64(a, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f64(b, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f64(c, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::Copysign { left, right } => {
                writer.write_str("f64::copysign(")?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::FMax { left, right } => {
                // fmax ignores NaNs
                writer.write_str("f64::max(")?;
                Self::write_expression_f64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_f64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionF64::LoadExponent { x, exp } => {
                writer.write_str("crate::utils::ldexp(")?;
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
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_f64(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_f64(r#else, writer)?;
                writer.write_str(" }")
            }
            ExpressionF64::FunctionCall { name, arguments } => {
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

    fn write_expression_u16(expr: &ExpressionU16, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU16::Constant(value) => Self::write_u16(*value, writer),
            ExpressionU16::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionU16::U32AsU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(") as u16")
            }
            ExpressionU16::I32AsU16(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(") as u16")
            }
            ExpressionU16::F16ToBits(expr) => {
                writer.write_str("f16::to_bits(")?;
                Self::write_expression_f16(expr, writer)?;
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
                    Self::write_any_expression(arg, writer)?;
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
                writer.write_str("u32::from(")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::U32FromU16(expr) => {
                writer.write_str("u32::from(")?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::I32AsU32(expr) => {
                writer.write_str("i32::cast_unsigned(")?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::F32ToBits(expr) => {
                writer.write_str("f32::to_bits(")?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::F32AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(") as u32")
            }
            ExpressionU32::F64AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(") as u32")
            }
            ExpressionU32::U64AsU32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(") as u32")
            }
            ExpressionU32::BinaryNot(expr) => {
                writer.write_str("!(")?;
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
                writer.write_str("u32::wrapping_add(")?; // FIXME
                Self::write_expression_u32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Subtract { left, right } => {
                writer.write_str("u32::wrapping_sub(")?; // FIXME
                Self::write_expression_u32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::PostDecrement(name) => {
                writer.write_str("{ ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" -= 1; ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" + 1 }")
            }
            ExpressionU32::Multiply { left, right } => {
                writer.write_str("u32::wrapping_mul(")?; // FIXME
                Self::write_expression_u32(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u32(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u32(left, writer)?;
                writer.write_str(") / (")?;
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
                writer.write_str("u32::wrapping_neg(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_u32(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_u32(r#else, writer)?;
                writer.write_str(" }")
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
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_char(')')
            }
            ExpressionU32::CountLeadingZerosU32(expr) => {
                writer.write_str("u32::leading_zeros(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::CountLeadingZerosU64(expr) => {
                writer.write_str("u64::leading_zeros(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::CountTrailingZerosU32(expr) => {
                writer.write_str("u32::trailing_zeros(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::CountTrailingZerosU64(expr) => {
                writer.write_str("u64::trailing_zeros(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU32::CountOnesU32(expr) => {
                writer.write_str("u32::count_ones(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_i32(expr: &ExpressionI32, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionI32::Constant(value) => Self::write_i32(*value, writer),
            ExpressionI32::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionI32::AsMut(name) => {
                writer.write_str("&mut ")?;
                Self::write_identifier(name, writer)
            }
            ExpressionI32::Deref(name) => {
                writer.write_char('*')?;
                Self::write_identifier(name, writer)
            }
            ExpressionI32::U32AsI32(expr) => {
                writer.write_str("u32::cast_signed(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::U64AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(") as i32")
            }
            ExpressionI32::I64AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(") as i32")
            }
            ExpressionI32::U128AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u128(expr, writer)?;
                writer.write_str(") as i32")
            }
            ExpressionI32::I32FromBool(expr) => {
                writer.write_str("i32::from(")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::I32FromU16(expr) => {
                writer.write_str("i32::from(")?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI32::F32AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f32(expr, writer)?;
                writer.write_str(") as i32")
            }
            ExpressionI32::F64AsI32(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(") as i32")
            }
            ExpressionI32::BinaryNot(expr) => {
                writer.write_str("!(")?;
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
                writer.write_str("{ ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" -= 1; ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" }")
            }
            ExpressionI32::PostIncrement(name) => {
                writer.write_str("{ ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" += 1; ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" - 1 }")
            }
            ExpressionI32::PostDecrement(name) => {
                writer.write_str("{ ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" -= 1; ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" + 1 }")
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
                writer.write_str(") / (")?;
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
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_i32(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_i32(r#else, writer)?;
                writer.write_str(" }")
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
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_char(')')
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_u64(expr: &ExpressionU64, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU64::Constant(value) => Self::write_u64(*value, writer),
            ExpressionU64::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionU64::AsMut(name) => {
                writer.write_str("&mut ")?;
                Self::write_identifier(name, writer)
            }
            ExpressionU64::Deref(name) => {
                writer.write_char('*')?;
                Self::write_identifier(name, writer)
            }
            ExpressionU64::F64ToBits(expr) => {
                writer.write_str("f64::to_bits(")?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::I32AsU64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(") as u64")
            }
            ExpressionU64::I64AsU64(expr) => {
                writer.write_str("i64::cast_unsigned(")?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::F64AsU64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(") as u64")
            }
            ExpressionU64::U64FromBool(expr) => {
                writer.write_str("u64::from(")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::U64FromU16(expr) => {
                writer.write_str("u64::from(")?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::U64FromU32(expr) => {
                writer.write_str("u64::from(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::U128AsU64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u128(expr, writer)?;
                writer.write_str(") as u64")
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
                writer.write_str("!(")?;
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
                writer.write_str("u64::wrapping_add(")?; // FIXME
                Self::write_expression_u64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Subtract { left, right } => {
                writer.write_str("u64::wrapping_sub(")?; // FIXME
                Self::write_expression_u64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Multiply { left, right } => {
                writer.write_str("u64::wrapping_mul(")?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u64(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU64::Divide { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u64(left, writer)?;
                writer.write_str(") / (")?;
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
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_u64(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_u64(r#else, writer)?;
                writer.write_str(" }")
            }
            ExpressionU64::FunctionCall { name, arguments } => {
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
    fn write_expression_i64(expr: &ExpressionI64, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionI64::Constant(value) => Self::write_i64(*value, writer),
            ExpressionI64::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionI64::AsMut(name) => {
                writer.write_str("&mut ")?;
                Self::write_identifier(name, writer)
            }
            ExpressionI64::Deref(name) => {
                writer.write_char('*')?;
                Self::write_identifier(name, writer)
            }
            ExpressionI64::I64FromBool(expr) => {
                writer.write_str("i64::from(")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::I64FromU16(expr) => {
                writer.write_str("i64::from(")?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::I64FromI32(expr) => {
                writer.write_str("i64::from(")?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::I64FromU32(expr) => {
                writer.write_str("i64::from(")?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::U64AsI64(expr) => {
                writer.write_str("u64::cast_signed(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionI64::F64AsI64(expr) => {
                writer.write_char('(')?;
                Self::write_expression_f64(expr, writer)?;
                writer.write_str(") as i64")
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
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_i64(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_i64(r#else, writer)?;
                writer.write_str(" }")
            }
            ExpressionI64::FunctionCall { name, arguments } => {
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
    fn write_expression_u128(expr: &ExpressionU128, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionU128::Constant(value) => Self::write_u128(*value, writer),
            ExpressionU128::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionU128::AsMut(name) => {
                writer.write_str("&mut ")?;
                Self::write_identifier(name, writer)
            }
            ExpressionU128::Deref(name) => {
                writer.write_char('*')?;
                Self::write_identifier(name, writer)
            }
            ExpressionU128::I32AsU128(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(") as u128")
            }
            ExpressionU128::I64AsU128(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(") as u128")
            }
            ExpressionU128::U128FromU64(expr) => {
                writer.write_str("u128::from(")?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::BinaryAnd { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") & (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::BinaryOr { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") | (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::BinaryXor { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") ^ (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::ShiftLeft { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") << (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::ShiftRight { left, right } => {
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") >> (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::Add { left, right } => {
                writer.write_str("u128::wrapping_add(")?; // FIXME
                Self::write_expression_u128(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::Subtract { left, right } => {
                writer.write_str("u128::wrapping_sub(")?; // FIXME
                Self::write_expression_u128(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionU128::Multiply { left, right } => {
                writer.write_str("u128::wrapping_mul(")?; // FIXME
                Self::write_expression_u128(left, writer)?;
                writer.write_str(", ")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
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
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_u128(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_u128(r#else, writer)?;
                writer.write_str(" }")
            }
            ExpressionU128::FunctionCall { name, arguments } => {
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

    fn write_expression_usize(expr: &ExpressionUsize, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionUsize::Constant(value) => Self::write_usize(*value, writer),
            ExpressionUsize::UsizeFromU16(expr) => {
                writer.write_str("usize::from(")?;
                Self::write_expression_u16(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionUsize::U32AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u32(expr, writer)?;
                writer.write_str(") as usize")
            }
            ExpressionUsize::I32AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i32(expr, writer)?;
                writer.write_str(") as usize")
            }
            ExpressionUsize::U64AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_u64(expr, writer)?;
                writer.write_str(") as usize")
            }
            ExpressionUsize::I64AsUsize(expr) => {
                writer.write_char('(')?;
                Self::write_expression_i64(expr, writer)?;
                writer.write_str(") as usize")
            }
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn write_expression_bool(expr: &ExpressionBool, writer: &mut impl fmt::Write) -> fmt::Result {
        match expr {
            ExpressionBool::Constant(value) => Self::write_bool(*value, writer),
            ExpressionBool::Identifier(name) => Self::write_identifier(name, writer),
            ExpressionBool::Not(expr) => {
                writer.write_str("!(")?;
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
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") > (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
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
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") >= (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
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
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") < (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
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
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") <= (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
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
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") == (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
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
                writer.write_char('(')?;
                Self::write_expression_u128(left, writer)?;
                writer.write_str(") != (")?;
                Self::write_expression_u128(right, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LogicalAnd { lhs, rhs } => {
                writer.write_char('(')?;
                Self::write_expression_bool(lhs, writer)?;
                writer.write_str(") && (")?;
                Self::write_expression_bool(rhs, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::LogicalOr { lhs, rhs } => {
                writer.write_char('(')?;
                Self::write_expression_bool(lhs, writer)?;
                writer.write_str(") || (")?;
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
            ExpressionBool::Likely(expr) => {
                writer.write_str("crate::utils::likely(")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
            ExpressionBool::Unlikely(expr) => {
                writer.write_str("crate::utils::unlikely(")?;
                Self::write_expression_bool(expr, writer)?;
                writer.write_char(')')
            }
        }
    }

    fn write_expression_table_u16(
        expr: &ExpressionTableU16,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU16::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_u16(value.view(), writer)
            }
            ExpressionTableU16::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU16::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_u16(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_u32(
        expr: &ExpressionTableU32,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU32::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_u32(value.view(), writer)
            }
            ExpressionTableU32::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU32::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_u32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_i32(
        expr: &ExpressionTableI32,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableI32::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_i32(value.view(), writer)
            }
            ExpressionTableI32::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableI32::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_i32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_u64(
        expr: &ExpressionTableU64,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU64::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_u64(value.view(), writer)
            }
            ExpressionTableU64::Identifier { name, .. } => Self::write_identifier(name, writer),
            #[expect(clippy::unimplemented)]
            ExpressionTableU64::TableF64ToBits(_) => {
                unimplemented!("table casts are not supported")
            }
            ExpressionTableU64::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_u64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_u128(
        expr: &ExpressionTableU128,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableU128::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_u128(value.view(), writer)
            }
            ExpressionTableU128::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableU128::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_u128(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
        }
    }

    fn write_expression_table_f16(
        expr: &ExpressionTableF16,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableF16::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_f16(value.view(), writer)
            }
            ExpressionTableF16::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableF16::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_f16(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionTableF16::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_table_f16(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_table_f16(r#else, writer)?;
                writer.write_str(" }")
            }
        }
    }

    fn write_expression_table_f32(
        expr: &ExpressionTableF32,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableF32::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_f32(value.view(), writer)
            }
            ExpressionTableF32::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableF32::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_f32(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionTableF32::Conditional {
                condition,
                then,
                r#else,
            } => {
                writer.write_str("if ")?;
                Self::write_expression_bool(condition, writer)?;
                writer.write_str(" { ")?;
                Self::write_expression_table_f32(then, writer)?;
                writer.write_str(" } else { ")?;
                Self::write_expression_table_f32(r#else, writer)?;
                writer.write_str(" }")
            }
        }
    }

    fn write_expression_table_f64(
        expr: &ExpressionTableF64,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        match expr {
            ExpressionTableF64::Constant(value) => {
                writer.write_char('&')?;
                Self::write_array_f64(value.view(), writer)
            }
            ExpressionTableF64::Dynamic(value) => {
                writer.write_str("{ my_rust_port_array_scratch = ")?; // FIXME
                Self::write_dynamic_array_f64(value.view(), writer)?;
                writer.write_str("; &my_rust_port_array_scratch }")
            }
            ExpressionTableF64::Identifier { name, .. } => Self::write_identifier(name, writer),
            ExpressionTableF64::Index { table, index } => {
                writer.write_str("&(")?;
                Self::write_expression_table_f64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(index, writer)?;
                writer.write_char(']')
            }
            ExpressionTableF64::SliceFrom { table, start } => {
                writer.write_str("&(")?;
                Self::write_expression_table_f64(table, writer)?;
                writer.write_str(")[")?;
                Self::write_expression_usize(start, writer)?;
                writer.write_str("..]")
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
                    Self::write_any_expression(arg, writer)?;
                }
                writer.write_char(')')
            }
        }
    }
}
