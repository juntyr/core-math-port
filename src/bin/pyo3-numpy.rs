#![expect(clippy::unwrap_used)]

use std::{
    fmt::{self, Write},
    fs,
    path::Path,
    process::Command,
};

#[allow(clippy::wildcard_imports)]
use core_math_port::*;

fn main() {
    let root = std::env::current_dir().unwrap();

    let core_math_path = Path::new(env!("CORE_MATH_SRC"));
    let port_path = root.join("ports").join("core-math-pyo3-numpy-port");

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
            cargo.arg("core-math-pyo3-numpy-port");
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
            cargo.arg("core-math-pyo3-numpy-port");
            if let Some(features) = features {
                cargo.arg(features);
            }
            cargo.status().unwrap();
        }
    }

    let mut cargo = Command::new("cargo");
    cargo.arg("fmt");
    cargo.arg("-p");
    cargo.arg("core-math-pyo3-numpy-port");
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

    let mut exports = Vec::with_capacity(paths.len());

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
        PyO3NumPyPort::write(&port, "f16", |func| func == cr_func, comment, &mut ported).unwrap();

        writeln!(module, "mod {name};").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("float16")
                .join(format!("{name}.rs")),
            ported,
        )
        .unwrap();

        exports.push((name, cr_func));
    }

    writeln!(module, "#[numpy::pyo3::pymodule(crate=\"numpy::pyo3\")]").unwrap();
    writeln!(
        module,
        "/// Correctly-rounded functions for binary16 values."
    )
    .unwrap();
    writeln!(module, "pub mod float16 {{").unwrap();
    for (r#mod, func) in exports {
        writeln!(module, "#[pymodule_export]").unwrap();
        writeln!(module, "use super::{mod}::{func};").unwrap();
    }
    writeln!(module, "}}").unwrap();

    fs::write(port_path.join("src").join("float16").join("mod.rs"), module).unwrap();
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

    let mut exports = Vec::with_capacity(paths.len());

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
        PyO3NumPyPort::write(&port, "f32", |func| func == cr_func, comment, &mut ported).unwrap();

        writeln!(module, "mod {name};").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("float32")
                .join(format!("{name}.rs")),
            ported,
        )
        .unwrap();
        exports.push((name, cr_func));
    }

    writeln!(module, "#[numpy::pyo3::pymodule(crate=\"numpy::pyo3\")]").unwrap();
    writeln!(
        module,
        "/// Correctly-rounded functions for binary32 values."
    )
    .unwrap();
    writeln!(module, "pub mod float32 {{").unwrap();
    for (r#mod, func) in exports {
        writeln!(module, "#[pymodule_export]").unwrap();
        writeln!(module, "use super::{mod}::{func};").unwrap();
    }
    writeln!(module, "}}").unwrap();

    fs::write(port_path.join("src").join("float32").join("mod.rs"), module).unwrap();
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

    let mut exports = Vec::with_capacity(paths.len());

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
        PyO3NumPyPort::write(&port, "f64", |func| func == cr_func, comment, &mut ported).unwrap();

        writeln!(module, "mod {name};").unwrap();

        fs::write(
            port_path
                .join("src")
                .join("float64")
                .join(format!("{name}.rs")),
            ported,
        )
        .unwrap();
        exports.push((name, cr_func));
    }

    writeln!(module, "#[numpy::pyo3::pymodule(crate=\"numpy::pyo3\")]").unwrap();
    writeln!(
        module,
        "/// Correctly-rounded functions for binary64 values."
    )
    .unwrap();
    writeln!(module, "pub mod float64 {{").unwrap();
    for (r#mod, func) in exports {
        writeln!(module, "#[pymodule_export]").unwrap();
        writeln!(module, "use super::{mod}::{func};").unwrap();
    }
    writeln!(module, "}}").unwrap();

    fs::write(port_path.join("src").join("float64").join("mod.rs"), module).unwrap();
}

struct PyO3NumPyPort;

impl PyO3NumPyPort {
    #[expect(clippy::too_many_lines)] // FIXME
    pub fn write(
        port: &Port,
        module: &str,
        export_function: impl Fn(&str) -> bool,
        export_comment: Option<&str>,
        writer: &mut impl fmt::Write,
    ) -> fmt::Result {
        for (name, function) in &port.functions {
            if !export_function(name.as_str()) {
                continue;
            }
            writer.write_str("#[numpy::pyo3::pyfunction(crate=\"numpy::pyo3\")]\n")?;
            if let Some(comment) = export_comment {
                writer.write_fmt(format_args!("/// {comment}\n"))?;
            }
            writer.write_str("pub fn ")?;
            Self::write_identifier(name, writer)?;
            writer.write_str("<'py>(py: numpy::pyo3::Python<'py>")?;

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
                    for (name, ty) in parameters {
                        #[expect(clippy::unimplemented)]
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
                                writer.write_str("numpy::PyReadonlyArrayDyn<'py, ")?;
                                Self::write_type(ty, writer)?;
                                writer.write_str(">")?;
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
                        writer.write_str("numpy::pyo3::Bound<'py, numpy::PyArrayDyn<")?;
                        Self::write_type(ty, writer)?;
                        writer.write_str(">>")?;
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
                writer.write_char(')')?;
            }
            writer.write_str(" {\n")?;

            #[expect(clippy::unimplemented)]
            let Some(reference_param) = reference_param else {
                unimplemented!("there must be at least one non-out parameter");
            };

            for (name, ty) in &out_parameters {
                writer.write_str("let ")?;
                Self::write_identifier(name, writer)?;
                writer.write_str(" = numpy::PyArrayDyn::<")?;
                Self::write_type(ty, writer)?;
                writer.write_str(">::zeros(py, numpy::PyArrayMethods::dims(&*")?;
                Self::write_identifier(reference_param, writer)?;
                writer.write_str("), false);\n")?;
            }

            writer.write_str("numpy::ndarray::Zip::from(")?;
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
                                    writer.write_str("numpy::PyArrayMethods::readwrite(&")?;
                                    Self::write_identifier(name, writer)?;
                                    writer.write_str(").as_array_mut()")?;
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
                            },
                        }
                        writer.write_char(')')?;
                    }
                    if matches!(out_parameters.as_slice(), [(name, _ty), _rest @ ..] if *name == "out")
                    {
                        writer.write_str(
                            ".and(numpy::PyArrayMethods::readwrite(&out).as_array_mut())",
                        )?;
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
