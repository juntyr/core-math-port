use std::{
    fmt::{self, Write},
    fs,
    path::Path,
    process::Command,
};

use core_math_port::*;

fn main() {
    let commit = compute_core_math_commit();

    port_f16(&commit);
    port_f32(&commit);
    port_f64(&commit);

    run_cargo_fix_format();
}

fn compute_core_math_commit() -> String {
    let mut git = Command::new("git");
    git.current_dir("core-math");
    git.arg("rev-parse");
    git.arg("HEAD");
    let commit = String::from_utf8(git.output().unwrap().stdout).unwrap();
    String::from(commit.trim())
}

fn run_cargo_fix_format() {
    for _ in 0..2 {
        let mut cargo = Command::new("cargo");
        cargo.arg("fix");
        cargo.arg("--allow-dirty");
        cargo.arg("-p");
        cargo.arg("core-math-pyo3-numpy-port");
        cargo.arg("--all-features");
        cargo.status().unwrap();

        let mut cargo = Command::new("cargo");
        cargo.arg("clippy");
        cargo.arg("--fix");
        cargo.arg("--allow-dirty");
        cargo.arg("-p");
        cargo.arg("core-math-pyo3-numpy-port");
        cargo.arg("--all-features");
        cargo.status().unwrap();
    }

    let mut cargo = Command::new("cargo");
    cargo.arg("fmt");
    cargo.arg("-p");
    cargo.arg("core-math-pyo3-numpy-port");
    cargo.status().unwrap();
}

fn port_f16(commit: &str) {
    let mut paths = Vec::new();
    for entry in std::fs::read_dir("core-math/src/binary16").unwrap() {
        let entry = entry.unwrap();
        let name = entry.file_name().into_string().unwrap();
        let mut filename = name.clone();
        filename.push_str("f16.c");
        let path = entry.path().join(filename);

        if path.exists() {
            paths.push((path, name));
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

    let mut exports = Vec::with_capacity(paths.len());

    'skip: for (path, name) in paths {
        if [
            "compound", // while condition post increment expression
        ]
        .contains(&name.as_str())
        {
            continue 'skip;
        }

        let source = std::fs::read_to_string(&path).unwrap();
        let port = Port::parse(source.as_str());
        let mut ported = String::new();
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
        RustPort::write(&port, "f16", |func| func == cr_func, &mut ported).unwrap();

        writeln!(module, "mod {name};").unwrap();

        fs::write(
            Path::new("ports/core-math-pyo3-numpy-port/src/f16").join(format!("{name}.rs")),
            ported,
        )
        .unwrap();

        exports.push((name, cr_func));
    }

    writeln!(module, "#[pyo3::pymodule]").unwrap();
    writeln!(module, "pub mod f16 {{").unwrap();
    for (r#mod, func) in exports {
        writeln!(module, "#[pymodule_export]").unwrap();
        writeln!(module, "use super::{mod}::{func};").unwrap();
    }
    writeln!(module, "}}").unwrap();

    fs::write(
        Path::new("ports/core-math-pyo3-numpy-port/src/f16/mod.rs"),
        module,
    )
    .unwrap();
}

fn port_f32(commit: &str) {
    let mut paths = Vec::new();
    for entry in std::fs::read_dir("core-math/src/binary32").unwrap() {
        let entry = entry.unwrap();
        let name = entry.file_name().into_string().unwrap();
        let mut filename = name.clone();
        filename.push_str("f.c");
        let path = entry.path().join(filename);

        if path.exists() {
            paths.push((path, name));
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

    let mut exports = Vec::with_capacity(paths.len());

    'skip: for (path, name) in paths {
        if [
            "acosh",    // __builtin_nanf
            "acospi",   // __builtin_nanf
            "asinpi",   // __builtin_nanf
            "cbrt",     // double escale[3] = {...}; uint64_t isc = ((const uint64_t*)escale)[it];
            "compound", // while condition post increment expression, printf
            "cos",      // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "cospi",    // __builtin_nanf
            "exp10",    // f32 table that parses as i32 table
            "expm1",    // double td[] = {...}; const uint64_t *tdl = (uint64_t *)((void*)td);
            "lgamma",   // struct {b32u32_u x; float f, df;} tb[] = {...};
            "log10",    // union{float f; uint32_t u;} st[] = {...};
            "log10p1",  // union{float f; uint32_t u;} st[] = {...};
            "log2p1",   // struct {b32u32_u x; float f, df;} tb[] = {...};
            "pow",      // function declaration before definition
            "rsqrt",    // __builtin_nanf
            // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "sin", // ^^^
            // struct {union{float arg; uint32_t uarg;}; float sh, sl, ch, cl;} st[] = {...};
            "sincos", // ^^^
            // struct {union{float arg; uint32_t uarg;}; float rh, rl;} st[] = {...};
            "sinh",   // ^^^
            "sinpi",  // __builtin_nanf
            "tan",    // __builtin_nanf
            "tanpi",  // __builtin_nanf
            "tgamma", // struct {b32u32_u x; float f, df;} tb[] = {...};
        ]
        .contains(&name.as_str())
        {
            continue 'skip;
        }

        let source = std::fs::read_to_string(&path).unwrap();
        let port = Port::parse(source.as_str());
        let mut ported = String::new();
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
        RustPort::write(&port, "f32", |func| func == cr_func, &mut ported).unwrap();

        writeln!(module, "mod {name};").unwrap();

        fs::write(
            Path::new("ports/core-math-pyo3-numpy-port/src/f32").join(format!("{name}.rs")),
            ported,
        )
        .unwrap();
        exports.push((name, cr_func));
    }

    writeln!(module, "#[pyo3::pymodule]").unwrap();
    writeln!(module, "pub mod f32 {{").unwrap();
    for (r#mod, func) in exports {
        writeln!(module, "#[pymodule_export]").unwrap();
        writeln!(module, "use super::{mod}::{func};").unwrap();
    }
    writeln!(module, "}}").unwrap();

    fs::write(
        Path::new("ports/core-math-pyo3-numpy-port/src/f32/mod.rs"),
        module,
    )
    .unwrap();
}

fn port_f64(commit: &str) {
    let mut paths = Vec::new();
    for entry in std::fs::read_dir("core-math/src/binary64").unwrap() {
        let entry = entry.unwrap();
        let name = entry.file_name().into_string().unwrap();
        let mut filename = name.clone();
        filename.push_str(".c");
        let path = entry.path().join(filename);

        if path.exists() {
            paths.push((path, name));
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

    let mut exports = Vec::with_capacity(paths.len());

    'skip: for (path, name) in paths {
        if [
            "acos",    // function declaration before definition
            "acosh",   // function declaration before definition
            "acospi",  // int8_t type
            "asin",    // function declaration before definition
            "asinh",   // function declaration before definition
            "asinpi",  // uint8_t type
            "atan",    // cold function
            "atan2",   // include of local file
            "atan2pi", // include of local file
            "atanh",   // function declaration before definition
            "atanpi",  // for loop break
            "cbrt",    // uint8_t type
            "cos",     // typedef union {...} dint64_t;
            "cosh",    // function declaration before definition, sizeof
            "cospi",   // function declaration before definition
            "erf",     // scalar constants
            "erfc",    // cold function
            "exp",     // sizeof
            // static const double db[] = {..}; const b64u64_u *idb = (const b64u64_u*)db;
            "exp10",   // ^^^
            "exp10m1", // typedef union { double f; uint64_t u; } f64_u;
            // static const double db[] = {..}; const b64u64_u *idb = (const b64u64_u*)db;
            "exp2",    // ^^^
            "exp2m1",  // typedef union { double f; uint64_t u; } f64_u;
            "expm1",   // sizeof
            "hypot",   // do while loop
            "lgamma",  // char type
            "log",     // include of local file
            "log10",   // include of local file
            "log10p1", // include of local file
            "log1p",   // function declaration before definition
            "log2",    // function declaration before definition
            "log2p1",  // include of local file
            "pow",     // printf parser failure
            "rsqrt",   // uint8_t type
            "sin",     // typedef union {...} dint64_t;
            "sincos",  // typedef union {...} dint64_t;
            "sinh",    // post decrement on float bits
            "sinpi",   // function declaration before definition
            "tan",     // typedef union {...} dint64_t;
            "tanh",    // function declaration before definition
            "tanpi",   // sizeof
            "tgamma",  // function declaration before definition
        ]
        .contains(&name.as_str())
        {
            continue 'skip;
        }

        let source = std::fs::read_to_string(&path).unwrap();
        let port = Port::parse(source.as_str());
        let mut ported = String::new();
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
        RustPort::write(&port, "f64", |func| func == cr_func, &mut ported).unwrap();

        writeln!(module, "mod {name};").unwrap();

        fs::write(
            Path::new("ports/core-math-pyo3-numpy-port/src/f64").join(format!("{name}.rs")),
            ported,
        )
        .unwrap();
        exports.push((name, cr_func));
    }

    writeln!(module, "#[pyo3::pymodule]").unwrap();
    writeln!(module, "pub mod f64 {{").unwrap();
    for (r#mod, func) in exports {
        writeln!(module, "#[pymodule_export]").unwrap();
        writeln!(module, "use super::{mod}::{func};").unwrap();
    }
    writeln!(module, "}}").unwrap();

    fs::write(
        Path::new("ports/core-math-pyo3-numpy-port/src/f64/mod.rs"),
        module,
    )
    .unwrap();
}

struct RustPort;

impl RustPort {
    pub fn write(
        port: &Port,
        module: &str,
        export_function: impl Fn(&str) -> bool,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        // #[pyfunction]
        // pub fn cr_acosf<'py>(
        //     py: Python<'py>,
        //     x: PyReadonlyArrayDyn<'py, f32>,
        // ) -> Bound<'py, PyArrayDyn<f32>> {
        //     let out = PyArrayDyn::zeros(py, x.dims(), false);
        //
        //     out.readwrite()
        //         .as_array_mut()
        //         .zip_mut_with(&x.as_array(), |o, x| {
        //             *o = core_math_rust_port::f32::cr_acosf(*x)
        //         });
        //
        //     out
        // }

        writer.write_str("use numpy::{PyArrayDyn, PyArrayMethods, PyReadonlyArrayDyn};\n")?;
        writer.write_str("use pyo3::prelude::*;\n")?;

        for (name, function) in &port.functions {
            if !export_function(name.as_str()) {
                continue;
            }
            writer.write_str("#[pyfunction]\n")?;
            writer.write_str("pub fn ")?;
            Self::write_identifier(name, writer)?;
            writer.write_str("<'py>(py: Python<'py>")?;

            let mut out_parameters = Vec::with_capacity(1);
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
                | Function::FloatingException { parameters, .. } => {
                    for (name, ty) in parameters {
                        if name == "out" {
                            unimplemented!("out parameter name is reserved");
                        }
                        match ty {
                            ty @ (Type::F16
                            | Type::F32
                            | Type::F64
                            | Type::U16
                            | Type::U32
                            | Type::I32
                            | Type::U64
                            | Type::I64
                            | Type::U128) => {
                                reference_param.get_or_insert(name.as_str());
                                writer.write_str(", ")?;
                                Self::write_identifier(name, writer)?;
                                writer.write_str(": ")?;
                                writer.write_str("PyReadonlyArrayDyn<'py, ")?;
                                Self::write_type(ty, writer)?;
                                writer.write_str(">")?;
                            }
                            Type::ArrayU16 { .. }
                            | Type::ArrayU32 { .. }
                            | Type::ArrayI32 { .. }
                            | Type::ArrayU64 { .. }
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
            writer.write_char(')')?;
            if !out_parameters.is_empty() {
                writer.write_str(" -> ")?;
            }
            if out_parameters.len() > 1 {
                writer.write_char('(')?;
            }
            for (i, (_name, ty)) in out_parameters.iter().enumerate() {
                if i > 0 {
                    writer.write_str(", ")?;
                }
                match *ty {
                    ty @ (Type::F16
                    | Type::F32
                    | Type::F64
                    | Type::U16
                    | Type::U32
                    | Type::I32
                    | Type::U64
                    | Type::I64
                    | Type::U128) => {
                        writer.write_str("Bound<'py, PyArrayDyn<")?;
                        Self::write_type(ty, writer)?;
                        writer.write_str(">>")?;
                    }
                    Type::ArrayU16 { .. }
                    | Type::ArrayU32 { .. }
                    | Type::ArrayI32 { .. }
                    | Type::ArrayU64 { .. }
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
                writer.write_char(')')?;
            }
            writer.write_str(" {\n")?;

            let Some(reference_param) = reference_param else {
                unimplemented!("there must be at least one non-out parameter");
            };

            for (name, ty) in &out_parameters {
                writer.write_str("let ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" = PyArrayDyn::<")?;
                Self::write_type(ty, writer)?;
                writer.write_str(">::zeros(py, ")?;
                Self::write_identifier(reference_param, writer)?;
                writer.write_str(".dims(), false);\n")?;
            }

            writer.write_str("ndarray::Zip::from(")?;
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
                | Function::FloatingException { parameters, .. } => {
                    for (i, (name, ty)) in parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(".and(")?;
                        }
                        match ty {
                            Type::F16
                            | Type::F32
                            | Type::F64
                            | Type::U16
                            | Type::U32
                            | Type::I32
                            | Type::U64
                            | Type::I64
                            | Type::U128 => {
                                Self::write_identifier(name, writer)?;
                                writer.write_str(".as_array()")?;
                            }
                            Type::ArrayU16 { .. }
                            | Type::ArrayU32 { .. }
                            | Type::ArrayI32 { .. }
                            | Type::ArrayU64 { .. }
                            | Type::ArrayF16 { .. }
                            | Type::ArrayF32 { .. }
                            | Type::ArrayF64 { .. }
                            | Type::FloatingException => {
                                unimplemented!("unsupported exported function parameter type")
                            }
                            Type::Out(ty) => match &**ty {
                                Type::F16
                                | Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128 => {
                                    Self::write_identifier(name, writer)?;
                                    writer.write_str(".readwrite().as_array_mut()")?;
                                }
                                Type::ArrayU16 { .. }
                                | Type::ArrayU32 { .. }
                                | Type::ArrayI32 { .. }
                                | Type::ArrayU64 { .. }
                                | Type::ArrayF16 { .. }
                                | Type::ArrayF32 { .. }
                                | Type::ArrayF64 { .. }
                                | Type::FloatingException
                                | Type::Out(_) => {
                                    unimplemented!("unsupported exported function parameter type")
                                }
                            },
                        }
                        writer.write_char(')')?;
                    }
                    if matches!(out_parameters.as_slice(), [(name, _ty), _rest @ ..] if *name == "out")
                    {
                        writer.write_str(".and(out.readwrite().as_array_mut())")?;
                    }
                    writer.write_str(".for_each(|")?;
                    for (i, (name, _ty)) in parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        Self::write_identifier(name, writer)?;
                    }
                    if matches!(out_parameters.as_slice(), [(name, _ty), _rest @ ..] if *name == "out")
                    {
                        writer.write_str(", out")?;
                    }
                    writer.write_str("| {\n")?;

                    for (name, ty) in parameters {
                        if matches!(ty, Type::Out(ty) if matches!(&**ty, Type::F16)) {
                            writer.write_str("let mut \n")?;
                            Self::write_identifier(name, writer)?;
                            writer.write_str("_f16: f16 = f16::from_bits(")?;
                            Self::write_identifier(name, writer)?;
                            writer.write_str(".to_bits());\n")?;
                        }
                    }

                    if matches!(out_parameters.as_slice(), [(name, _ty), _rest @ ..] if *name == "out")
                    {
                        writer.write_str("*out = ")?;
                        if matches!(function, Function::F16 { .. }) {
                            writer.write_str("half::f16::from_bits(")?;
                        }
                    }
                    writer.write_fmt(format_args!("core_math_rust_port::{module}::{name}("))?;
                    for (i, (name, ty)) in parameters.iter().enumerate() {
                        if i > 0 {
                            writer.write_str(", ")?;
                        }
                        match ty {
                            Type::F16 => {
                                writer.write_str("f16::from_bits(")?;
                                Self::write_identifier(name, writer)?;
                                writer.write_str(".to_bits())")?;
                            }
                            Type::F32
                            | Type::F64
                            | Type::U16
                            | Type::U32
                            | Type::I32
                            | Type::U64
                            | Type::I64
                            | Type::U128 => {
                                writer.write_char('*')?;
                                Self::write_identifier(name, writer)?;
                            }
                            Type::ArrayU16 { .. }
                            | Type::ArrayU32 { .. }
                            | Type::ArrayI32 { .. }
                            | Type::ArrayU64 { .. }
                            | Type::ArrayF16 { .. }
                            | Type::ArrayF32 { .. }
                            | Type::ArrayF64 { .. }
                            | Type::FloatingException => {
                                unimplemented!("unsupported exported function parameter type")
                            }
                            Type::Out(ty) => match &**ty {
                                Type::F16 => {
                                    writer.write_str("&mut ")?;
                                    Self::write_identifier(name, writer)?;
                                    writer.write_str("_f16")?;
                                }
                                Type::F32
                                | Type::F64
                                | Type::U16
                                | Type::U32
                                | Type::I32
                                | Type::U64
                                | Type::I64
                                | Type::U128 => Self::write_identifier(name, writer)?,
                                Type::ArrayU16 { .. }
                                | Type::ArrayU32 { .. }
                                | Type::ArrayI32 { .. }
                                | Type::ArrayU64 { .. }
                                | Type::ArrayF16 { .. }
                                | Type::ArrayF32 { .. }
                                | Type::ArrayF64 { .. }
                                | Type::FloatingException
                                | Type::Out(_) => {
                                    unimplemented!("unsupported exported function parameter type")
                                }
                            },
                        }
                    }
                    writer.write_char(')')?;
                    if matches!(out_parameters.as_slice(), [(name, _ty), _rest @ ..] if *name == "out")
                        && matches!(function, Function::F16 { .. })
                    {
                        writer.write_str(".to_bits())")?;
                    }
                    writer.write_str(";\n")?;

                    for (name, ty) in parameters {
                        if matches!(ty, Type::Out(ty) if matches!(&**ty, Type::F16)) {
                            writer.write_char('*')?;
                            Self::write_identifier(name, writer)?;
                            writer.write_str(" = ")?;
                            Self::write_type(&Type::F16, writer)?;
                            writer.write_str("::from_bits(")?;
                            Self::write_identifier(name, writer)?;
                            writer.write_str("_f16.to_bits());\n")?;
                        }
                    }

                    writer.write_str("});\n")?;
                }
            }

            writer.write_str("(")?;
            for (i, (name, _ty)) in out_parameters.iter().enumerate() {
                if i > 0 {
                    writer.write_str(", ")?;
                }
                Self::write_identifier(name, writer)?;
            }
            writer.write_str(")\n")?;

            writer.write_str("}\n")?;
        }

        Ok(())
    }

    fn write_type(ty: &Type, writer: &mut impl fmt::Write) -> fmt::Result {
        match ty {
            Type::F16 => writer.write_str("half::f16"),
            Type::F32 => writer.write_str("f32"),
            Type::F64 => writer.write_str("f64"),
            Type::U16 => writer.write_str("u16"),
            Type::U32 => writer.write_str("u32"),
            Type::I32 => writer.write_str("i32"),
            Type::U64 => writer.write_str("u64"),
            Type::I64 => writer.write_str("i64"),
            Type::U128 => writer.write_str("u128"),
            Type::ArrayU16 { .. }
            | Type::ArrayU32 { .. }
            | Type::ArrayI32 { .. }
            | Type::ArrayU64 { .. }
            | Type::ArrayF16 { .. }
            | Type::ArrayF32 { .. }
            | Type::ArrayF64 { .. }
            | Type::FloatingException
            | Type::Out(_) => {
                unimplemented!("unsupported exported function parameter type")
            }
        }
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
        writer.write_str(name)
    }
}
