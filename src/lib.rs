#![feature(f16)]
#![feature(f32_from_f16)]
#![feature(mut_restriction)]
#![feature(str_lines_remainder)]

use std::path::Path;

use lang_c::{
    ast::{
        ArrayDeclarator, ArraySize, Attribute, BinaryOperator, BinaryOperatorExpression, BlockItem,
        CallExpression, CastExpression, ConditionalExpression, Constant, Declaration,
        DeclarationSpecifier, Declarator, DeclaratorKind, DerivedDeclarator, Designator,
        DoWhileStatement, Ellipsis, Expression, Extension, ExternalDeclaration, Float, FloatBase,
        FloatFormat, FloatSuffix, ForInitializer, ForStatement, FunctionDeclarator,
        FunctionDefinition, FunctionSpecifier, Identifier, IfStatement, InitDeclarator,
        Initializer, InitializerListItem, Integer, IntegerBase, IntegerSize, IntegerSuffix, Label,
        LabeledStatement, MemberExpression, MemberOperator, ParameterDeclaration, SizeOfVal,
        SpecifierQualifier, Statement, StorageClassSpecifier, StructDeclaration, StructDeclarator,
        StructField, StructKind, StructType, SwitchStatement, TS18661FloatFormat, TS18661FloatType,
        TypeName, TypeQualifier, TypeSpecifier, UnaryOperator, UnaryOperatorExpression,
        WhileStatement,
    },
    driver::{Config, SyntaxError, parse_preprocessed},
    span::Node,
    visit::Visit,
};
use ndarray::{ArrayViewMut, Axis, IxDyn};
use vecmap::{VecMap, VecSet, map::Entry::Occupied};

// see https://alexanderobregon.substack.com/p/integer-types-and-overflow-rules

pub struct Port {
    pub mut(crate) constants: VecMap<String, ConstantExpression>,
    pub mut(crate) functions: VecMap<String, Function>,
}

pub enum Function {
    Unit {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionUnit>>,
    },
    F16 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionF16>>,
    },
    F32 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionF32>>,
    },
    F64 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionF64>>,
    },
    U16 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU16>>,
    },
    U32 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU32>>,
    },
    I32 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionI32>>,
    },
    U64 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU64>>,
    },
    I64 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionI64>>,
    },
    U128 {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU128>>,
    },
    FloatingException {
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionFloatingException>>,
    },
}

#[derive(Clone)]
pub enum ConstantExpression {
    F16(f16),
    F32(f32),
    F64(f64),
    U16(u16),
    U32(u32),
    I32(i32),
    U64(u64),
    I64(i64),
    U128(u128),
    TableU16(ndarray::Array<u16, IxDyn>),
    TableU32(ndarray::Array<u32, IxDyn>),
    TableI32(ndarray::Array<i32, IxDyn>),
    TableU64(ndarray::Array<u64, IxDyn>),
    TableU128(ndarray::Array<u128, IxDyn>),
    TableF16(ndarray::Array<f16, IxDyn>),
    TableF32(ndarray::Array<f32, IxDyn>),
    TableF64(ndarray::Array<f64, IxDyn>),
}

impl PartialEq for ConstantExpression {
    fn eq(&self, other: &Self) -> bool {
        match (self, other) {
            (Self::F16(a), Self::F16(b)) => a.to_bits() == b.to_bits(),
            (Self::F32(a), Self::F32(b)) => a.to_bits() == b.to_bits(),
            (Self::F64(a), Self::F64(b)) => a.to_bits() == b.to_bits(),
            (Self::U16(a), Self::U16(b)) => a == b,
            (Self::U32(a), Self::U32(b)) => a == b,
            (Self::I32(a), Self::I32(b)) => a == b,
            (Self::U64(a), Self::U64(b)) => a == b,
            (Self::I64(a), Self::I64(b)) => a == b,
            (Self::U128(a), Self::U128(b)) => a == b,
            (Self::TableF16(a), Self::TableF16(b)) => a.mapv(f16::to_bits) == b.mapv(f16::to_bits),
            (Self::TableF32(a), Self::TableF32(b)) => a.mapv(f32::to_bits) == b.mapv(f32::to_bits),
            (Self::TableF64(a), Self::TableF64(b)) => a.mapv(f64::to_bits) == b.mapv(f64::to_bits),
            (Self::TableU16(a), Self::TableU16(b)) => a == b,
            (Self::TableU32(a), Self::TableU32(b)) => a == b,
            (Self::TableI32(a), Self::TableI32(b)) => a == b,
            (Self::TableU64(a), Self::TableU64(b)) => a == b,
            (Self::TableU128(a), Self::TableU128(b)) => a == b,
            _ => false,
        }
    }
}

impl Port {
    #[expect(
        clippy::unwrap_used,
        clippy::missing_panics_doc,
        clippy::too_many_lines,
        clippy::panic,
        clippy::unimplemented
    )] // FIXME
    pub fn parse(source: &str, mut parse_include: impl FnMut(&Path) -> String) -> Self {
        let mut preprocessed = String::with_capacity(source.len());
        preprocessed.push_str("#define _BitInt(x) __int##x\n");
        preprocessed.push_str("#define __int8 char\n");
        preprocessed.push_str("#define __int16 short\n");
        preprocessed.push_str("#define __int32 int\n");
        preprocessed.push_str("#define __int64 long long\n");
        preprocessed.push_str("#define __int128 long long long\n");
        preprocessed.push_str("#define PRIx64 \"llx\"\n");
        preprocessed.push_str("#define PRId64 \"lld\"\n");
        let mut stack = vec![String::from(source)];
        'outer: while let Some(source) = stack.pop() {
            let mut lines = source.lines();
            'inner: while let Some(line) = lines.next() {
                if let Some(include) = line.strip_prefix("#include") {
                    if let Some(include) = include.trim().strip_prefix('"')
                        && let Some((include, _)) = include.split_once('"')
                    {
                        if let Some(rem) = lines.remainder() {
                            stack.push(String::from(rem));
                        }
                        stack.push(parse_include(Path::new(include)));
                        continue 'outer;
                    }
                    continue 'inner;
                }
                preprocessed.push_str(line);
                preprocessed.push('\n');
            }
        }

        let config = Config {
            flavor: lang_c::driver::Flavor::GnuC11,
            ..Default::default()
        };

        let mut cmd = std::process::Command::new(&config.cpp_command);
        cmd.args(&config.cpp_options);
        cmd.arg("-");
        cmd.stdin(std::process::Stdio::piped());
        cmd.stdout(std::process::Stdio::piped());
        cmd.stderr(std::process::Stdio::piped());
        let mut child = cmd.spawn().unwrap();
        let mut stdin = child.stdin.take().unwrap();
        std::io::Write::write_all(&mut stdin, preprocessed.as_bytes()).unwrap();
        std::mem::drop(stdin);
        let output = child.wait_with_output().unwrap();
        let source = String::from_utf8(output.stdout).unwrap();

        let mut preprocessed = String::with_capacity(source.len());
        preprocessed.push_str("typedef unsigned char uint8_t;\n");
        preprocessed.push_str("typedef unsigned short uint16_t;\n");
        preprocessed.push_str("typedef unsigned int uint32_t;\n");
        preprocessed.push_str("typedef unsigned long long uint64_t;\n");
        preprocessed.push_str("typedef char int8_t;\n");
        preprocessed.push_str("typedef int int32_t;\n");
        preprocessed.push_str("typedef long long int64_t;\n");
        preprocessed.push_str("typedef int fexcept_t;\n");
        preprocessed.push_str("typedef int fenv_t;\n");
        for line in source.lines() {
            if line.starts_with('#') {
                continue;
            }
            preprocessed.push_str(line);
            preprocessed.push('\n');
        }

        let parsed = match parse_preprocessed(&config, preprocessed.clone()) {
            Ok(parsed) => parsed,
            Err(SyntaxError {
                line,
                column,
                expected,
                ..
            }) => {
                eprintln!("===");
                for (i, linestr) in preprocessed.lines().enumerate() {
                    eprintln!("{i:03} | {linestr}", i = i + 1);
                    if (i + 1) == line {
                        eprintln!(
                            "      {empty:column$}^: expected {expected:?}",
                            empty = "",
                            column = column - 1
                        );
                    }
                }
                eprintln!("===");
                panic!("failed to parse");
            }
        };

        let mut constants = VecMap::new();
        let mut functions = VecMap::new();

        for node in &parsed.unit.0 {
            match &node.node {
                ExternalDeclaration::Declaration(x) if UInt8_16_32_64_128::parse(x).is_some() => {
                    // typedef unsigned short uint16_t;
                    // typedef unsigned int uint32_t;
                    // typedef unsigned long long uint64_t;
                    // typedef int int32_t;
                    // typedef long long int64_t;
                }
                ExternalDeclaration::Declaration(x) if Binary16_32_64::parse(x).is_some() => {
                    // typedef union {_Float16 f; uint16_t u;} b16u16_u;
                    // typedef union {float f; uint32_t u;} b32u32_u;
                    // typedef union {double f; uint64_t u;} b64u64_u;
                }
                ExternalDeclaration::Declaration(x)
                    if ConstantExpression::parse(x, &mut constants).is_some() =>
                {
                    // static const uint16_t NAME[] = { .. };
                    // static const int NAME[] = { .. };
                    // static const _Float16 NAME[] = { .. };
                    // static const float NAME[] = { .. };
                    // static const double NAME[] = { .. };
                }
                ExternalDeclaration::Declaration(x)
                    if Function::parse_declaration(x, &mut functions).is_some() =>
                {
                    // _Float16 NAME (_Float16 X, _Float16 Y);
                }
                ExternalDeclaration::FunctionDefinition(x)
                    if Function::parse(x, &mut functions, &constants).is_some() =>
                {
                    // _Float16 NAME (_Float16 X, _Float16 Y) { .. }
                }
                _ => {
                    let mut printed = String::new();
                    lang_c::print::Printer::new(&mut printed)
                        .visit_external_declaration(&node.node, &node.span);
                    unimplemented!("{printed}");
                }
            }
        }

        Self {
            constants,
            functions,
        }
    }
}

struct UInt8_16_32_64_128;

impl UInt8_16_32_64_128 {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(node: &Node<Declaration>) -> Option<Self> {
        let (ity, signed, rest) = match node.node.specifiers.as_slice() {
            [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Typedef,
                            ..
                        }),
                    ..
                },
                Node {
                    node:
                        DeclarationSpecifier::TypeSpecifier(Node {
                            node: TypeSpecifier::Unsigned,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(Node { node: ity, .. }),
                    ..
                },
                rest @ ..,
            ] => (ity, false, rest),
            [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Typedef,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(Node { node: ity, .. }),
                    ..
                },
                rest @ ..,
            ] => (ity, true, rest),
            _ => return None,
        };

        let [
            Node {
                node:
                    InitDeclarator {
                        declarator:
                            Node {
                                node:
                                    Declarator {
                                        kind:
                                            Node {
                                                node:
                                                    DeclaratorKind::Identifier(Node {
                                                        node: Identifier { name },
                                                        ..
                                                    }),
                                                ..
                                            },
                                        derived,
                                        extensions,
                                    },
                                ..
                            },
                        initializer: None,
                    },
                ..
            },
        ] = node.node.declarators.as_slice()
        else {
            return None;
        };

        if !derived.is_empty() {
            return None;
        }

        if !extensions.is_empty() {
            return None;
        }

        match (ity, signed, rest, name.as_str()) {
            (TypeSpecifier::Char, false, [], "uint8_t")
            | (TypeSpecifier::Char, true, [], "int8_t")
            | (TypeSpecifier::Short, false, [], "uint16_t" | "ushort")
            | (TypeSpecifier::Int, false, [], "uint32_t")
            | (TypeSpecifier::Int, true, [], "int32_t" | "fexcept_t" | "fenv_t")
            | (
                TypeSpecifier::Long,
                false,
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Long,
                                ..
                            }),
                        ..
                    },
                ],
                "uint64_t",
            )
            | (
                TypeSpecifier::Long,
                true,
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Long,
                                ..
                            }),
                        ..
                    },
                ],
                "int64_t",
            )
            | (
                TypeSpecifier::Long,
                false,
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Long,
                                ..
                            }),
                        ..
                    },
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Long,
                                ..
                            }),
                        ..
                    },
                ],
                "u128",
            )
            | (
                TypeSpecifier::Long,
                true,
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Long,
                                ..
                            }),
                        ..
                    },
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Long,
                                ..
                            }),
                        ..
                    },
                ],
                "i128",
            ) => (),
            (
                TypeSpecifier::TypedefName(Node {
                    node: Identifier { name },
                    ..
                }),
                true,
                [],
                "ushort",
            ) if name == "uint16_t" => (),
            (
                TypeSpecifier::TypedefName(Node {
                    node: Identifier { name },
                    ..
                }),
                true,
                [],
                "u64",
            ) if name == "uint64_t" => (),
            (
                TypeSpecifier::TypedefName(Node {
                    node: Identifier { name },
                    ..
                }),
                true,
                [],
                "i64",
            ) if name == "int64_t" => (),
            _ => return None,
        }

        Some(Self)
    }
}

struct Binary16_32_64;

impl Binary16_32_64 {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(node: &Node<Declaration>) -> Option<Self> {
        let [
            Node {
                node:
                    DeclarationSpecifier::StorageClass(Node {
                        node: StorageClassSpecifier::Typedef,
                        ..
                    }),
                ..
            },
            Node {
                node:
                    DeclarationSpecifier::TypeSpecifier(Node {
                        node:
                            TypeSpecifier::Struct(Node {
                                node:
                                    StructType {
                                        kind:
                                            Node {
                                                node: StructKind::Union,
                                                ..
                                            },
                                        identifier: None,
                                        declarations: Some(declarations),
                                    },
                                ..
                            }),
                        ..
                    }),
                ..
            },
        ] = node.node.specifiers.as_slice()
        else {
            return None;
        };

        let [
            Node {
                node:
                    StructDeclaration::Field(Node {
                        node:
                            StructField {
                                specifiers: f1s,
                                declarators: f1d,
                            },
                        ..
                    }),
                ..
            },
            Node {
                node:
                    StructDeclaration::Field(Node {
                        node:
                            StructField {
                                specifiers: f2s,
                                declarators: f2d,
                            },
                        ..
                    }),
                ..
            },
        ] = declarations.as_slice()
        else {
            return None;
        };

        let [
            Node {
                node: SpecifierQualifier::TypeSpecifier(Node { node: fty, .. }),
                ..
            },
        ] = f1s.as_slice()
        else {
            return None;
        };

        let [
            Node {
                node:
                    StructDeclarator {
                        declarator:
                            Some(Node {
                                node:
                                    Declarator {
                                        kind:
                                            Node {
                                                node:
                                                    DeclaratorKind::Identifier(Node {
                                                        node: Identifier { name },
                                                        ..
                                                    }),
                                                ..
                                            },
                                        derived,
                                        extensions,
                                    },
                                ..
                            }),
                        bit_width: None,
                    },
                ..
            },
        ] = f1d.as_slice()
        else {
            return None;
        };

        if !derived.is_empty() {
            return None;
        }

        if !extensions.is_empty() {
            return None;
        }

        if name != "f" {
            return None;
        }

        let [
            Node {
                node:
                    SpecifierQualifier::TypeSpecifier(Node {
                        node:
                            TypeSpecifier::TypedefName(Node {
                                node: Identifier { name: iname },
                                ..
                            }),
                        ..
                    }),
                ..
            },
        ] = f2s.as_slice()
        else {
            return None;
        };

        let [
            Node {
                node:
                    StructDeclarator {
                        declarator:
                            Some(Node {
                                node:
                                    Declarator {
                                        kind:
                                            Node {
                                                node:
                                                    DeclaratorKind::Identifier(Node {
                                                        node: Identifier { name },
                                                        ..
                                                    }),
                                                ..
                                            },
                                        derived,
                                        extensions,
                                    },
                                ..
                            }),
                        bit_width: None,
                    },
                ..
            },
        ] = f2d.as_slice()
        else {
            return None;
        };

        if !derived.is_empty() {
            return None;
        }

        if !extensions.is_empty() {
            return None;
        }

        if name != "u" {
            return None;
        }

        let [
            Node {
                node:
                    InitDeclarator {
                        declarator:
                            Node {
                                node:
                                    Declarator {
                                        kind:
                                            Node {
                                                node:
                                                    DeclaratorKind::Identifier(Node {
                                                        node: Identifier { name },
                                                        ..
                                                    }),
                                                ..
                                            },
                                        derived,
                                        extensions,
                                    },
                                ..
                            },
                        initializer: None,
                    },
                ..
            },
        ] = node.node.declarators.as_slice()
        else {
            return None;
        };

        if !derived.is_empty() {
            return None;
        }

        if !extensions.is_empty() {
            return None;
        }

        let ((
            TypeSpecifier::TS18661Float(TS18661FloatType {
                format: TS18661FloatFormat::BinaryInterchange,
                width: 16,
            }),
            "uint16_t",
            "b16u16_u",
        )
        | (TypeSpecifier::Float, "uint32_t", "b32u32_u")
        | (TypeSpecifier::Double, "uint64_t" | "u64", "b64u64_u" | "f64_u" | "d64u64")) =
            (fty, iname.as_str(), name.as_str())
        else {
            return None;
        };

        Some(Self)
    }
}

impl ConstantExpression {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(node: &Node<Declaration>, constants: &mut VecMap<String, Self>) -> Option<()> {
        let [
            Node {
                node:
                    DeclarationSpecifier::StorageClass(Node {
                        node: StorageClassSpecifier::Static,
                        ..
                    }),
                ..
            },
            Node {
                node:
                    DeclarationSpecifier::TypeQualifier(Node {
                        node: TypeQualifier::Const,
                        ..
                    }),
                ..
            },
            Node {
                node: DeclarationSpecifier::TypeSpecifier(Node { node: ty, .. }),
                ..
            },
        ] = node.node.specifiers.as_slice()
        else {
            return None;
        };

        let [
            Node {
                node:
                    InitDeclarator {
                        declarator:
                            Node {
                                node:
                                    Declarator {
                                        kind:
                                            Node {
                                                node:
                                                    DeclaratorKind::Identifier(Node {
                                                        node: Identifier { name: varname },
                                                        ..
                                                    }),
                                                ..
                                            },
                                        derived,
                                        extensions,
                                    },
                                ..
                            },
                        initializer: Some(initializer),
                    },
                ..
            },
        ] = node.node.declarators.as_slice()
        else {
            return None;
        };

        if !extensions.is_empty() {
            return None;
        }

        if derived.is_empty() {
            return match ty {
                TypeSpecifier::TS18661Float(TS18661FloatType {
                    format: TS18661FloatFormat::BinaryInterchange,
                    width: 16,
                }) => {
                    let initializer = match initializer {
                        Node {
                            node: Initializer::List(initializers),
                            ..
                        } => match initializers.as_slice() {
                            [
                                Node {
                                    node:
                                        InitializerListItem {
                                            designation,
                                            initializer,
                                        },
                                    ..
                                },
                            ] if designation.is_empty() => &**initializer,
                            _ => return None,
                        },
                        initializer @ Node {
                            node: Initializer::Expression(_),
                            ..
                        } => initializer,
                    };
                    let value = Self::parse_scalar_f16_initializer(initializer)?;
                    constants.insert(String::from(varname), Self::F16(value));
                    Some(())
                }
                TypeSpecifier::TypedefName(Node {
                    node: Identifier { name },
                    ..
                }) if name == "b16u16_u" => {
                    let Node {
                        node: Initializer::List(initializers),
                        ..
                    } = initializer
                    else {
                        return None;
                    };
                    let value = Self::parse_scalar_binary16_initializer(initializers)?;
                    constants.insert(String::from(varname), Self::F16(value));
                    Some(())
                }
                TypeSpecifier::Float => {
                    let initializer = match initializer {
                        Node {
                            node: Initializer::List(initializers),
                            ..
                        } => match initializers.as_slice() {
                            [
                                Node {
                                    node:
                                        InitializerListItem {
                                            designation,
                                            initializer,
                                        },
                                    ..
                                },
                            ] if designation.is_empty() => &**initializer,
                            _ => return None,
                        },
                        initializer @ Node {
                            node: Initializer::Expression(_),
                            ..
                        } => initializer,
                    };
                    let value = Self::parse_scalar_f32_initializer(initializer)?;
                    constants.insert(String::from(varname), Self::F32(value));
                    Some(())
                }
                TypeSpecifier::TypedefName(Node {
                    node: Identifier { name },
                    ..
                }) if name == "b32u32_u" => {
                    let Node {
                        node: Initializer::List(initializers),
                        ..
                    } = initializer
                    else {
                        return None;
                    };
                    let value = Self::parse_scalar_binary32_initializer(initializers)?;
                    constants.insert(String::from(varname), Self::F32(value));
                    Some(())
                }
                TypeSpecifier::Double => {
                    let initializer = match initializer {
                        Node {
                            node: Initializer::List(initializers),
                            ..
                        } => match initializers.as_slice() {
                            [
                                Node {
                                    node:
                                        InitializerListItem {
                                            designation,
                                            initializer,
                                        },
                                    ..
                                },
                            ] if designation.is_empty() => &**initializer,
                            _ => return None,
                        },
                        initializer @ Node {
                            node: Initializer::Expression(_),
                            ..
                        } => initializer,
                    };
                    let value = Self::parse_scalar_f64_initializer(initializer)?;
                    constants.insert(String::from(varname), Self::F64(value));
                    Some(())
                }
                TypeSpecifier::TypedefName(Node {
                    node: Identifier { name },
                    ..
                }) if ["b64u64_u", "f64_u", "d64u64"].contains(&name.as_str()) => {
                    let Node {
                        node: Initializer::List(initializers),
                        ..
                    } = initializer
                    else {
                        return None;
                    };
                    let value = Self::parse_scalar_binary64_initializer(initializers)?;
                    constants.insert(String::from(varname), Self::F64(value));
                    Some(())
                }
                _ => None,
            };
        }

        let Node {
            node: Initializer::List(initializers),
            ..
        } = initializer
        else {
            return None;
        };

        let shape = match Self::parse_table_shape(derived.as_slice())? {
            TableShapeVec::Slice(mut shape) => {
                shape.insert(0, initializers.len());
                shape
            }
            TableShapeVec::Array(shape) => shape,
        };

        match ty {
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if name == "uint16_t" => {
                let mut array = ndarray::Array::from_elem(shape, 0);
                Self::parse_table_u16_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableU16(array));
                Some(())
            }
            TypeSpecifier::Unsigned => {
                let mut array = ndarray::Array::from_elem(shape, 0);
                Self::parse_table_u32_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableU32(array));
                Some(())
            }
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if name == "uint32_t" => {
                let mut array = ndarray::Array::from_elem(shape, 0);
                Self::parse_table_u32_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableU32(array));
                Some(())
            }
            TypeSpecifier::Int => {
                let mut array = ndarray::Array::from_elem(shape, 0);
                Self::parse_table_i32_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableI32(array));
                Some(())
            }
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if ["uint64_t", "u64"].contains(&name.as_str()) => {
                let mut array = ndarray::Array::from_elem(shape, 0);
                Self::parse_table_u64_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableU64(array));
                Some(())
            }
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if name == "u128" => {
                let mut array = ndarray::Array::from_elem(shape, 0);
                Self::parse_table_u128_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableU128(array));
                Some(())
            }
            TypeSpecifier::TS18661Float(TS18661FloatType {
                format: TS18661FloatFormat::BinaryInterchange,
                width: 16,
            }) => {
                let mut array = ndarray::Array::from_elem(shape, 0.0);
                Self::parse_table_f16_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableF16(array));
                Some(())
            }
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if name == "b16u16_u" => {
                let mut array = ndarray::Array::from_elem(shape, 0.0);
                Self::parse_table_binary16_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableF16(array));
                Some(())
            }
            TypeSpecifier::Float => {
                let mut array = ndarray::Array::from_elem(shape, 0.0);
                Self::parse_table_f32_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableF32(array));
                Some(())
            }
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if name == "b32u32_u" => {
                let mut array = ndarray::Array::from_elem(shape, 0.0);
                Self::parse_table_binary32_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableF32(array));
                Some(())
            }
            TypeSpecifier::Double => {
                let mut array = ndarray::Array::from_elem(shape, 0.0);
                Self::parse_table_f64_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableF64(array));
                Some(())
            }
            TypeSpecifier::TypedefName(Node {
                node: Identifier { name },
                ..
            }) if ["b64u64_u", "f64_u", "d64u64"].contains(&name.as_str()) => {
                let mut array = ndarray::Array::from_elem(shape, 0.0);
                Self::parse_table_binary64_initializer(array.view_mut(), initializers.as_slice())?;
                constants.insert(String::from(varname), Self::TableF64(array));
                Some(())
            }
            TypeSpecifier::Struct(Node {
                node:
                    StructType {
                        kind:
                            Node {
                                node: StructKind::Union,
                                ..
                            },
                        identifier: None,
                        declarations: Some(declarations),
                    },
                ..
            }) => {
                let [
                    Node {
                        node:
                            StructDeclaration::Field(Node {
                                node:
                                    StructField {
                                        specifiers: f1s,
                                        declarators: f1d,
                                    },
                                ..
                            }),
                        ..
                    },
                    Node {
                        node:
                            StructDeclaration::Field(Node {
                                node:
                                    StructField {
                                        specifiers: f2s,
                                        declarators: f2d,
                                    },
                                ..
                            }),
                        ..
                    },
                ] = declarations.as_slice()
                else {
                    return None;
                };

                let [
                    Node {
                        node: SpecifierQualifier::TypeSpecifier(Node { node: fty, .. }),
                        ..
                    },
                ] = f1s.as_slice()
                else {
                    return None;
                };

                let [
                    Node {
                        node:
                            StructDeclarator {
                                declarator:
                                    Some(Node {
                                        node:
                                            Declarator {
                                                kind:
                                                    Node {
                                                        node:
                                                            DeclaratorKind::Identifier(Node {
                                                                node: Identifier { name },
                                                                ..
                                                            }),
                                                        ..
                                                    },
                                                derived,
                                                extensions,
                                            },
                                        ..
                                    }),
                                bit_width: None,
                            },
                        ..
                    },
                ] = f1d.as_slice()
                else {
                    return None;
                };

                if !derived.is_empty() {
                    return None;
                }

                if !extensions.is_empty() {
                    return None;
                }

                if name != "f" {
                    return None;
                }

                let [
                    Node {
                        node:
                            SpecifierQualifier::TypeSpecifier(Node {
                                node:
                                    TypeSpecifier::TypedefName(Node {
                                        node: Identifier { name: iname },
                                        ..
                                    }),
                                ..
                            }),
                        ..
                    },
                ] = f2s.as_slice()
                else {
                    return None;
                };

                let [
                    Node {
                        node:
                            StructDeclarator {
                                declarator:
                                    Some(Node {
                                        node:
                                            Declarator {
                                                kind:
                                                    Node {
                                                        node:
                                                            DeclaratorKind::Identifier(Node {
                                                                node: Identifier { name },
                                                                ..
                                                            }),
                                                        ..
                                                    },
                                                derived,
                                                extensions,
                                            },
                                        ..
                                    }),
                                bit_width: None,
                            },
                        ..
                    },
                ] = f2d.as_slice()
                else {
                    return None;
                };

                if !derived.is_empty() {
                    return None;
                }

                if !extensions.is_empty() {
                    return None;
                }

                if name != "u" {
                    return None;
                }

                if !derived.is_empty() {
                    return None;
                }

                if !extensions.is_empty() {
                    return None;
                }

                match (fty, iname.as_str()) {
                    (TypeSpecifier::Float, "uint32_t") => {
                        let mut array = ndarray::Array::from_elem(shape, 0.0);
                        Self::parse_table_binary32_initializer(
                            array.view_mut(),
                            initializers.as_slice(),
                        )?;
                        constants.insert(String::from(varname), Self::TableF32(array));
                        Some(())
                    }
                    _ => None,
                }
            }
            _ => None,
        }
    }

    fn parse_table_shape(derived: &[Node<DerivedDeclarator>]) -> Option<TableShapeVec> {
        let mut shape = Vec::new();

        for derived in derived {
            let Node {
                node:
                    DerivedDeclarator::Array(Node {
                        node: ArrayDeclarator { qualifiers, size },
                        ..
                    }),
                ..
            } = derived
            else {
                return None;
            };

            if !qualifiers.is_empty() {
                return None;
            }

            let size = match size {
                ArraySize::Unknown => None,
                ArraySize::VariableExpression(expr) => {
                    match AnyExpression::parse(expr, &VecMap::new(), &VecMap::new())?
                        .constant_fold()
                    {
                        AnyExpression::U32(ExpressionU32::Constant(value)) => value.try_into().ok(),
                        AnyExpression::I32(ExpressionI32::Constant(value)) => value.try_into().ok(),
                        _ => return None,
                    }
                }
                ArraySize::StaticExpression(_) | ArraySize::VariableUnknown => return None,
            };

            shape.push(size);
        }

        if shape.first() == Some(&None) {
            let shape = shape.into_iter().skip(1).collect::<Option<Vec<usize>>>()?;
            Some(TableShapeVec::Slice(shape))
        } else {
            let shape = shape.into_iter().collect::<Option<Vec<usize>>>()?;
            Some(TableShapeVec::Array(shape))
        }
    }

    fn parse_scalar_u16_initializer(initializer: &Node<Initializer>) -> Option<u16> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionU16::parse(expr, &variables, &functions)?;

        let ExpressionU16::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_u16_initializer(
        mut array: ArrayViewMut<u16, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_u16_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_u16_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_u32_initializer(initializer: &Node<Initializer>) -> Option<u32> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionU32::parse(expr, &variables, &functions)?;

        let ExpressionU32::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_u32_initializer(
        mut array: ArrayViewMut<u32, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_u32_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_u32_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_i32_initializer(initializer: &Node<Initializer>) -> Option<i32> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionI32::parse(expr, &variables, &functions)?;

        let ExpressionI32::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_i32_initializer(
        mut array: ArrayViewMut<i32, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_i32_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_i32_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_u64_initializer(initializer: &Node<Initializer>) -> Option<u64> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionU64::parse(expr, &variables, &functions)?;

        let ExpressionU64::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_u64_initializer(
        mut array: ArrayViewMut<u64, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_u64_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_u64_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_u128_initializer(initializer: &Node<Initializer>) -> Option<u128> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionU128::parse(expr, &variables, &functions)?;

        let ExpressionU128::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_u128_initializer(
        mut array: ArrayViewMut<u128, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_u128_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_u128_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_f16_initializer(initializer: &Node<Initializer>) -> Option<f16> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionF16::parse(expr, &variables, &functions)?;

        let ExpressionF16::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_f16_initializer(
        mut array: ArrayViewMut<f16, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_f16_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_f16_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_binary16_initializer(
        initializers: &[Node<InitializerListItem>],
    ) -> Option<f16> {
        let [
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ] = initializers
        else {
            return None;
        };

        let Node {
            node: Initializer::Expression(expr),
            ..
        } = &**initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = match designation.as_slice() {
            [] => ExpressionF16::parse(expr, &variables, &functions)?,
            [
                Node {
                    node:
                        Designator::Member(Node {
                            node: Identifier { name },
                            ..
                        }),
                    ..
                },
            ] if name == "u" => ExpressionF16::F16FromBits(Box::new(ExpressionU16::parse(
                expr, &variables, &functions,
            )?)),
            _ => return None,
        };

        let ExpressionF16::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_binary16_initializer(
        mut array: ArrayViewMut<f16, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let Some(len) = array.shape().first().copied() else {
            let Ok(scalar) = array.into_shape_with_order(()) else {
                return None;
            };

            *scalar.into_scalar() = Self::parse_scalar_binary16_initializer(initializers)?;

            return Some(());
        };

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            let Node {
                node: Initializer::List(initializers),
                ..
            } = &**initializer
            else {
                return None;
            };

            Self::parse_table_binary16_initializer(array, initializers)?;
        }

        Some(())
    }

    fn parse_scalar_f32_initializer(initializer: &Node<Initializer>) -> Option<f32> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionF32::parse(expr, &variables, &functions)?;

        let ExpressionF32::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_f32_initializer(
        mut array: ArrayViewMut<f32, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_f32_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_f32_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_binary32_initializer(
        initializers: &[Node<InitializerListItem>],
    ) -> Option<f32> {
        let [
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ] = initializers
        else {
            return None;
        };

        let Node {
            node: Initializer::Expression(expr),
            ..
        } = &**initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = match designation.as_slice() {
            [] => ExpressionF32::parse(expr, &variables, &functions)?,
            [
                Node {
                    node:
                        Designator::Member(Node {
                            node: Identifier { name },
                            ..
                        }),
                    ..
                },
            ] if name == "u" => ExpressionF32::F32FromBits(Box::new(ExpressionU32::parse(
                expr, &variables, &functions,
            )?)),
            _ => return None,
        };

        let ExpressionF32::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_binary32_initializer(
        mut array: ArrayViewMut<f32, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let Some(len) = array.shape().first().copied() else {
            let Ok(scalar) = array.into_shape_with_order(()) else {
                return None;
            };

            *scalar.into_scalar() = Self::parse_scalar_binary32_initializer(initializers)?;

            return Some(());
        };

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            let Node {
                node: Initializer::List(initializers),
                ..
            } = &**initializer
            else {
                return None;
            };

            Self::parse_table_binary32_initializer(array, initializers)?;
        }

        Some(())
    }

    fn parse_scalar_f64_initializer(initializer: &Node<Initializer>) -> Option<f64> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = ExpressionF64::parse(expr, &variables, &functions)?;

        let ExpressionF64::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_f64_initializer(
        mut array: ArrayViewMut<f64, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_scalar_f64_initializer(initializer)?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_table_f64_initializer(array, initializers)?;
                }
            }
        }

        Some(())
    }

    fn parse_dynamic_scalar_f64_initializer(
        initializer: &Node<Initializer>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<ExpressionF64> {
        let Node {
            node: Initializer::Expression(expr),
            ..
        } = initializer
        else {
            return None;
        };

        ExpressionF64::parse(expr, variables, functions)
    }

    fn parse_dynamic_table_f64_initializer(
        mut array: ArrayViewMut<ExpressionF64, IxDyn>,
        initializers: &[Node<InitializerListItem>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let len = array.shape().first().copied()?;

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            match &**initializer {
                Node {
                    node: Initializer::Expression(_),
                    ..
                } => {
                    let Ok(scalar) = array.into_shape_with_order(()) else {
                        return None;
                    };

                    *scalar.into_scalar() = Self::parse_dynamic_scalar_f64_initializer(
                        initializer,
                        variables,
                        functions,
                    )?;
                }
                Node {
                    node: Initializer::List(initializers),
                    ..
                } => {
                    Self::parse_dynamic_table_f64_initializer(
                        array,
                        initializers,
                        variables,
                        functions,
                    )?;
                }
            }
        }

        Some(())
    }

    fn parse_scalar_binary64_initializer(
        initializers: &[Node<InitializerListItem>],
    ) -> Option<f64> {
        let [
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ] = initializers
        else {
            return None;
        };

        let Node {
            node: Initializer::Expression(expr),
            ..
        } = &**initializer
        else {
            return None;
        };

        let variables = VecMap::new();
        let functions = VecMap::new();

        let expr = match designation.as_slice() {
            [] => ExpressionF64::parse(expr, &variables, &functions)?,
            [
                Node {
                    node:
                        Designator::Member(Node {
                            node: Identifier { name },
                            ..
                        }),
                    ..
                },
            ] if name == "u" => ExpressionF64::F64FromBits(Box::new(ExpressionU64::parse(
                expr, &variables, &functions,
            )?)),
            _ => return None,
        };

        let ExpressionF64::Constant(value) = expr.constant_fold() else {
            return None;
        };

        Some(value)
    }

    fn parse_table_binary64_initializer(
        mut array: ArrayViewMut<f64, IxDyn>,
        initializers: &[Node<InitializerListItem>],
    ) -> Option<()> {
        let Some(len) = array.shape().first().copied() else {
            let Ok(scalar) = array.into_shape_with_order(()) else {
                return None;
            };

            *scalar.into_scalar() = Self::parse_scalar_binary64_initializer(initializers)?;

            return Some(());
        };

        if initializers.len() > len {
            return None;
        }

        for (
            array,
            Node {
                node:
                    InitializerListItem {
                        designation,
                        initializer,
                    },
                ..
            },
        ) in array.axis_iter_mut(Axis(0)).zip(initializers)
        {
            if !designation.is_empty() {
                return None;
            }

            let Node {
                node: Initializer::List(initializers),
                ..
            } = &**initializer
            else {
                return None;
            };

            Self::parse_table_binary64_initializer(array, initializers)?;
        }

        Some(())
    }
}

impl Function {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(
        node: &Node<FunctionDefinition>,
        functions: &mut VecMap<String, Self>,
        constants: &VecMap<String, ConstantExpression>,
    ) -> Option<()> {
        let ty = match node.node.specifiers.as_slice() {
            [
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node:
                        DeclarationSpecifier::Function(Node {
                            node: FunctionSpecifier::Inline,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ] => ty,
            [
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
            ] => {
                for extension in extensions {
                    match extension {
                        Node {
                            node:
                                Extension::Attribute(Attribute {
                                    name: Node { node: name, .. },
                                    arguments,
                                }),
                            ..
                        } if ["noinline", "cold"].contains(&name.as_str()) => (),
                        _ => return None,
                    }
                }
                ty
            }
            [
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ] => {
                for extension in extensions {
                    match extension {
                        Node {
                            node:
                                Extension::Attribute(Attribute {
                                    name: Node { node: name, .. },
                                    arguments,
                                }),
                            ..
                        } if ["noinline", "cold"].contains(&name.as_str()) => (),
                        _ => return None,
                    }
                }
                ty
            }
            _ => return None,
        };

        let return_ty = match ty {
            Node {
                node: TypeSpecifier::Void,
                ..
            } => None,
            ty => Some(Type::parse(ty)?),
        };

        let DeclaratorKind::Identifier(Node {
            node: Identifier { name },
            ..
        }) = &node.node.declarator.node.kind.node
        else {
            return None;
        };

        // skip dummy functions that GNU libc does not provide
        if functions.contains_key(&format!("cr_{name}")) {
            return Some(());
        }

        let [
            Node {
                node:
                    DerivedDeclarator::Function(Node {
                        node:
                            FunctionDeclarator {
                                parameters,
                                ellipsis: Ellipsis::None,
                            },
                        ..
                    }),
                ..
            },
        ] = node.node.declarator.node.derived.as_slice()
        else {
            return None;
        };

        let mut params = VecMap::with_capacity(parameters.len());

        for Node {
            node:
                ParameterDeclaration {
                    specifiers,
                    declarator,
                    extensions,
                },
            ..
        } in parameters
        {
            let (ty, r#const) = match specifiers.as_slice() {
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Void,
                                ..
                            }),
                        ..
                    },
                ] if declarator.is_none() && extensions.is_empty() => continue,
                [
                    Node {
                        node: DeclarationSpecifier::Extension(extensions),
                        ..
                    },
                    Node {
                        node: DeclarationSpecifier::TypeSpecifier(ty),
                        ..
                    },
                ] if matches!(extensions.as_slice(), [Node {
                    node: Extension::Attribute(Attribute { name: Node {
                        node: name,
                        ..
                    }, arguments }),
                    ..
                }] if name == "unused" && arguments.is_empty()) =>
                {
                    (ty, false)
                }
                [
                    Node {
                        node: DeclarationSpecifier::TypeSpecifier(ty),
                        ..
                    },
                ] => (ty, false),
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeQualifier(Node {
                                node: TypeQualifier::Const,
                                ..
                            }),
                        ..
                    },
                    Node {
                        node: DeclarationSpecifier::TypeSpecifier(ty),
                        ..
                    },
                ] => (ty, true),
                _ => return None,
            };

            let param_ty = Type::parse(ty)?;

            if !extensions.is_empty() {
                return None;
            }

            let Some(Node {
                node:
                    Declarator {
                        kind:
                            Node {
                                node:
                                    DeclaratorKind::Identifier(Node {
                                        node: Identifier { name },
                                        ..
                                    }),
                                ..
                            },
                        derived,
                        extensions,
                    },
                ..
            }) = declarator
            else {
                return None;
            };

            let param_ty = match (param_ty, r#const, derived.as_slice()) {
                // TODO: can we do anything with this constness?
                (param_ty, _, []) => param_ty,
                (
                    param_ty,
                    false,
                    [
                        Node {
                            node: DerivedDeclarator::Pointer(qualifiers),
                            ..
                        },
                    ],
                ) if qualifiers.is_empty() => Type::Out(Box::new(param_ty)),
                (
                    Type::F32,
                    true,
                    [
                        Node {
                            node: DerivedDeclarator::Pointer(qualifiers),
                            ..
                        },
                    ],
                ) if qualifiers.is_empty() => Type::ArrayF32 {
                    shape: TableShapeVec::Slice(Vec::new()),
                },
                (
                    Type::F64,
                    true,
                    [
                        Node {
                            node: DerivedDeclarator::Pointer(qualifiers),
                            ..
                        },
                    ],
                ) if qualifiers.is_empty() => Type::ArrayF64 {
                    shape: TableShapeVec::Slice(Vec::new()),
                },
                (
                    Type::F64,
                    true,
                    [
                        Node {
                            node:
                                DerivedDeclarator::Array(Node {
                                    node: ArrayDeclarator { .. },
                                    ..
                                }),
                            ..
                        },
                        ..,
                    ],
                ) => Type::ArrayF64 {
                    shape: ConstantExpression::parse_table_shape(derived.as_slice())?,
                },
                _ => return None,
            };

            if !extensions.is_empty() {
                return None;
            }

            params.insert(String::from(name), param_ty);
        }

        if ["cr_lgammaf16", "cr_lgammaf", "cr_lgamma"].contains(&name.as_str()) {
            params.insert(String::from("signgam"), Type::Out(Box::new(Type::I32)));
        }

        if !node.node.declarations.is_empty() {
            return None;
        }

        let Statement::Compound(blocks) = &node.node.statement.node else {
            return None;
        };

        let mut variables = params.clone();
        for (name, table) in constants {
            let ty = match table {
                ConstantExpression::F16(_) => Type::F16,
                ConstantExpression::F32(_) => Type::F32,
                ConstantExpression::F64(_) => Type::F64,
                ConstantExpression::U16(_) => Type::U16,
                ConstantExpression::U32(_) => Type::U32,
                ConstantExpression::I32(_) => Type::I32,
                ConstantExpression::U64(_) => Type::U64,
                ConstantExpression::I64(_) => Type::I64,
                ConstantExpression::U128(_) => Type::U128,
                ConstantExpression::TableU16(table) => Type::ArrayU16 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableU32(table) => Type::ArrayU32 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableI32(table) => Type::ArrayI32 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableU64(table) => Type::ArrayU64 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableU128(table) => Type::ArrayU128 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableF16(table) => Type::ArrayF16 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableF32(table) => Type::ArrayF32 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
                ConstantExpression::TableF64(table) => Type::ArrayF64 {
                    shape: TableShapeVec::Array(Vec::from(table.shape())),
                },
            };
            variables.insert(String::from(name), ty);
        }

        functions.insert(
            String::from(name),
            match return_ty {
                None => Self::Unit {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::F16) => Self::F16 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::F32) => Self::F32 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::F64) => Self::F64 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::U16) => Self::U16 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::U32) => Self::U32 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::I32) => Self::I32 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::U64) => Self::U64 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::I64) => Self::I64 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::U128) => Self::U128 {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                Some(Type::FloatingException) => Self::FloatingException {
                    parameters: params,
                    statements: PortedStatement::parse_scope(blocks, &variables, functions)?,
                },
                _ => return None,
            },
        );

        Some(())
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_declaration(
        node: &Node<Declaration>,
        functions: &mut VecMap<String, Self>,
    ) -> Option<()> {
        let ty = match node.node.specifiers.as_slice() {
            [
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node:
                        DeclarationSpecifier::Function(Node {
                            node: FunctionSpecifier::Inline,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ] => ty,
            [
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
            ] => {
                for extension in extensions {
                    match extension {
                        Node {
                            node:
                                Extension::Attribute(Attribute {
                                    name: Node { node: name, .. },
                                    arguments,
                                }),
                            ..
                        } if ["noinline", "cold"].contains(&name.as_str()) => (),
                        _ => return None,
                    }
                }
                ty
            }
            _ => return None,
        };

        let return_ty = match ty {
            Node {
                node: TypeSpecifier::Void,
                ..
            } => None,
            ty => Some(Type::parse(ty)?),
        };

        let [declarator] = node.node.declarators.as_slice() else {
            return None;
        };

        let DeclaratorKind::Identifier(Node {
            node: Identifier { name },
            ..
        }) = &declarator.node.declarator.node.kind.node
        else {
            return None;
        };

        let [
            Node {
                node:
                    DerivedDeclarator::Function(Node {
                        node:
                            FunctionDeclarator {
                                parameters,
                                ellipsis: Ellipsis::None,
                            },
                        ..
                    }),
                ..
            },
        ] = declarator.node.declarator.node.derived.as_slice()
        else {
            return None;
        };

        let mut params = VecMap::with_capacity(parameters.len());

        for (
            i,
            Node {
                node:
                    ParameterDeclaration {
                        specifiers,
                        declarator,
                        extensions,
                    },
                ..
            },
        ) in parameters.iter().enumerate()
        {
            let (ty, r#const) = match specifiers.as_slice() {
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeSpecifier(Node {
                                node: TypeSpecifier::Void,
                                ..
                            }),
                        ..
                    },
                ] if declarator.is_none() && extensions.is_empty() => continue,
                [
                    Node {
                        node: DeclarationSpecifier::Extension(extensions),
                        ..
                    },
                    Node {
                        node: DeclarationSpecifier::TypeSpecifier(ty),
                        ..
                    },
                ] if matches!(extensions.as_slice(), [Node {
                    node: Extension::Attribute(Attribute { name: Node {
                        node: name,
                        ..
                    }, arguments }),
                    ..
                }] if name == "unused" && arguments.is_empty()) =>
                {
                    (ty, false)
                }
                [
                    Node {
                        node: DeclarationSpecifier::TypeSpecifier(ty),
                        ..
                    },
                ] => (ty, false),
                [
                    Node {
                        node:
                            DeclarationSpecifier::TypeQualifier(Node {
                                node: TypeQualifier::Const,
                                ..
                            }),
                        ..
                    },
                    Node {
                        node: DeclarationSpecifier::TypeSpecifier(ty),
                        ..
                    },
                ] => (ty, true),
                _ => return None,
            };

            let param_ty = Type::parse(ty)?;

            if !extensions.is_empty() {
                return None;
            }

            let (name, derived, extensions) = match declarator {
                None => (None, [].as_slice(), [].as_slice()),
                Some(Node {
                    node:
                        Declarator {
                            kind:
                                Node {
                                    node:
                                        DeclaratorKind::Identifier(Node {
                                            node: Identifier { name },
                                            ..
                                        }),
                                    ..
                                },
                            derived,
                            extensions,
                        },
                    ..
                }) => (Some(name), derived.as_slice(), extensions.as_slice()),
                Some(Node {
                    node:
                        Declarator {
                            kind:
                                Node {
                                    node: DeclaratorKind::Abstract,
                                    ..
                                },
                            derived,
                            extensions,
                        },
                    ..
                }) => (None, derived.as_slice(), extensions.as_slice()),
                Some(_) => return None,
            };

            let param_ty = match (param_ty, r#const, derived) {
                // TODO: can we do anything with this constness?
                (param_ty, _, []) => param_ty,
                (
                    param_ty,
                    false,
                    [
                        Node {
                            node: DerivedDeclarator::Pointer(qualifiers),
                            ..
                        },
                    ],
                ) if qualifiers.is_empty() => Type::Out(Box::new(param_ty)),
                (
                    Type::F32,
                    true,
                    [
                        Node {
                            node: DerivedDeclarator::Pointer(qualifiers),
                            ..
                        },
                    ],
                ) if qualifiers.is_empty() => Type::ArrayF32 {
                    shape: TableShapeVec::Slice(Vec::new()),
                },
                (
                    Type::F64,
                    true,
                    [
                        Node {
                            node: DerivedDeclarator::Pointer(qualifiers),
                            ..
                        },
                    ],
                ) if qualifiers.is_empty() => Type::ArrayF64 {
                    shape: TableShapeVec::Slice(Vec::new()),
                },
                (
                    Type::F64,
                    true,
                    [
                        Node {
                            node:
                                DerivedDeclarator::Array(Node {
                                    node: ArrayDeclarator { .. },
                                    ..
                                }),
                            ..
                        },
                        ..,
                    ],
                ) => Type::ArrayF64 {
                    shape: ConstantExpression::parse_table_shape(derived)?,
                },
                _ => return None,
            };

            if !extensions.is_empty() {
                return None;
            }

            #[expect(clippy::option_if_let_else)]
            params.insert(
                match name {
                    Some(name) => String::from(name),
                    None => format!("{i}"),
                },
                param_ty,
            );
        }

        if name == "cr_lgammaf16" {
            params.insert(String::from("signgam"), Type::Out(Box::new(Type::I32)));
        }

        if declarator.node.initializer.is_some() {
            return None;
        }

        // insert a dummy function for now
        functions.insert(
            String::from(name),
            match return_ty {
                None => Self::Unit {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::F16) => Self::F16 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::F32) => Self::F32 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::F64) => Self::F64 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::U16) => Self::U16 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::U32) => Self::U32 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::I32) => Self::I32 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::U64) => Self::U64 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::I64) => Self::I64 {
                    parameters: params,
                    statements: Vec::new(),
                },
                Some(Type::FloatingException) => Self::FloatingException {
                    parameters: params,
                    statements: Vec::new(),
                },
                _ => return None,
            },
        );

        Some(())
    }
}

#[derive(Clone)]
pub enum Type {
    Bool,
    F16,
    F32,
    F64,
    U16,
    U32,
    I32,
    U64,
    I64,
    U128,
    ArrayU16 { shape: TableShapeVec },
    ArrayU32 { shape: TableShapeVec },
    ArrayI32 { shape: TableShapeVec },
    ArrayU64 { shape: TableShapeVec },
    ArrayU128 { shape: TableShapeVec },
    ArrayF16 { shape: TableShapeVec },
    ArrayF32 { shape: TableShapeVec },
    ArrayF64 { shape: TableShapeVec },
    FloatingException,
    Out(Box<Self>),
}

impl Type {
    fn parse(ty: &Node<TypeSpecifier>) -> Option<Self> {
        let ty = match ty {
            Node {
                node:
                    TypeSpecifier::TypedefName(Node {
                        node: Identifier { name },
                        ..
                    }),
                ..
            } => match name.as_str() {
                "b16u16_u" => Self::F16,
                "b32u32_u" => Self::F32,
                "b64u64_u" | "f64_u" => Self::F64,
                "uint16_t" => Self::U16,
                "uint32_t" => Self::U32,
                "int32_t" => Self::I32,
                "uint64_t" | "u64" => Self::U64,
                "int64_t" | "i64" => Self::I64,
                "u128" => Self::U128,
                "fexcept_t" => Self::FloatingException,
                _ => return None,
            },
            Node {
                node:
                    TypeSpecifier::TS18661Float(TS18661FloatType {
                        format: TS18661FloatFormat::BinaryInterchange,
                        width: 16,
                    }),
                ..
            } => Self::F16,
            Node {
                node: TypeSpecifier::Float,
                ..
            } => Self::F32,
            Node {
                node: TypeSpecifier::Double,
                ..
            } => Self::F64,
            Node {
                node: TypeSpecifier::Unsigned,
                ..
            } => Self::U32,
            Node {
                node: TypeSpecifier::Int,
                ..
            } => Self::I32,
            _ => return None,
        };

        Some(ty)
    }
}

pub trait TypedExpression: Sized + Clone + Into<AnyExpression> {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self>;

    #[must_use]
    fn parse_optional(
        node: Option<&Node<Expression>>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        Self::parse(node?, variables, functions)
    }

    #[must_use]
    fn constant_fold(self) -> Self;

    #[must_use]
    fn map(self, mapper: &mut impl Mapper) -> Self;

    #[must_use]
    fn declare_variable(name: String) -> Option<VariableDeclaration>;

    #[must_use]
    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration>;

    #[must_use]
    fn identifier(name: String) -> Self;

    #[must_use]
    fn identifier_like(&self, name: String) -> Self;

    #[must_use]
    fn purity(&self) -> Purity;

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>);
}

#[derive(Copy, Clone, PartialEq, Eq, PartialOrd, Ord)]
pub enum Purity {
    Pure = 2,
    MaybePure = 1,
    Impure = 0,
}

impl TypedExpression for ExpressionUnit {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match node {
            Node {
                node: Expression::Call(x),
                ..
            } => {
                let Node {
                    node: CallExpression { callee, arguments },
                    ..
                } = &**x;
                let Node {
                    node: Expression::Identifier(identifier),
                    ..
                } = &**callee
                else {
                    return None;
                };
                let Node {
                    node: Identifier { name },
                    ..
                } = &**identifier;
                let function = functions.get(name)?;
                let typed_arguments = AnyExpression::parse_function_call_parameters(
                    function, arguments, variables, functions,
                )?;
                let Function::Unit { .. } = function else {
                    return None;
                };
                Some(Self::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })
            }
            _ => None,
        }
    }

    fn parse_optional(
        node: Option<&Node<Expression>>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        #[expect(clippy::option_if_let_else)]
        match node {
            Some(node) => Self::parse(node, variables, functions),
            None => Some(Self::Unit),
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Unit => self,
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_unit(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("unit variable")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Unit => Purity::Pure,
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Unit => (),
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionUnit> for AnyExpression {
    #[expect(clippy::unimplemented)]
    fn from(_value: ExpressionUnit) -> Self {
        unimplemented!("any unit expression")
    }
}

impl TypedExpression for ExpressionF16 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::F16(expr) => Some(expr),
            AnyExpression::F32(expr) => Some(Self::F32AsF16(Box::new(expr))),
            AnyExpression::F64(expr) => Some(Self::F64AsF16(Box::new(expr))),
            AnyExpression::I32(expr) => Some(Self::I32AsF16(Box::new(expr))),
            AnyExpression::Bool(_)
            | AnyExpression::U16(_)
            | AnyExpression::U32(_)
            | AnyExpression::U64(_)
            | AnyExpression::I64(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) => self,
            Self::F16FromBits(expr) => match expr.constant_fold() {
                ExpressionU16::Constant(value) => Self::Constant(f16::from_bits(value)),
                expr => Self::F16FromBits(Box::new(expr)),
            },
            Self::F32AsF16(expr) => match expr.constant_fold() {
                ExpressionF32::Constant(value) => Self::Constant(value as f16),
                expr => Self::F32AsF16(Box::new(expr)),
            },
            Self::F64AsF16(expr) => match expr.constant_fold() {
                ExpressionF64::Constant(value) => Self::Constant(value as f16),
                expr => Self::F64AsF16(Box::new(expr)),
            },
            Self::I32AsF16(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_lossless)] // FIXME
                ExpressionI32::Constant(value) => Self::Constant(value as f16),
                expr => Self::I32AsF16(Box::new(expr)),
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a.to_bits() == b.to_bits() => {
                        Self::Constant(a)
                    }
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Divide { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left / right),
                (left, right) => Self::Divide {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableF16::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableF16::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::Negate(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(-value),
                expr => Self::Negate(Box::new(expr)),
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_f16(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::F16,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) => Purity::MaybePure,
            Self::F16FromBits(expr) => expr.purity(),
            Self::F32AsF16(expr) => expr.purity(),
            Self::F64AsF16(expr) => expr.purity(),
            Self::I32AsF16(expr) => expr.purity(),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::Subtract { left, right }
            | Self::Add { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right } => left.purity().min(right.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::Negate(expr) => expr.purity(),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) => {
                set.insert(name.as_str());
            }
            Self::F16FromBits(expr) => expr.variables(set),
            Self::F32AsF16(expr) => expr.variables(set),
            Self::F64AsF16(expr) => expr.variables(set),
            Self::I32AsF16(expr) => expr.variables(set),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::Subtract { left, right }
            | Self::Add { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::Negate(expr) => expr.variables(set),
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionF16> for AnyExpression {
    fn from(expr: ExpressionF16) -> Self {
        Self::F16(expr)
    }
}

impl TypedExpression for ExpressionF32 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::F16(expr) => Some(Self::F32FromF16(Box::new(expr))),
            AnyExpression::F32(expr) => Some(expr),
            AnyExpression::F64(expr) => Some(Self::F64AsF32(Box::new(expr))),
            AnyExpression::U32(expr) => Some(Self::U32AsF32(Box::new(expr))),
            AnyExpression::I32(expr) => Some(Self::I32AsF32(Box::new(expr))),
            AnyExpression::I64(expr) => Some(Self::I64AsF32(Box::new(expr))),
            AnyExpression::Bool(_)
            | AnyExpression::U16(_)
            | AnyExpression::U64(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) => self,
            Self::F32FromBits(expr) => match expr.constant_fold() {
                ExpressionU32::Constant(value) => Self::Constant(f32::from_bits(value)),
                expr => Self::F32FromBits(Box::new(expr)),
            },
            Self::F32FromF16(expr) => match expr.constant_fold() {
                ExpressionF16::Constant(value) => Self::Constant(f32::from(value)),
                expr => Self::F32FromF16(Box::new(expr)),
            },
            Self::F64AsF32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionF64::Constant(value) => Self::Constant(value as f32),
                expr => Self::F64AsF32(Box::new(expr)),
            },
            Self::U32AsF32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_precision_loss)]
                ExpressionU32::Constant(value) => Self::Constant(value as f32),
                expr => Self::U32AsF32(Box::new(expr)),
            },
            Self::I32AsF32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_precision_loss)]
                ExpressionI32::Constant(value) => Self::Constant(value as f32),
                expr => Self::I32AsF32(Box::new(expr)),
            },
            Self::I64AsF32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_precision_loss)]
                ExpressionI64::Constant(value) => Self::Constant(value as f32),
                expr => Self::I64AsF32(Box::new(expr)),
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a.to_bits() == b.to_bits() => {
                        Self::Constant(a)
                    }
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::Divide { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left / right),
                (left, right) => Self::Divide {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::FusedMultiplyAdd { a, b, c } => {
                match (a.constant_fold(), b.constant_fold(), c.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b), Self::Constant(c)) => {
                        Self::Constant(f32::mul_add(a, b, c))
                    }
                    (a, b, c) => Self::FusedMultiplyAdd {
                        a: Box::new(a),
                        b: Box::new(b),
                        c: Box::new(c),
                    },
                }
            }
            Self::Copysign { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => {
                    Self::Constant(f32::copysign(left, right))
                }
                (left, right) => Self::Copysign {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::FMin { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => {
                    // fmin ignores NaNs
                    Self::Constant(f32::min(left, right))
                }
                (left, right) => Self::FMin {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::FMax { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => {
                    // fmax ignores NaNs
                    Self::Constant(f32::max(left, right))
                }
                (left, right) => Self::FMax {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Negate(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(-value),
                expr => Self::Negate(Box::new(expr)),
            },
            Self::Sqrt(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.sqrt()),
                expr => Self::Sqrt(Box::new(expr)),
            },
            Self::Abs(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.abs()),
                expr => Self::Abs(Box::new(expr)),
            },
            Self::Floor(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.floor()),
                expr => Self::Floor(Box::new(expr)),
            },
            Self::RoundTiesEven(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.round_ties_even()),
                expr => Self::RoundTiesEven(Box::new(expr)),
            },
            Self::RoundTiesAwayFromZero(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.round()),
                expr => Self::RoundTiesAwayFromZero(Box::new(expr)),
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableF32::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableF32::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_f32(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::F32,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) => Purity::MaybePure,
            Self::F32FromBits(expr) | Self::U32AsF32(expr) => expr.purity(),
            Self::F32FromF16(expr) => expr.purity(),
            Self::F64AsF32(expr) => expr.purity(),
            Self::I32AsF32(expr) => expr.purity(),
            Self::I64AsF32(expr) => expr.purity(),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::Subtract { left, right }
            | Self::Add { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Copysign { left, right }
            | Self::FMin { left, right }
            | Self::FMax { left, right } => left.purity().min(right.purity()),
            Self::FusedMultiplyAdd { a, b, c } => a.purity().min(b.purity()).min(c.purity()),
            Self::Negate(expr)
            | Self::Sqrt(expr)
            | Self::Abs(expr)
            | Self::Floor(expr)
            | Self::RoundTiesEven(expr)
            | Self::RoundTiesAwayFromZero(expr) => expr.purity(),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) => {
                set.insert(name.as_str());
            }
            Self::F32FromBits(expr) | Self::U32AsF32(expr) => expr.variables(set),
            Self::F32FromF16(expr) => expr.variables(set),
            Self::F64AsF32(expr) => expr.variables(set),
            Self::I32AsF32(expr) => expr.variables(set),
            Self::I64AsF32(expr) => expr.variables(set),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::Subtract { left, right }
            | Self::Add { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Copysign { left, right }
            | Self::FMin { left, right }
            | Self::FMax { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::FusedMultiplyAdd { a, b, c } => {
                a.variables(set);
                b.variables(set);
                c.variables(set);
            }
            Self::Negate(expr)
            | Self::Sqrt(expr)
            | Self::Abs(expr)
            | Self::Floor(expr)
            | Self::RoundTiesEven(expr)
            | Self::RoundTiesAwayFromZero(expr) => expr.variables(set),
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionF32> for AnyExpression {
    fn from(expr: ExpressionF32) -> Self {
        Self::F32(expr)
    }
}

impl TypedExpression for ExpressionF64 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::F16(expr) => Some(Self::F64FromF16(Box::new(expr))),
            AnyExpression::F32(expr) => Some(Self::F64FromF32(Box::new(expr))),
            AnyExpression::F64(expr) => Some(expr),
            AnyExpression::I32(expr) => Some(Self::F64FromI32(Box::new(expr))),
            AnyExpression::U64(expr) => Some(Self::U64AsF64(Box::new(expr))),
            AnyExpression::I64(expr) => Some(Self::I64AsF64(Box::new(expr))),
            AnyExpression::Bool(_)
            | AnyExpression::U16(_)
            | AnyExpression::U32(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => self,
            Self::F64FromBits(expr) => match expr.constant_fold() {
                ExpressionU64::Constant(value) => Self::Constant(f64::from_bits(value)),
                expr => Self::F64FromBits(Box::new(expr)),
            },
            Self::F64FromF16(expr) => match expr.constant_fold() {
                ExpressionF16::Constant(value) => Self::Constant(f64::from(value)),
                expr => Self::F64FromF16(Box::new(expr)),
            },
            Self::F64FromF32(expr) => match expr.constant_fold() {
                ExpressionF32::Constant(value) => Self::Constant(f64::from(value)),
                expr => Self::F64FromF32(Box::new(expr)),
            },
            Self::F64FromI32(expr) => match expr.constant_fold() {
                ExpressionI32::Constant(value) => Self::Constant(f64::from(value)),
                expr => Self::F64FromI32(Box::new(expr)),
            },
            Self::U64AsF64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_precision_loss)]
                ExpressionU64::Constant(value) => Self::Constant(value as f64),
                expr => Self::U64AsF64(Box::new(expr)),
            },
            Self::I64AsF64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_precision_loss)]
                ExpressionI64::Constant(value) => Self::Constant(value as f64),
                expr => Self::I64AsF64(Box::new(expr)),
            },
            Self::Negate(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(-value),
                expr => Self::Negate(Box::new(expr)),
            },
            Self::Sqrt(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.sqrt()),
                expr => Self::Sqrt(Box::new(expr)),
            },
            Self::Abs(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.abs()),
                expr => Self::Abs(Box::new(expr)),
            },
            Self::Floor(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.floor()),
                expr => Self::Floor(Box::new(expr)),
            },
            Self::RoundTiesEven(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.round_ties_even()),
                expr => Self::RoundTiesEven(Box::new(expr)),
            },
            Self::RoundTiesAwayFromZero(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.round()),
                expr => Self::RoundTiesAwayFromZero(Box::new(expr)),
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Divide { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left / right),
                (left, right) => Self::Divide {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::FusedMultiplyAdd { a, b, c } => {
                match (a.constant_fold(), b.constant_fold(), c.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b), Self::Constant(c)) => {
                        Self::Constant(f64::mul_add(a, b, c))
                    }
                    (a, b, c) => Self::FusedMultiplyAdd {
                        a: Box::new(a),
                        b: Box::new(b),
                        c: Box::new(c),
                    },
                }
            }
            Self::Copysign { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => {
                    Self::Constant(f64::copysign(left, right))
                }
                (left, right) => Self::Copysign {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::FMax { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => {
                    // fmax ignores NaNs
                    Self::Constant(f64::max(left, right))
                }
                (left, right) => Self::FMax {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::LoadExponent { x, exp } => match (x.constant_fold(), exp.constant_fold()) {
                (Self::Constant(x), ExpressionI32::Constant(exp)) => {
                    Self::Constant(libm::ldexp(x, exp))
                }
                (x, exp) => Self::LoadExponent {
                    x: Box::new(x),
                    exp: Box::new(exp),
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableF64::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableF64::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a.to_bits() == b.to_bits() => {
                        Self::Constant(a)
                    }
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_f64(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::F64,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => Purity::MaybePure,
            Self::F64FromBits(expr) | Self::U64AsF64(expr) => expr.purity(),
            Self::F64FromF16(expr) => expr.purity(),
            Self::F64FromF32(expr) => expr.purity(),
            Self::F64FromI32(expr) => expr.purity(),
            Self::I64AsF64(expr) => expr.purity(),
            Self::Negate(expr)
            | Self::Sqrt(expr)
            | Self::Abs(expr)
            | Self::Floor(expr)
            | Self::RoundTiesEven(expr)
            | Self::RoundTiesAwayFromZero(expr) => expr.purity(),
            Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Copysign { left, right }
            | Self::FMax { left, right } => left.purity().min(right.purity()),
            Self::FusedMultiplyAdd { a, b, c } => a.purity().min(b.purity()).min(c.purity()),
            Self::LoadExponent { x, exp } => x.purity().min(exp.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) | Self::AsMut(name) | Self::Deref(name) => {
                set.insert(name.as_str());
            }
            Self::F64FromBits(expr) | Self::U64AsF64(expr) => expr.variables(set),
            Self::F64FromF16(expr) => expr.variables(set),
            Self::F64FromF32(expr) => expr.variables(set),
            Self::F64FromI32(expr) => expr.variables(set),
            Self::I64AsF64(expr) => expr.variables(set),
            Self::Negate(expr)
            | Self::Sqrt(expr)
            | Self::Abs(expr)
            | Self::Floor(expr)
            | Self::RoundTiesEven(expr)
            | Self::RoundTiesAwayFromZero(expr) => expr.variables(set),
            Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Copysign { left, right }
            | Self::FMax { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::FusedMultiplyAdd { a, b, c } => {
                a.variables(set);
                b.variables(set);
                c.variables(set);
            }
            Self::LoadExponent { x, exp } => {
                x.variables(set);
                exp.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionF64> for AnyExpression {
    fn from(expr: ExpressionF64) -> Self {
        Self::F64(expr)
    }
}

impl TypedExpression for ExpressionU16 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::U16(expr) => Some(expr),
            AnyExpression::U32(expr) => Some(Self::U32AsU16(Box::new(expr))),
            AnyExpression::I32(expr) => Some(Self::I32AsU16(Box::new(expr))),
            AnyExpression::Bool(_)
            | AnyExpression::F16(_)
            | AnyExpression::F32(_)
            | AnyExpression::F64(_)
            | AnyExpression::U64(_)
            | AnyExpression::I64(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) => self,
            Self::U32AsU16(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionU32::Constant(value) => Self::Constant(value as u16),
                expr => Self::U32AsU16(Box::new(expr)),
            },
            Self::I32AsU16(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation, clippy::cast_sign_loss)]
                ExpressionI32::Constant(value) => Self::Constant(value as u16),
                expr => Self::I32AsU16(Box::new(expr)),
            },
            Self::F16ToBits(expr) => match expr.constant_fold() {
                ExpressionF16::Constant(value) => Self::Constant(value.to_bits()),
                expr => Self::F16ToBits(Box::new(expr)),
            },
            Self::BinaryAnd { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left & right),
                    (left, right) => Self::BinaryAnd {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::BinaryOr { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left | right),
                (left, right) => Self::BinaryOr {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryXor { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left ^ right),
                    (left, right) => Self::BinaryXor {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftLeft { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left << right),
                    (left, right) => Self::ShiftLeft {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftRight { left, right } => match (left.constant_fold(), right.constant_fold())
            {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left >> right),
                (left, right) => Self::ShiftRight {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Modulo { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left % right),
                (left, right) => Self::Modulo {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableU16::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableU16::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_u16(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::U16,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) => Purity::MaybePure,
            Self::U32AsU16(expr) => expr.purity(),
            Self::I32AsU16(expr) => expr.purity(),
            Self::F16ToBits(expr) => expr.purity(),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Modulo { left, right } => left.purity().min(right.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) => {
                set.insert(name.as_str());
            }
            Self::U32AsU16(expr) => expr.variables(set),
            Self::I32AsU16(expr) => expr.variables(set),
            Self::F16ToBits(expr) => expr.variables(set),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Modulo { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionU16> for AnyExpression {
    fn from(expr: ExpressionU16) -> Self {
        Self::U16(expr)
    }
}

impl TypedExpression for ExpressionU32 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::Bool(expr) => Some(Self::U32FromBool(Box::new(expr))),
            AnyExpression::U16(expr) => Some(Self::U32FromU16(Box::new(expr))),
            AnyExpression::U32(expr) => Some(expr),
            AnyExpression::I32(expr) => Some(Self::I32AsU32(Box::new(expr))),
            AnyExpression::F32(expr) => Some(Self::F32AsU32(Box::new(expr))),
            AnyExpression::F64(expr) => Some(Self::F64AsU32(Box::new(expr))),
            AnyExpression::U64(expr) => Some(Self::U64AsU32(Box::new(expr))),
            AnyExpression::F16(_)
            | AnyExpression::I64(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) | Self::PostDecrement(_) => self,
            Self::U32FromBool(expr) => match expr.constant_fold() {
                ExpressionBool::Constant(value) => Self::Constant(u32::from(value)),
                expr => Self::U32FromBool(Box::new(expr)),
            },
            Self::U32FromU16(expr) => match expr.constant_fold() {
                ExpressionU16::Constant(value) => Self::Constant(u32::from(value)),
                expr => Self::U32FromU16(Box::new(expr)),
            },
            Self::I32AsU32(expr) => match expr.constant_fold() {
                ExpressionI32::Constant(value) => Self::Constant(value.cast_unsigned()),
                expr => Self::I32AsU32(Box::new(expr)),
            },
            Self::F32ToBits(expr) => match expr.constant_fold() {
                ExpressionF32::Constant(value) => Self::Constant(value.to_bits()),
                expr => Self::F32ToBits(Box::new(expr)),
            },
            Self::F32AsU32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation, clippy::cast_sign_loss)]
                ExpressionF32::Constant(value) => Self::Constant(value as u32),
                expr => Self::F32AsU32(Box::new(expr)),
            },
            Self::F64AsU32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation, clippy::cast_sign_loss)]
                ExpressionF64::Constant(value) => Self::Constant(value as u32),
                expr => Self::F64AsU32(Box::new(expr)),
            },
            Self::U64AsU32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionU64::Constant(value) => Self::Constant(value as u32),
                expr => Self::U64AsU32(Box::new(expr)),
            },
            Self::BinaryNot(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(!value),
                expr => Self::BinaryNot(Box::new(expr)),
            },
            Self::BinaryAnd { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left & right),
                    (left, right) => Self::BinaryAnd {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::BinaryOr { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left | right),
                (left, right) => Self::BinaryOr {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryXor { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left ^ right),
                    (left, right) => Self::BinaryXor {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftLeft { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left << right),
                    (left, right) => Self::ShiftLeft {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftRight { left, right } => match (left.constant_fold(), right.constant_fold())
            {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left >> right),
                (left, right) => Self::ShiftRight {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Divide { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left / right),
                (left, right) => Self::Divide {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Modulo { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left % right),
                (left, right) => Self::Modulo {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::WrappingNegate(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.wrapping_neg()),
                expr => Self::WrappingNegate(Box::new(expr)),
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a == b => Self::Constant(a),
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableU32::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableU32::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
            Self::CountLeadingZerosU32(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.leading_zeros()),
                expr => Self::CountLeadingZerosU32(Box::new(expr)),
            },
            Self::CountLeadingZerosU64(expr) => match expr.constant_fold() {
                ExpressionU64::Constant(value) => Self::Constant(value.leading_zeros()),
                expr => Self::CountLeadingZerosU64(Box::new(expr)),
            },
            Self::CountTrailingZerosU32(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.trailing_zeros()),
                expr => Self::CountTrailingZerosU32(Box::new(expr)),
            },
            Self::CountTrailingZerosU64(expr) => match expr.constant_fold() {
                ExpressionU64::Constant(value) => Self::Constant(value.trailing_zeros()),
                expr => Self::CountTrailingZerosU64(Box::new(expr)),
            },
            Self::CountOnesU32(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value.count_ones()),
                expr => Self::CountOnesU32(Box::new(expr)),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_u32(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::U32,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) => Purity::MaybePure,
            Self::U32FromBool(expr) => expr.purity(),
            Self::U32FromU16(expr) => expr.purity(),
            Self::I32AsU32(expr) => expr.purity(),
            Self::F32ToBits(expr) | Self::F32AsU32(expr) => expr.purity(),
            Self::F64AsU32(expr) => expr.purity(),
            Self::U64AsU32(expr)
            | Self::CountLeadingZerosU64(expr)
            | Self::CountTrailingZerosU64(expr) => expr.purity(),
            Self::BinaryNot(expr)
            | Self::WrappingNegate(expr)
            | Self::CountLeadingZerosU32(expr)
            | Self::CountTrailingZerosU32(expr)
            | Self::CountOnesU32(expr) => expr.purity(),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Modulo { left, right } => left.purity().min(right.purity()),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::PostDecrement(_) | Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) | Self::PostDecrement(name) => {
                set.insert(name.as_str());
            }
            Self::U32FromBool(expr) => expr.variables(set),
            Self::U32FromU16(expr) => expr.variables(set),
            Self::I32AsU32(expr) => expr.variables(set),
            Self::F32ToBits(expr) | Self::F32AsU32(expr) => expr.variables(set),
            Self::F64AsU32(expr) => expr.variables(set),
            Self::U64AsU32(expr)
            | Self::CountLeadingZerosU64(expr)
            | Self::CountTrailingZerosU64(expr) => expr.variables(set),
            Self::BinaryNot(expr)
            | Self::WrappingNegate(expr)
            | Self::CountLeadingZerosU32(expr)
            | Self::CountTrailingZerosU32(expr)
            | Self::CountOnesU32(expr) => expr.variables(set),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Modulo { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionU32> for AnyExpression {
    fn from(expr: ExpressionU32) -> Self {
        Self::U32(expr)
    }
}

impl TypedExpression for ExpressionI32 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::Bool(expr) => Some(Self::I32FromBool(Box::new(expr))),
            AnyExpression::U16(expr) => Some(Self::I32FromU16(Box::new(expr))),
            AnyExpression::U32(expr) => Some(Self::U32AsI32(Box::new(expr))),
            AnyExpression::I32(expr) => Some(expr),
            AnyExpression::F32(expr) => Some(Self::F32AsI32(Box::new(expr))),
            AnyExpression::F64(expr) => Some(Self::F64AsI32(Box::new(expr))),
            AnyExpression::U64(expr) => Some(Self::U64AsI32(Box::new(expr))),
            AnyExpression::I64(expr) => Some(Self::I64AsI32(Box::new(expr))),
            AnyExpression::U128(expr) => Some(Self::U128AsI32(Box::new(expr))),
            AnyExpression::F16(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_)
            | Self::Identifier(_)
            | Self::AsMut(_)
            | Self::Deref(_)
            | Self::PreDecrement(_)
            | Self::PostIncrement(_)
            | Self::PostDecrement(_) => self,
            Self::U32AsI32(expr) => match expr.constant_fold() {
                ExpressionU32::Constant(value) => Self::Constant(value.cast_signed()),
                expr => Self::U32AsI32(Box::new(expr)),
            },
            Self::U64AsI32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionU64::Constant(value) => Self::Constant(value as i32),
                expr => Self::U64AsI32(Box::new(expr)),
            },
            Self::I64AsI32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionI64::Constant(value) => Self::Constant(value as i32),
                expr => Self::I64AsI32(Box::new(expr)),
            },
            Self::U128AsI32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionU128::Constant(value) => Self::Constant(value as i32),
                expr => Self::U128AsI32(Box::new(expr)),
            },
            Self::I32FromBool(expr) => match expr.constant_fold() {
                ExpressionBool::Constant(value) => Self::Constant(value.into()),
                ExpressionBool::NotEqual(Comparison::I32 { left, right }) => match *right {
                    Self::Constant(0) => *left,
                    right => {
                        Self::I32FromBool(Box::new(ExpressionBool::NotEqual(Comparison::I32 {
                            left,
                            right: Box::new(right),
                        })))
                    }
                },
                expr => Self::I32FromBool(Box::new(expr)),
            },
            Self::I32FromU16(expr) => match expr.constant_fold() {
                ExpressionU16::Constant(value) => Self::Constant(i32::from(value)),
                expr => Self::I32FromU16(Box::new(expr)),
            },
            Self::F32AsI32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionF32::Constant(value) => Self::Constant(value as i32),
                expr => Self::F32AsI32(Box::new(expr)),
            },
            Self::F64AsI32(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionF64::Constant(value) => Self::Constant(value as i32),
                expr => Self::F64AsI32(Box::new(expr)),
            },
            Self::BinaryNot(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(!value),
                expr => Self::BinaryNot(Box::new(expr)),
            },
            Self::BinaryAnd { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left & right),
                    (left, right) => Self::BinaryAnd {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::BinaryOr { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left | right),
                (left, right) => Self::BinaryOr {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryXor { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left ^ right),
                    (left, right) => Self::BinaryXor {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftLeft { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left << right),
                    (left, right) => Self::ShiftLeft {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftRight { left, right } => match (left.constant_fold(), right.constant_fold())
            {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left >> right),
                (left, right) => Self::ShiftRight {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Divide { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left / right),
                (left, right) => Self::Divide {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Modulo { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left % right),
                (left, right) => Self::Modulo {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Negate(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(-value),
                expr => Self::Negate(Box::new(expr)),
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a == b => Self::Constant(a),
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableI32::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableI32::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_i32(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::I32,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => Purity::MaybePure,
            Self::I32FromBool(expr) => expr.purity(),
            Self::I32FromU16(expr) => expr.purity(),
            Self::U32AsI32(expr) => expr.purity(),
            Self::U64AsI32(expr) => expr.purity(),
            Self::I64AsI32(expr) => expr.purity(),
            Self::U128AsI32(expr) => expr.purity(),
            Self::F32AsI32(expr) => expr.purity(),
            Self::F64AsI32(expr) => expr.purity(),
            Self::BinaryNot(expr) | Self::Negate(expr) => expr.purity(),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Modulo { left, right } => left.purity().min(right.purity()),
            Self::PreDecrement(_) | Self::PostIncrement(_) | Self::PostDecrement(_) => {
                Purity::Impure
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name)
            | Self::AsMut(name)
            | Self::Deref(name)
            | Self::PreDecrement(name)
            | Self::PostIncrement(name)
            | Self::PostDecrement(name) => {
                set.insert(name.as_str());
            }
            Self::I32FromBool(expr) => expr.variables(set),
            Self::I32FromU16(expr) => expr.variables(set),
            Self::U32AsI32(expr) => expr.variables(set),
            Self::U64AsI32(expr) => expr.variables(set),
            Self::I64AsI32(expr) => expr.variables(set),
            Self::U128AsI32(expr) => expr.variables(set),
            Self::F32AsI32(expr) => expr.variables(set),
            Self::F64AsI32(expr) => expr.variables(set),
            Self::BinaryNot(expr) | Self::Negate(expr) => expr.variables(set),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right }
            | Self::Modulo { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionI32> for AnyExpression {
    fn from(expr: ExpressionI32) -> Self {
        Self::I32(expr)
    }
}

impl TypedExpression for ExpressionU64 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::Bool(expr) => Some(Self::U64FromBool(Box::new(expr))),
            AnyExpression::U16(expr) => Some(Self::U64FromU16(Box::new(expr))),
            AnyExpression::U32(expr) => Some(Self::U64FromU32(Box::new(expr))),
            AnyExpression::I32(expr) => Some(Self::I32AsU64(Box::new(expr))),
            AnyExpression::U64(expr) => Some(expr),
            AnyExpression::I64(expr) => Some(Self::I64AsU64(Box::new(expr))),
            AnyExpression::U128(expr) => Some(Self::U128AsU64(Box::new(expr))),
            AnyExpression::F64(expr) => Some(Self::F64AsU64(Box::new(expr))),
            AnyExpression::F16(_)
            | AnyExpression::F32(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => self,
            Self::F64ToBits(expr) => match expr.constant_fold() {
                ExpressionF64::Constant(value) => Self::Constant(value.to_bits()),
                expr => Self::F64ToBits(Box::new(expr)),
            },
            Self::I32AsU64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_sign_loss)]
                ExpressionI32::Constant(value) => Self::Constant(value as u64),
                expr => Self::I32AsU64(Box::new(expr)),
            },
            Self::I64AsU64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_sign_loss)]
                ExpressionI64::Constant(value) => Self::Constant(value as u64),
                expr => Self::I64AsU64(Box::new(expr)),
            },
            Self::F64AsU64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation, clippy::cast_sign_loss)]
                ExpressionF64::Constant(value) => Self::Constant(value as u64),
                expr => Self::F64AsU64(Box::new(expr)),
            },
            Self::U64FromBool(expr) => match expr.constant_fold() {
                ExpressionBool::Constant(value) => Self::Constant(u64::from(value)),
                expr => Self::U64FromBool(Box::new(expr)),
            },
            Self::U64FromU16(expr) => match expr.constant_fold() {
                ExpressionU16::Constant(value) => Self::Constant(u64::from(value)),
                expr => Self::U64FromU16(Box::new(expr)),
            },
            Self::U64FromU32(expr) => match expr.constant_fold() {
                ExpressionU32::Constant(value) => Self::Constant(u64::from(value)),
                expr => Self::U64FromU32(Box::new(expr)),
            },
            Self::U128AsU64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionU128::Constant(value) => Self::Constant(value as u64),
                expr => Self::U128AsU64(Box::new(expr)),
            },
            Self::ShiftLeft { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left << right),
                    (left, right) => Self::ShiftLeft {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftRight { left, right } => match (left.constant_fold(), right.constant_fold())
            {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left >> right),
                (left, right) => Self::ShiftRight {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryNot(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(!value),
                expr => Self::BinaryNot(Box::new(expr)),
            },
            Self::BinaryAnd { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left & right),
                    (left, right) => Self::BinaryAnd {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::BinaryOr { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left | right),
                (left, right) => Self::BinaryOr {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryXor { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left ^ right),
                    (left, right) => Self::BinaryXor {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Divide { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left / right),
                (left, right) => Self::Divide {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableU64::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableU64::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (ExpressionTableU64::TableF64ToBits(table), index) => {
                    Self::F64ToBits(Box::new(ExpressionF64::Index {
                        table,
                        index: Box::new(index),
                    }))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a == b => Self::Constant(a),
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_u64(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::U64,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => Purity::MaybePure,
            Self::U64FromBool(expr) => expr.purity(),
            Self::U64FromU16(expr) => expr.purity(),
            Self::U64FromU32(expr) => expr.purity(),
            Self::I32AsU64(expr) => expr.purity(),
            Self::I64AsU64(expr) => expr.purity(),
            Self::U128AsU64(expr) => expr.purity(),
            Self::F64ToBits(expr) | Self::F64AsU64(expr) => expr.purity(),
            Self::BinaryNot(expr) => expr.purity(),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right } => left.purity().min(right.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) | Self::AsMut(name) | Self::Deref(name) => {
                set.insert(name.as_str());
            }
            Self::U64FromBool(expr) => expr.variables(set),
            Self::U64FromU16(expr) => expr.variables(set),
            Self::U64FromU32(expr) => expr.variables(set),
            Self::I32AsU64(expr) => expr.variables(set),
            Self::I64AsU64(expr) => expr.variables(set),
            Self::U128AsU64(expr) => expr.variables(set),
            Self::F64ToBits(expr) | Self::F64AsU64(expr) => expr.variables(set),
            Self::BinaryNot(expr) => expr.variables(set),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right }
            | Self::Divide { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionU64> for AnyExpression {
    fn from(expr: ExpressionU64) -> Self {
        Self::U64(expr)
    }
}

impl TypedExpression for ExpressionI64 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::Bool(expr) => Some(Self::I64FromBool(Box::new(expr))),
            AnyExpression::U16(expr) => Some(Self::I64FromU16(Box::new(expr))),
            AnyExpression::U32(expr) => Some(Self::I64FromU32(Box::new(expr))),
            AnyExpression::I32(expr) => Some(Self::I64FromI32(Box::new(expr))),
            AnyExpression::U64(expr) => Some(Self::U64AsI64(Box::new(expr))),
            AnyExpression::I64(expr) => Some(expr),
            AnyExpression::F64(expr) => Some(Self::F64AsI64(Box::new(expr))),
            AnyExpression::F16(_)
            | AnyExpression::F32(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => self,
            Self::I64FromBool(expr) => match expr.constant_fold() {
                ExpressionBool::Constant(value) => Self::Constant(i64::from(value)),
                expr => Self::I64FromBool(Box::new(expr)),
            },
            Self::I64FromU16(expr) => match expr.constant_fold() {
                ExpressionU16::Constant(value) => Self::Constant(i64::from(value)),
                expr => Self::I64FromU16(Box::new(expr)),
            },
            Self::I64FromU32(expr) => match expr.constant_fold() {
                ExpressionU32::Constant(value) => Self::Constant(i64::from(value)),
                expr => Self::I64FromU32(Box::new(expr)),
            },
            Self::I64FromI32(expr) => match expr.constant_fold() {
                ExpressionI32::Constant(value) => Self::Constant(i64::from(value)),
                expr => Self::I64FromI32(Box::new(expr)),
            },
            Self::U64AsI64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_wrap)]
                ExpressionU64::Constant(value) => Self::Constant(value as i64),
                expr => Self::U64AsI64(Box::new(expr)),
            },
            Self::F64AsI64(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_possible_truncation)]
                ExpressionF64::Constant(value) => Self::Constant(value as i64),
                expr => Self::F64AsI64(Box::new(expr)),
            },
            Self::BinaryAnd { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left & right),
                    (left, right) => Self::BinaryAnd {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::BinaryOr { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left | right),
                (left, right) => Self::BinaryOr {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryXor { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left ^ right),
                    (left, right) => Self::BinaryXor {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftLeft { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left << right),
                    (left, right) => Self::ShiftLeft {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftRight { left, right } => match (left.constant_fold(), right.constant_fold())
            {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left >> right),
                (left, right) => Self::ShiftRight {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Negate(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(-value),
                expr => Self::Negate(Box::new(expr)),
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a == b => Self::Constant(a),
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_i64(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::I64,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => Purity::MaybePure,
            Self::I64FromBool(expr) => expr.purity(),
            Self::I64FromU16(expr) => expr.purity(),
            Self::I64FromU32(expr) => expr.purity(),
            Self::I64FromI32(expr) => expr.purity(),
            Self::U64AsI64(expr) => expr.purity(),
            Self::F64AsI64(expr) => expr.purity(),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right } => left.purity().min(right.purity()),
            Self::Negate(expr) => expr.purity(),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) | Self::AsMut(name) | Self::Deref(name) => {
                set.insert(name.as_str());
            }
            Self::I64FromBool(expr) => expr.variables(set),
            Self::I64FromU16(expr) => expr.variables(set),
            Self::I64FromU32(expr) => expr.variables(set),
            Self::I64FromI32(expr) => expr.variables(set),
            Self::U64AsI64(expr) => expr.variables(set),
            Self::F64AsI64(expr) => expr.variables(set),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Negate(expr) => expr.variables(set),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionI64> for AnyExpression {
    fn from(expr: ExpressionI64) -> Self {
        Self::I64(expr)
    }
}

impl TypedExpression for ExpressionU128 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::I32(expr) => Some(Self::I32AsU128(Box::new(expr))),
            AnyExpression::U64(expr) => Some(Self::U128FromU64(Box::new(expr))),
            AnyExpression::I64(expr) => Some(Self::I64AsU128(Box::new(expr))),
            AnyExpression::U128(expr) => Some(expr),
            AnyExpression::Bool(_)
            | AnyExpression::F16(_)
            | AnyExpression::F32(_)
            | AnyExpression::F64(_)
            | AnyExpression::U16(_)
            | AnyExpression::U32(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_)
            | AnyExpression::FloatingException(_) => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => self,
            Self::I32AsU128(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_sign_loss)]
                ExpressionI32::Constant(value) => Self::Constant(value as u128),
                expr => Self::I32AsU128(Box::new(expr)),
            },
            Self::I64AsU128(expr) => match expr.constant_fold() {
                #[expect(clippy::cast_sign_loss)]
                ExpressionI64::Constant(value) => Self::Constant(value as u128),
                expr => Self::I64AsU128(Box::new(expr)),
            },
            Self::U128FromU64(expr) => match expr.constant_fold() {
                ExpressionU64::Constant(value) => Self::Constant(u128::from(value)),
                expr => Self::U128FromU64(Box::new(expr)),
            },
            Self::BinaryAnd { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left & right),
                    (left, right) => Self::BinaryAnd {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::BinaryOr { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left | right),
                (left, right) => Self::BinaryOr {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::BinaryXor { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left ^ right),
                    (left, right) => Self::BinaryXor {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftLeft { left, right } => {
                match (left.constant_fold(), right.constant_fold()) {
                    (Self::Constant(left), Self::Constant(right)) => Self::Constant(left << right),
                    (left, right) => Self::ShiftLeft {
                        left: Box::new(left),
                        right: Box::new(right),
                    },
                }
            }
            Self::ShiftRight { left, right } => match (left.constant_fold(), right.constant_fold())
            {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left >> right),
                (left, right) => Self::ShiftRight {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Add { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left + right),
                (left, right) => Self::Add {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Subtract { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left - right),
                (left, right) => Self::Subtract {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Multiply { left, right } => match (left.constant_fold(), right.constant_fold()) {
                (Self::Constant(left), Self::Constant(right)) => Self::Constant(left * right),
                (left, right) => Self::Multiply {
                    left: Box::new(left),
                    right: Box::new(right),
                },
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (ExpressionTableU128::Constant(array), ExpressionUsize::Constant(index)) =>
                {
                    #[expect(clippy::option_if_let_else)]
                    match array.index_axis(Axis(0), index).into_shape_with_order(()) {
                        Ok(array) => Self::Constant(*array.into_scalar()),
                        Err(_) => Self::Index {
                            table: Box::new(ExpressionTableU128::Constant(array)),
                            index: Box::new(ExpressionUsize::Constant(index)),
                        },
                    }
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b)) if a == b => Self::Constant(a),
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_u128(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::U128,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) | Self::AsMut(_) | Self::Deref(_) => Purity::MaybePure,
            Self::I32AsU128(expr) => expr.purity(),
            Self::I64AsU128(expr) => expr.purity(),
            Self::U128FromU64(expr) => expr.purity(),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right } => left.purity().min(right.purity()),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) | Self::AsMut(name) | Self::Deref(name) => {
                set.insert(name.as_str());
            }
            Self::I32AsU128(expr) => expr.variables(set),
            Self::I64AsU128(expr) => expr.variables(set),
            Self::U128FromU64(expr) => expr.variables(set),
            Self::BinaryAnd { left, right }
            | Self::BinaryOr { left, right }
            | Self::BinaryXor { left, right }
            | Self::ShiftLeft { left, right }
            | Self::ShiftRight { left, right }
            | Self::Add { left, right }
            | Self::Subtract { left, right }
            | Self::Multiply { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionU128> for AnyExpression {
    fn from(expr: ExpressionU128) -> Self {
        Self::U128(expr)
    }
}

impl TypedExpression for ExpressionUsize {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::U16(index) => Some(Self::UsizeFromU16(Box::new(index))),
            AnyExpression::U32(index) => Some(Self::U32AsUsize(Box::new(index))),
            AnyExpression::I32(index) => Some(Self::I32AsUsize(Box::new(index))),
            AnyExpression::U64(index) => Some(Self::U64AsUsize(Box::new(index))),
            AnyExpression::I64(index) => Some(Self::I64AsUsize(Box::new(index))),
            _ => None,
        }
    }

    #[expect(clippy::option_if_let_else)]
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) => self,
            Self::UsizeFromU16(expr) => match expr.constant_fold() {
                ExpressionU16::Constant(value) => Self::Constant(usize::from(value)),
                expr => Self::UsizeFromU16(Box::new(expr)),
            },
            Self::U32AsUsize(expr) => match expr.constant_fold() {
                ExpressionU32::Constant(value) => match value.try_into() {
                    Ok(value) => Self::Constant(value),
                    Err(_) => Self::U32AsUsize(Box::new(ExpressionU32::Constant(value))),
                },
                expr => Self::U32AsUsize(Box::new(expr)),
            },
            Self::I32AsUsize(expr) => match expr.constant_fold() {
                ExpressionI32::Constant(value) => match value.try_into() {
                    Ok(value) => Self::Constant(value),
                    Err(_) => Self::I32AsUsize(Box::new(ExpressionI32::Constant(value))),
                },
                expr => Self::I32AsUsize(Box::new(expr)),
            },
            Self::U64AsUsize(expr) => match expr.constant_fold() {
                ExpressionU64::Constant(value) => match value.try_into() {
                    Ok(value) => Self::Constant(value),
                    Err(_) => Self::U64AsUsize(Box::new(ExpressionU64::Constant(value))),
                },
                expr => Self::U64AsUsize(Box::new(expr)),
            },
            Self::I64AsUsize(expr) => match expr.constant_fold() {
                ExpressionI64::Constant(value) => match value.try_into() {
                    Ok(value) => Self::Constant(value),
                    Err(_) => Self::I64AsUsize(Box::new(ExpressionI64::Constant(value))),
                },
                expr => Self::I64AsUsize(Box::new(expr)),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_usize(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("usize variable")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::UsizeFromU16(expr) => expr.purity(),
            Self::U32AsUsize(expr) => expr.purity(),
            Self::I32AsUsize(expr) => expr.purity(),
            Self::U64AsUsize(expr) => expr.purity(),
            Self::I64AsUsize(expr) => expr.purity(),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::UsizeFromU16(expr) => expr.variables(set),
            Self::U32AsUsize(expr) => expr.variables(set),
            Self::I32AsUsize(expr) => expr.variables(set),
            Self::U64AsUsize(expr) => expr.variables(set),
            Self::I64AsUsize(expr) => expr.variables(set),
        }
    }
}

impl From<ExpressionUsize> for AnyExpression {
    #[expect(clippy::unimplemented)]
    fn from(_value: ExpressionUsize) -> Self {
        unimplemented!("any usize expression")
    }
}

impl TypedExpression for ExpressionTableF16 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableF16(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b))
                        if a.mapv(f16::to_bits) == b.mapv(f16::to_bits) =>
                    {
                        Self::Constant(a)
                    }
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_f16(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayF16 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableF16 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
        }
    }
}

impl From<ExpressionTableF16> for AnyExpression {
    fn from(expr: ExpressionTableF16) -> Self {
        Self::TableF16(expr)
    }
}

impl TypedExpression for ExpressionTableF32 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableF32(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::Conditional {
                condition,
                then,
                r#else,
            } => match condition.constant_fold() {
                ExpressionBool::Constant(condition) => {
                    if condition {
                        then.constant_fold()
                    } else {
                        r#else.constant_fold()
                    }
                }
                condition => match (then.constant_fold(), r#else.constant_fold()) {
                    (Self::Constant(a), Self::Constant(b))
                        if a.mapv(f32::to_bits) == b.mapv(f32::to_bits) =>
                    {
                        Self::Constant(a)
                    }
                    (then, r#else) => Self::Conditional {
                        condition: Box::new(condition),
                        then: Box::new(then.constant_fold()),
                        r#else: Box::new(r#else.constant_fold()),
                    },
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_f32(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayF32 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableF32 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::Conditional {
                condition,
                then,
                r#else,
            } => condition.purity().min(then.purity()).min(r#else.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::Conditional {
                condition,
                then,
                r#else,
            } => {
                condition.variables(set);
                then.variables(set);
                r#else.variables(set);
            }
        }
    }
}

impl From<ExpressionTableF32> for AnyExpression {
    fn from(expr: ExpressionTableF32) -> Self {
        Self::TableF32(expr)
    }
}

impl TypedExpression for ExpressionTableF64 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableF64(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Dynamic(mut array) => {
                let mut all_const = true;
                array.mapv_inplace(|expr| {
                    let expr = expr.constant_fold();
                    all_const &= matches!(expr, ExpressionF64::Constant(_));
                    expr
                });
                if all_const {
                    Self::Constant(array.mapv_into_any(|expr| match expr {
                        ExpressionF64::Constant(x) => x,
                        #[expect(clippy::unreachable)]
                        _ => unreachable!(),
                    }))
                } else {
                    Self::Dynamic(array)
                }
            }
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
            Self::SliceFrom { table, start } => {
                match (table.constant_fold(), start.constant_fold()) {
                    (Self::Constant(array), ExpressionUsize::Constant(start)) => {
                        Self::Constant(array.slice_axis_move(
                            Axis(0),
                            ndarray::Slice {
                                #[expect(clippy::cast_possible_wrap)] // FIXME
                                start: start as isize,
                                end: None,
                                step: 1,
                            },
                        ))
                    }
                    (table, start) => Self::SliceFrom {
                        table: Box::new(table),
                        start: Box::new(start),
                    },
                }
            }
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_f64(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayF64 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableF64 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Dynamic(expr) => expr
                .iter()
                .map(TypedExpression::purity)
                .min()
                .unwrap_or(Purity::Pure),
            Self::Index { table, index } => table.purity().min(index.purity()),
            Self::SliceFrom { table, start } => table.purity().min(start.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Dynamic(expr) => expr.iter().for_each(|expr| expr.variables(set)),
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
            Self::SliceFrom { table, start } => {
                table.variables(set);
                start.variables(set);
            }
        }
    }
}

impl From<ExpressionTableF64> for AnyExpression {
    fn from(expr: ExpressionTableF64) -> Self {
        Self::TableF64(expr)
    }
}

impl TypedExpression for ExpressionTableU16 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableU16(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_u16(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayU16 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableU16 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Index { table, index } => table.purity().min(index.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
        }
    }
}

impl From<ExpressionTableU16> for AnyExpression {
    fn from(expr: ExpressionTableU16) -> Self {
        Self::TableU16(expr)
    }
}

impl TypedExpression for ExpressionTableU32 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableU32(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_u32(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayU32 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableU32 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Index { table, index } => table.purity().min(index.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
        }
    }
}

impl From<ExpressionTableU32> for AnyExpression {
    fn from(expr: ExpressionTableU32) -> Self {
        Self::TableU32(expr)
    }
}

impl TypedExpression for ExpressionTableI32 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableI32(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_i32(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayI32 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableI32 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Index { table, index } => table.purity().min(index.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
        }
    }
}

impl From<ExpressionTableI32> for AnyExpression {
    fn from(expr: ExpressionTableI32) -> Self {
        Self::TableI32(expr)
    }
}

impl TypedExpression for ExpressionTableU64 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableU64(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::TableF64ToBits(table) => match table.constant_fold() {
                ExpressionTableF64::Constant(array) => {
                    Self::Constant(array.mapv_into_any(f64::to_bits))
                }
                table => Self::TableF64ToBits(Box::new(table)),
            },
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (Self::TableF64ToBits(table), index) => {
                    Self::TableF64ToBits(Box::new(ExpressionTableF64::Index {
                        table,
                        index: Box::new(index),
                    }))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_u64(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayU64 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableU64 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::TableF64ToBits(expr) => expr.purity(),
            Self::Index { table, index } => table.purity().min(index.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::TableF64ToBits(expr) => expr.variables(set),
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
        }
    }
}

impl From<ExpressionTableU64> for AnyExpression {
    fn from(expr: ExpressionTableU64) -> Self {
        Self::TableU64(expr)
    }
}

impl TypedExpression for ExpressionTableU128 {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::TableU128(expr) => Some(expr),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier { .. } => self,
            Self::Index { table, index } => match (table.constant_fold(), index.constant_fold()) {
                (Self::Constant(array), ExpressionUsize::Constant(index)) => {
                    Self::Constant(array.index_axis_move(Axis(0), index))
                }
                (table, index) => Self::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                },
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_table_u128(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::ArrayU128 {
                shape: self.shape().into_vec(),
            },
        })
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("TableU128 identifier without shape")
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::Identifier {
            name,
            shape: self.shape().into_vec(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier { .. } => Purity::MaybePure,
            Self::Index { table, index } => table.purity().min(index.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier { name, .. } => {
                set.insert(name.as_str());
            }
            Self::Index { table, index } => {
                table.variables(set);
                index.variables(set);
            }
        }
    }
}

impl From<ExpressionTableU128> for AnyExpression {
    fn from(expr: ExpressionTableU128) -> Self {
        Self::TableU128(expr)
    }
}

#[derive(Clone)]
pub enum PortedStatement<T: TypedExpression> {
    Noop,
    VariableDeclaration(VariableDeclaration),
    VariableAssignment(VariableAssignment),
    Scope(Vec<Self>),
    If {
        condition: Box<ExpressionBool>,
        then: Vec<Self>,
        r#else: Option<Vec<Self>>,
    },
    Return(Box<T>),
    MatchI32 {
        expression: Box<ExpressionI32>,
        cases: VecMap<Option<i32>, Vec<Self>>,
    },
    Loop(Vec<Self>),
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
    Print {
        format: Vec<String>,
        arguments: Vec<AnyExpression>,
    },
    Break,
    Panic,
}

impl<T: TypedExpression> PortedStatement<T> {
    fn parse(
        node: &Node<BlockItem>,
        variables: &mut VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        match &node.node {
            BlockItem::Declaration(x) => {
                VariableDeclaration::parse(x, variables, statements, functions)
            }
            BlockItem::Statement(x) => Self::parse_statement(x, variables, statements, functions),
            BlockItem::StaticAssert(_) => None,
        }
    }

    fn parse_statement(
        node: &Node<Statement>,
        variables: &mut VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        match &node.node {
            #[expect(clippy::option_if_let_else)]
            Statement::Compound(block) => match Self::parse_scope(block, variables, functions) {
                Some(scope) => {
                    statements.push(Self::Scope(scope));
                    Some(())
                }
                None => None,
            },
            Statement::Expression(None) => Some(()),
            Statement::Expression(Some(x)) => {
                Self::parse_expression_statement(x, variables, statements, functions)
            }
            Statement::If(x) => Self::parse_if(x, variables, statements, functions),
            Statement::Return(x) => {
                if let Some(x) = x
                    && let Node {
                        node: Expression::BinaryOperator(binop),
                        ..
                    } = &**x
                    && let Node {
                        node:
                            BinaryOperatorExpression {
                                operator:
                                    Node {
                                        node:
                                            BinaryOperator::Assign
                                            | BinaryOperator::AssignBitwiseAnd
                                            | BinaryOperator::AssignBitwiseOr
                                            | BinaryOperator::AssignBitwiseXor
                                            | BinaryOperator::AssignDivide
                                            | BinaryOperator::AssignMinus
                                            | BinaryOperator::AssignModulo
                                            | BinaryOperator::AssignMultiply
                                            | BinaryOperator::AssignPlus
                                            | BinaryOperator::AssignShiftLeft
                                            | BinaryOperator::AssignShiftRight,
                                        ..
                                    },
                                lhs,
                                ..
                            },
                        ..
                    } = &**binop
                    && let Node {
                        node: Expression::Identifier(_),
                        ..
                    } = &**lhs
                {
                    Self::parse_expression_statement(x, variables, statements, functions)?;
                    return Self::parse_statement(
                        &Node {
                            node: Statement::Return(Some(lhs.clone())),
                            span: node.span,
                        },
                        variables,
                        statements,
                        functions,
                    );
                }

                statements.push(Self::Return(Box::new(
                    T::parse_optional(x.as_deref(), variables, functions)?.constant_fold(),
                )));
                Some(())
            }
            Statement::For(x) => Self::parse_for_loop(x, variables, statements, functions),
            Statement::While(x) => Self::parse_while_loop(x, variables, statements, functions),
            Statement::DoWhile(x) => Self::parse_do_while_loop(x, variables, statements, functions),
            Statement::Switch(x) => Self::parse_switch(x, variables, statements, functions),
            Statement::Break => {
                statements.push(Self::Break);
                Some(())
            }
            _ => None,
        }
    }

    #[expect(clippy::unnecessary_wraps)]
    fn parse_statement_as_scope(
        node: &Node<Statement>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Vec<Self>> {
        let mut statements = Vec::with_capacity(1);
        let mut variables = variables.clone();
        let Some(()) = Self::parse_statement(node, &mut variables, &mut statements, functions)
        else {
            let mut printed = String::new();
            lang_c::print::Printer::new(&mut printed).visit_statement(&node.node, &node.span);
            #[expect(clippy::unimplemented)]
            {
                unimplemented!("{printed}");
            }
        };
        if let [Self::Scope(scope)] = statements.as_mut_slice() {
            return Some(std::mem::take(scope));
        }
        Some(statements)
    }

    #[expect(clippy::unnecessary_wraps)]
    fn parse_scope_with_bootstrap(
        block: &Vec<Node<BlockItem>>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
        bootstrap: impl FnOnce(&mut Vec<Self>, &mut VecMap<String, Type>),
    ) -> Option<Vec<Self>> {
        let mut scope_variables = variables.clone();
        let mut scope = Vec::with_capacity(block.len());
        bootstrap(&mut scope, &mut scope_variables);
        for node in block {
            let Some(()) = Self::parse(node, &mut scope_variables, &mut scope, functions) else {
                let mut printed = String::new();
                lang_c::print::Printer::new(&mut printed).visit_block_item(&node.node, &node.span);
                #[expect(clippy::unimplemented)]
                {
                    unimplemented!("{printed}");
                }
            };
        }
        Some(scope)
    }

    fn parse_scope(
        block: &Vec<Node<BlockItem>>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Vec<Self>> {
        Self::parse_scope_with_bootstrap(block, variables, functions, |_, _| ())
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_expression_statement(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        match node {
            Node {
                node: Expression::BinaryOperator(x),
                ..
            } => match &**x {
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::Assign,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name,
                                    expr: Box::new(expr.constant_fold()),
                                }
                            }
                            VariableAssignment::Out { name, expr } => VariableAssignment::Out {
                                name,
                                expr: Box::new(expr.constant_fold()),
                            },
                        },
                    ));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignPlus,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    let (name, expr, out) =
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => (name, expr, false),
                            VariableAssignment::Out { name, expr } => (name, expr, true),
                        };

                    let expr = match *expr {
                        AnyExpression::F16(ExpressionF16::F16FromBits(_)) => {
                            return None;
                        }
                        AnyExpression::F16(expr) => AnyExpression::F16(ExpressionF16::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionF16::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::F32(ExpressionF32::F32FromBits(expr)) => AnyExpression::F32(
                            ExpressionF32::F32FromBits(Box::new(ExpressionU32::Add {
                                left: Box::new(ExpressionU32::F32ToBits(Box::new(if out {
                                    return None;
                                } else {
                                    ExpressionF32::Identifier(name.clone())
                                }))),
                                right: expr,
                            })),
                        ),
                        AnyExpression::F32(expr) => AnyExpression::F32(ExpressionF32::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionF32::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::F64(ExpressionF64::F64FromBits(expr)) => AnyExpression::F64(
                            ExpressionF64::F64FromBits(Box::new(ExpressionU64::Add {
                                left: Box::new(ExpressionU64::F64ToBits(Box::new(if out {
                                    ExpressionF64::Deref(name.clone())
                                } else {
                                    ExpressionF64::Identifier(name.clone())
                                }))),
                                right: expr,
                            })),
                        ),
                        AnyExpression::F64(expr) => AnyExpression::F64(ExpressionF64::Add {
                            left: Box::new(if out {
                                ExpressionF64::Deref(name.clone())
                            } else {
                                ExpressionF64::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::U32(expr) => AnyExpression::U32(ExpressionU32::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionU32::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::I32(expr) => AnyExpression::I32(ExpressionI32::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionI32::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::U64(expr) => AnyExpression::U64(ExpressionU64::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionU64::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::I64(expr) => AnyExpression::I64(ExpressionI64::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionI64::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::U128(expr) => AnyExpression::U128(ExpressionU128::Add {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionU128::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        _ => return None,
                    };

                    let expr = Box::new(expr.constant_fold());

                    statements.push(Self::VariableAssignment(if out {
                        VariableAssignment::Out { name, expr }
                    } else {
                        VariableAssignment::Normal { name, expr }
                    }));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignMinus,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name: name.clone(),
                                    expr: Box::new(
                                        match *expr {
                                            AnyExpression::F16(ExpressionF16::F16FromBits(_)) => {
                                                return None;
                                            }
                                            AnyExpression::F16(expr) => {
                                                AnyExpression::F16(ExpressionF16::Subtract {
                                                    left: Box::new(ExpressionF16::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::F32(ExpressionF32::F32FromBits(
                                                expr,
                                            )) => AnyExpression::F32(ExpressionF32::F32FromBits(
                                                Box::new(ExpressionU32::Subtract {
                                                    left: Box::new(ExpressionU32::F32ToBits(
                                                        Box::new(ExpressionF32::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F32(expr) => {
                                                AnyExpression::F32(ExpressionF32::Subtract {
                                                    left: Box::new(ExpressionF32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::F64(ExpressionF64::F64FromBits(
                                                expr,
                                            )) => AnyExpression::F64(ExpressionF64::F64FromBits(
                                                Box::new(ExpressionU64::Subtract {
                                                    left: Box::new(ExpressionU64::F64ToBits(
                                                        Box::new(ExpressionF64::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F64(expr) => {
                                                AnyExpression::F64(ExpressionF64::Subtract {
                                                    left: Box::new(ExpressionF64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U32(expr) => {
                                                AnyExpression::U32(ExpressionU32::Subtract {
                                                    left: Box::new(ExpressionU32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I32(expr) => {
                                                AnyExpression::I32(ExpressionI32::Subtract {
                                                    left: Box::new(ExpressionI32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U64(expr) => {
                                                AnyExpression::U64(ExpressionU64::Subtract {
                                                    left: Box::new(ExpressionU64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I64(expr) => {
                                                AnyExpression::I64(ExpressionI64::Subtract {
                                                    left: Box::new(ExpressionI64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U128(expr) => {
                                                AnyExpression::U128(ExpressionU128::Subtract {
                                                    left: Box::new(ExpressionU128::Identifier(
                                                        name,
                                                    )),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            _ => return None,
                                        }
                                        .constant_fold(),
                                    ),
                                }
                            }
                            VariableAssignment::Out { .. } => return None,
                        },
                    ));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignMultiply,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    let (name, expr, out) =
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => (name, expr, false),
                            VariableAssignment::Out { name, expr } => (name, expr, true),
                        };

                    let expr = match *expr {
                        AnyExpression::F16(ExpressionF16::F16FromBits(_))
                        | AnyExpression::F32(ExpressionF32::F32FromBits(_))
                        | AnyExpression::F64(ExpressionF64::F64FromBits(_)) => {
                            return None;
                        }
                        AnyExpression::F16(expr) => AnyExpression::F16(ExpressionF16::Multiply {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionF16::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::F32(expr) => AnyExpression::F32(ExpressionF32::Multiply {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionF32::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::F64(expr) => AnyExpression::F64(ExpressionF64::Multiply {
                            left: Box::new(if out {
                                ExpressionF64::Deref(name.clone())
                            } else {
                                ExpressionF64::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::U32(expr) => AnyExpression::U32(ExpressionU32::Multiply {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionU32::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::I32(expr) => AnyExpression::I32(ExpressionI32::Multiply {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionI32::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::U64(expr) => AnyExpression::U64(ExpressionU64::Multiply {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionU64::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::I64(expr) => AnyExpression::I64(ExpressionI64::Multiply {
                            left: Box::new(if out {
                                return None;
                            } else {
                                ExpressionI64::Identifier(name.clone())
                            }),
                            right: Box::new(expr),
                        }),
                        AnyExpression::U128(expr) => {
                            AnyExpression::U128(ExpressionU128::Multiply {
                                left: Box::new(if out {
                                    return None;
                                } else {
                                    ExpressionU128::Identifier(name.clone())
                                }),
                                right: Box::new(expr),
                            })
                        }
                        _ => return None,
                    };

                    let expr = Box::new(expr.constant_fold());

                    statements.push(Self::VariableAssignment(if out {
                        VariableAssignment::Out { name, expr }
                    } else {
                        VariableAssignment::Normal { name, expr }
                    }));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignBitwiseAnd,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name: name.clone(),
                                    expr: Box::new(
                                        match *expr {
                                            AnyExpression::F16(ExpressionF16::F16FromBits(
                                                expr,
                                            )) => AnyExpression::F16(ExpressionF16::F16FromBits(
                                                Box::new(ExpressionU16::BinaryAnd {
                                                    left: Box::new(ExpressionU16::F16ToBits(
                                                        Box::new(ExpressionF16::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F32(ExpressionF32::F32FromBits(
                                                expr,
                                            )) => AnyExpression::F32(ExpressionF32::F32FromBits(
                                                Box::new(ExpressionU32::BinaryAnd {
                                                    left: Box::new(ExpressionU32::F32ToBits(
                                                        Box::new(ExpressionF32::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F64(ExpressionF64::F64FromBits(
                                                expr,
                                            )) => AnyExpression::F64(ExpressionF64::F64FromBits(
                                                Box::new(ExpressionU64::BinaryAnd {
                                                    left: Box::new(ExpressionU64::F64ToBits(
                                                        Box::new(ExpressionF64::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::U32(expr) => {
                                                AnyExpression::U32(ExpressionU32::BinaryAnd {
                                                    left: Box::new(ExpressionU32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I32(expr) => {
                                                AnyExpression::I32(ExpressionI32::BinaryAnd {
                                                    left: Box::new(ExpressionI32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U64(expr) => {
                                                AnyExpression::U64(ExpressionU64::BinaryAnd {
                                                    left: Box::new(ExpressionU64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I64(expr) => {
                                                AnyExpression::I64(ExpressionI64::BinaryAnd {
                                                    left: Box::new(ExpressionI64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U128(expr) => {
                                                AnyExpression::U128(ExpressionU128::BinaryAnd {
                                                    left: Box::new(ExpressionU128::Identifier(
                                                        name,
                                                    )),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            _ => return None,
                                        }
                                        .constant_fold(),
                                    ),
                                }
                            }
                            VariableAssignment::Out { .. } => return None,
                        },
                    ));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignBitwiseOr,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name: name.clone(),
                                    expr: Box::new(
                                        match *expr {
                                            AnyExpression::F16(ExpressionF16::F16FromBits(
                                                expr,
                                            )) => AnyExpression::F16(ExpressionF16::F16FromBits(
                                                Box::new(ExpressionU16::BinaryOr {
                                                    left: Box::new(ExpressionU16::F16ToBits(
                                                        Box::new(ExpressionF16::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F32(ExpressionF32::F32FromBits(
                                                expr,
                                            )) => AnyExpression::F32(ExpressionF32::F32FromBits(
                                                Box::new(ExpressionU32::BinaryOr {
                                                    left: Box::new(ExpressionU32::F32ToBits(
                                                        Box::new(ExpressionF32::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F64(ExpressionF64::F64FromBits(
                                                expr,
                                            )) => AnyExpression::F64(ExpressionF64::F64FromBits(
                                                Box::new(ExpressionU64::BinaryOr {
                                                    left: Box::new(ExpressionU64::F64ToBits(
                                                        Box::new(ExpressionF64::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::U32(expr) => {
                                                AnyExpression::U32(ExpressionU32::BinaryOr {
                                                    left: Box::new(ExpressionU32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I32(expr) => {
                                                AnyExpression::I32(ExpressionI32::BinaryOr {
                                                    left: Box::new(ExpressionI32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U64(expr) => {
                                                AnyExpression::U64(ExpressionU64::BinaryOr {
                                                    left: Box::new(ExpressionU64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I64(expr) => {
                                                AnyExpression::I64(ExpressionI64::BinaryOr {
                                                    left: Box::new(ExpressionI64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            _ => return None,
                                        }
                                        .constant_fold(),
                                    ),
                                }
                            }
                            VariableAssignment::Out { .. } => return None,
                        },
                    ));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignBitwiseXor,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name: name.clone(),
                                    expr: Box::new(
                                        match *expr {
                                            AnyExpression::F16(ExpressionF16::F16FromBits(
                                                expr,
                                            )) => AnyExpression::F16(ExpressionF16::F16FromBits(
                                                Box::new(ExpressionU16::BinaryXor {
                                                    left: Box::new(ExpressionU16::F16ToBits(
                                                        Box::new(ExpressionF16::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F32(ExpressionF32::F32FromBits(
                                                expr,
                                            )) => AnyExpression::F32(ExpressionF32::F32FromBits(
                                                Box::new(ExpressionU32::BinaryXor {
                                                    left: Box::new(ExpressionU32::F32ToBits(
                                                        Box::new(ExpressionF32::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::F64(ExpressionF64::F64FromBits(
                                                expr,
                                            )) => AnyExpression::F64(ExpressionF64::F64FromBits(
                                                Box::new(ExpressionU64::BinaryXor {
                                                    left: Box::new(ExpressionU64::F64ToBits(
                                                        Box::new(ExpressionF64::Identifier(name)),
                                                    )),
                                                    right: expr,
                                                }),
                                            )),
                                            AnyExpression::U16(expr) => {
                                                AnyExpression::U16(ExpressionU16::BinaryXor {
                                                    left: Box::new(ExpressionU16::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U32(expr) => {
                                                AnyExpression::U32(ExpressionU32::BinaryXor {
                                                    left: Box::new(ExpressionU32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I32(expr) => {
                                                AnyExpression::I32(ExpressionI32::BinaryXor {
                                                    left: Box::new(ExpressionI32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U64(expr) => {
                                                AnyExpression::U64(ExpressionU64::BinaryXor {
                                                    left: Box::new(ExpressionU64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I64(expr) => {
                                                AnyExpression::I64(ExpressionI64::BinaryXor {
                                                    left: Box::new(ExpressionI64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            _ => return None,
                                        }
                                        .constant_fold(),
                                    ),
                                }
                            }
                            VariableAssignment::Out { .. } => return None,
                        },
                    ));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignShiftLeft,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name: name.clone(),
                                    expr: Box::new(
                                        match *expr {
                                            AnyExpression::U16(expr) => {
                                                AnyExpression::U16(ExpressionU16::ShiftLeft {
                                                    left: Box::new(ExpressionU16::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U32(expr) => {
                                                AnyExpression::U32(ExpressionU32::ShiftLeft {
                                                    left: Box::new(ExpressionU32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I32(expr) => {
                                                AnyExpression::I32(ExpressionI32::ShiftLeft {
                                                    left: Box::new(ExpressionI32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U64(expr) => {
                                                AnyExpression::U64(ExpressionU64::ShiftLeft {
                                                    left: Box::new(ExpressionU64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I64(expr) => {
                                                AnyExpression::I64(ExpressionI64::ShiftLeft {
                                                    left: Box::new(ExpressionI64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U128(expr) => {
                                                AnyExpression::U128(ExpressionU128::ShiftLeft {
                                                    left: Box::new(ExpressionU128::Identifier(
                                                        name,
                                                    )),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            _ => return None,
                                        }
                                        .constant_fold(),
                                    ),
                                }
                            }
                            VariableAssignment::Out { .. } => return None,
                        },
                    ));
                    Some(())
                }
                Node {
                    node:
                        BinaryOperatorExpression {
                            operator:
                                Node {
                                    node: BinaryOperator::AssignShiftRight,
                                    ..
                                },
                            lhs,
                            rhs,
                        },
                    ..
                } => {
                    statements.push(Self::VariableAssignment(
                        match VariableAssignment::parse(lhs, rhs, variables, functions)? {
                            VariableAssignment::Normal { name, expr } => {
                                VariableAssignment::Normal {
                                    name: name.clone(),
                                    expr: Box::new(
                                        match *expr {
                                            AnyExpression::U16(expr) => {
                                                AnyExpression::U16(ExpressionU16::ShiftRight {
                                                    left: Box::new(ExpressionU16::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U32(expr) => {
                                                AnyExpression::U32(ExpressionU32::ShiftRight {
                                                    left: Box::new(ExpressionU32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I32(expr) => {
                                                AnyExpression::I32(ExpressionI32::ShiftRight {
                                                    left: Box::new(ExpressionI32::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U64(expr) => {
                                                AnyExpression::U64(ExpressionU64::ShiftRight {
                                                    left: Box::new(ExpressionU64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::I64(expr) => {
                                                AnyExpression::I64(ExpressionI64::ShiftRight {
                                                    left: Box::new(ExpressionI64::Identifier(name)),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            AnyExpression::U128(expr) => {
                                                AnyExpression::U128(ExpressionU128::ShiftRight {
                                                    left: Box::new(ExpressionU128::Identifier(
                                                        name,
                                                    )),
                                                    right: Box::new(expr),
                                                })
                                            }
                                            _ => return None,
                                        }
                                        .constant_fold(),
                                    ),
                                }
                            }
                            VariableAssignment::Out { .. } => return None,
                        },
                    ));
                    Some(())
                }
                _ => None,
            },
            Node {
                node: Expression::UnaryOperator(x),
                ..
            } => match &**x {
                Node {
                    node:
                        UnaryOperatorExpression {
                            operator:
                                Node {
                                    node: UnaryOperator::PostDecrement,
                                    ..
                                },
                            operand,
                        },
                    ..
                } => match AnyExpression::parse(operand, variables, functions)? {
                    AnyExpression::I32(ExpressionI32::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::I32(ExpressionI32::Subtract {
                                    left: Box::new(ExpressionI32::Identifier(x)),
                                    right: Box::new(ExpressionI32::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    AnyExpression::U64(ExpressionU64::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::U64(ExpressionU64::Subtract {
                                    left: Box::new(ExpressionU64::Identifier(x)),
                                    right: Box::new(ExpressionU64::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    AnyExpression::U64(ExpressionU64::F64ToBits(x)) => match *x {
                        ExpressionF64::Identifier(x) => {
                            statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                                name: x.clone(),
                                expr: Box::new(
                                    AnyExpression::F64(ExpressionF64::F64FromBits(Box::new(
                                        ExpressionU64::Subtract {
                                            left: Box::new(ExpressionU64::F64ToBits(Box::new(
                                                ExpressionF64::Identifier(x),
                                            ))),
                                            right: Box::new(ExpressionU64::Constant(1)),
                                        },
                                    )))
                                    .constant_fold(),
                                ),
                            }));
                            Some(())
                        }
                        _ => None,
                    },
                    AnyExpression::I64(ExpressionI64::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::I64(ExpressionI64::Subtract {
                                    left: Box::new(ExpressionI64::Identifier(x)),
                                    right: Box::new(ExpressionI64::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    _ => None,
                },
                Node {
                    node:
                        UnaryOperatorExpression {
                            operator:
                                Node {
                                    node: UnaryOperator::PostIncrement,
                                    ..
                                },
                            operand,
                        },
                    ..
                } => match AnyExpression::parse(operand, variables, functions)? {
                    AnyExpression::I32(ExpressionI32::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::I32(ExpressionI32::Add {
                                    left: Box::new(ExpressionI32::Identifier(x)),
                                    right: Box::new(ExpressionI32::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    AnyExpression::U32(ExpressionU32::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::U32(ExpressionU32::Add {
                                    left: Box::new(ExpressionU32::Identifier(x)),
                                    right: Box::new(ExpressionU32::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    AnyExpression::U64(ExpressionU64::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::U64(ExpressionU64::Add {
                                    left: Box::new(ExpressionU64::Identifier(x)),
                                    right: Box::new(ExpressionU64::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    AnyExpression::U64(ExpressionU64::F64ToBits(x)) => match *x {
                        ExpressionF64::Identifier(x) => {
                            statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                                name: x.clone(),
                                expr: Box::new(
                                    AnyExpression::F64(ExpressionF64::F64FromBits(Box::new(
                                        ExpressionU64::Add {
                                            left: Box::new(ExpressionU64::F64ToBits(Box::new(
                                                ExpressionF64::Identifier(x),
                                            ))),
                                            right: Box::new(ExpressionU64::Constant(1)),
                                        },
                                    )))
                                    .constant_fold(),
                                ),
                            }));
                            Some(())
                        }
                        _ => None,
                    },
                    AnyExpression::I64(ExpressionI64::Identifier(x)) => {
                        statements.push(Self::VariableAssignment(VariableAssignment::Normal {
                            name: x.clone(),
                            expr: Box::new(
                                AnyExpression::I64(ExpressionI64::Add {
                                    left: Box::new(ExpressionI64::Identifier(x)),
                                    right: Box::new(ExpressionI64::Constant(1)),
                                })
                                .constant_fold(),
                            ),
                        }));
                        Some(())
                    }
                    _ => None,
                },
                _ => None,
            },
            Node {
                node: Expression::Comma(xs),
                ..
            } => {
                for x in &**xs {
                    Self::parse_expression_statement(x, variables, statements, functions)?;
                }
                Some(())
            }
            Node {
                node: Expression::Call(x),
                ..
            } => {
                let Node {
                    node: CallExpression { callee, .. },
                    ..
                } = &**x;
                let Node {
                    node: Expression::Identifier(identifier),
                    ..
                } = &**callee
                else {
                    return None;
                };
                let Node {
                    node: Identifier { name },
                    ..
                } = &**identifier;
                if Self::parse_printf(x, variables, statements, functions).is_some() {
                    return Some(());
                }
                if Self::parse_exit(x, variables, statements, functions).is_some() {
                    return Some(());
                }
                if let Some(Function::Unit { .. }) = functions.get(name) {
                    match ExpressionUnit::parse(node, variables, functions)? {
                        ExpressionUnit::FunctionCall { name, arguments } => {
                            statements.push(Self::FunctionCall {
                                name,
                                arguments: arguments
                                    .into_iter()
                                    .map(AnyExpression::constant_fold)
                                    .collect(),
                            });
                            Some(())
                        }
                        ExpressionUnit::Unit => None,
                    }
                } else {
                    match AnyExpression::parse_call(x, variables, functions)? {
                        AnyExpression::F16(ExpressionF16::FunctionCall { name, arguments })
                        | AnyExpression::F32(ExpressionF32::FunctionCall { name, arguments })
                        | AnyExpression::F64(ExpressionF64::FunctionCall { name, arguments })
                        | AnyExpression::U16(ExpressionU16::FunctionCall { name, arguments })
                        | AnyExpression::U32(ExpressionU32::FunctionCall { name, arguments })
                        | AnyExpression::I32(ExpressionI32::FunctionCall { name, arguments })
                        | AnyExpression::U64(ExpressionU64::FunctionCall { name, arguments })
                        | AnyExpression::I64(ExpressionI64::FunctionCall { name, arguments })
                        | AnyExpression::FloatingException(
                            ExpressionFloatingException::FunctionCall { name, arguments },
                        ) => {
                            statements.push(Self::FunctionCall {
                                name,
                                arguments: arguments
                                    .into_iter()
                                    .map(AnyExpression::constant_fold)
                                    .collect(),
                            });
                            Some(())
                        }
                        AnyExpression::I32(ExpressionI32::Constant(0)) => Some(()),
                        _ => None,
                    }
                }
            }
            _ => None,
        }
    }

    fn parse_if(
        node: &Node<IfStatement>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node:
                IfStatement {
                    condition,
                    then_statement,
                    else_statement,
                },
            ..
        } = node;

        let condition = ExpressionBool::parse(condition, variables, functions)?.constant_fold();

        let then = Self::parse_statement_as_scope(then_statement, variables, functions)?;

        #[expect(clippy::option_if_let_else)]
        let r#else = match else_statement {
            Some(else_statement) => {
                Self::parse_statement_as_scope(else_statement, variables, functions)
            }
            None => None,
        };

        if let ExpressionBool::Constant(condition) = condition {
            if condition {
                statements.push(Self::Scope(then));
            } else if let Some(r#else) = r#else {
                statements.push(Self::Scope(r#else));
            }
        } else {
            statements.push(Self::If {
                condition: Box::new(condition),
                then,
                r#else,
            });
        }

        Some(())
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_switch(
        node: &Node<SwitchStatement>,
        variables: &mut VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node:
                SwitchStatement {
                    expression,
                    statement,
                },
            ..
        } = node;

        let expression = ExpressionI32::parse(expression, variables, functions)?.constant_fold();

        let Node {
            node: Statement::Compound(blocks),
            ..
        } = &**statement
        else {
            return None;
        };

        let mut cases = VecMap::new();
        let mut case = None;
        let mut branch = Vec::new();

        'next: for block in blocks {
            let Node {
                node: BlockItem::Statement(statement),
                ..
            } = block
            else {
                return None;
            };

            'retry: loop {
                if let Some(case_) = case {
                    if let Node {
                        node: Statement::Break,
                        ..
                    } = statement
                    {
                        cases.insert(case_, std::mem::take(&mut branch));
                        case = None;
                        continue 'next;
                    } else if let Some(Self::Return(_)) = branch.last() {
                        cases.insert(case_, std::mem::take(&mut branch));
                        case = None;
                        continue 'retry;
                    }

                    Self::parse_statement(statement, variables, &mut branch, functions)?;
                    continue 'next;
                }

                if !branch.is_empty() {
                    return None;
                }

                let (expr, statement) = match statement {
                    Node {
                        node:
                            Statement::Labeled(Node {
                                node:
                                    LabeledStatement {
                                        label:
                                            Node {
                                                node: Label::Case(expr),
                                                ..
                                            },
                                        statement,
                                    },
                                ..
                            }),
                        ..
                    } => (Some(expr), statement),
                    Node {
                        node:
                            Statement::Labeled(Node {
                                node:
                                    LabeledStatement {
                                        label:
                                            Node {
                                                node: Label::Default,
                                                ..
                                            },
                                        statement,
                                    },
                                ..
                            }),
                        ..
                    } => (None, statement),
                    _ => return None,
                };

                let value = match expr {
                    None => None,
                    Some(expr) => {
                        let expr = ExpressionI32::parse(expr, variables, functions)?;
                        let ExpressionI32::Constant(value) = expr else {
                            return None;
                        };
                        Some(value)
                    }
                };

                case = Some(value);

                Self::parse_statement(statement, variables, &mut branch, functions)?;

                continue 'next;
            }
        }

        if let Some(case) = case {
            cases.insert(case, std::mem::take(&mut branch));
        }

        if !branch.is_empty() {
            return None;
        }

        if let ExpressionI32::Constant(value) = expression {
            if let Some(branch) = cases.remove(&Some(value)) {
                statements.push(Self::Scope(branch));
            } else if let Some(branch) = cases.remove(&None) {
                statements.push(Self::Scope(branch));
            }
            return Some(());
        }

        statements.push(Self::MatchI32 {
            expression: Box::new(expression),
            cases,
        });

        Some(())
    }

    fn parse_for_loop(
        node: &Node<ForStatement>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node:
                ForStatement {
                    initializer,
                    condition,
                    step,
                    statement,
                },
            ..
        } = node;

        let mut scope = Vec::new();
        let mut variables_scope = variables.clone();

        match &initializer.node {
            ForInitializer::Empty => (),
            ForInitializer::Declaration(x) => {
                VariableDeclaration::parse(x, &mut variables_scope, &mut scope, functions)?;
            }
            ForInitializer::Expression(x) => {
                Self::parse_expression_statement(x, &variables_scope, &mut scope, functions)?;
            }
            ForInitializer::StaticAssert(_) => return None,
        }

        let Some(condition) = condition else {
            return None;
        };

        let condition = ExpressionBool::parse(condition, &variables_scope, functions)?;

        let mut loop_scope = Vec::new();
        loop_scope.push(Self::If {
            condition: Box::new(ExpressionBool::Not(Box::new(condition)).constant_fold()),
            then: vec![Self::Break],
            r#else: None,
        });

        let mut loop_variables = variables_scope.clone();
        Self::parse_statement(statement, &mut loop_variables, &mut loop_scope, functions)?;

        // TODO: this only works as long as continue isn't supported
        if let Some(step) = step {
            Self::parse_expression_statement(step, &loop_variables, &mut loop_scope, functions)?;
        }

        scope.push(Self::Loop(loop_scope));

        statements.push(Self::Scope(scope));

        Some(())
    }

    fn parse_while_loop(
        node: &Node<WhileStatement>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node:
                WhileStatement {
                    expression,
                    statement,
                },
            ..
        } = node;

        let condition = ExpressionBool::parse(expression, variables, functions)?;

        let mut body = Self::parse_statement_as_scope(statement, variables, functions)?;
        body.insert(
            0,
            Self::If {
                condition: Box::new(ExpressionBool::Not(Box::new(condition)).constant_fold()),
                then: vec![Self::Break],
                r#else: None,
            },
        );

        statements.push(Self::Loop(body));

        Some(())
    }

    fn parse_do_while_loop(
        node: &Node<DoWhileStatement>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node:
                DoWhileStatement {
                    statement,
                    expression,
                },
            ..
        } = node;

        let mut body = Self::parse_statement_as_scope(statement, variables, functions)?;

        let condition = ExpressionBool::parse(expression, variables, functions)?;
        body.push(Self::If {
            condition: Box::new(ExpressionBool::Not(Box::new(condition)).constant_fold()),
            then: vec![Self::Break],
            r#else: None,
        });

        statements.push(Self::Loop(body));

        Some(())
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_printf(
        node: &Node<CallExpression>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node: CallExpression { callee, arguments },
            ..
        } = node;
        let Node {
            node: Expression::Identifier(callee),
            ..
        } = &**callee
        else {
            return None;
        };
        let Node {
            node: Identifier { name: callee },
            ..
        } = &**callee;

        if callee != "printf" {
            return None;
        }

        let [msg, args @ ..] = arguments.as_slice() else {
            return None;
        };
        let Node {
            node: Expression::StringLiteral(msg),
            ..
        } = msg
        else {
            return None;
        };
        let Node { node: msg, .. } = &**msg;

        let mut format = Vec::new();
        for m in msg {
            let mut m = m.trim_matches('"');
            'next: while let Some((a, b)) = m.split_once('%') {
                if !a.is_empty() {
                    format.push(String::from(a));
                }
                if let Some(c) = b.strip_prefix("%") {
                    format.push(String::from("%%"));
                    m = c;
                    continue;
                }
                #[expect(clippy::option_if_let_else)]
                let (c, d) = match b.strip_prefix([
                    '-', '+', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '#', '.', '*',
                ]) {
                    None => ("", b),
                    Some(d) => (&b[..b.len() - d.len()], d),
                };
                for specifier in [
                    "p", "lc", "c", "ls", "s", "hhd", "hd", "d", "ld", "lld", "jd", "zd", "td",
                    "hhi", "hi", "i", "li", "lli", "ji", "zi", "ti", "hhu", "hu", "u", "lu", "llu",
                    "ju", "zu", "tu", "hhx", "hx", "x", "lx", "llx", "jx", "zx", "tx", "hhX", "hX",
                    "X", "lX", "llX", "jX", "zX", "tX", "hhb", "hb", "b", "lb", "llb", "jb", "zb",
                    "tb", "hho", "ho", "o", "lo", "llo", "jo", "zo", "to", "f", "lf", "Lf", "Hf",
                    "Df", "DDf", "F", "lF", "LF", "HF", "DF", "DDF", "e", "le", "Le", "He", "De",
                    "DDe", "E", "lE", "LE", "HE", "DE", "DDE", "g", "lg", "Lg", "Hg", "Dg", "DDg",
                    "G", "lG", "LG", "HG", "DG", "DDG", "a", "la", "La", "Ha", "Da", "DDa", "A",
                    "lA", "LA", "HA", "DA", "DDA",
                ] {
                    if let Some(e) = d.strip_prefix(specifier) {
                        format.push(format!("%{c}{specifier}"));
                        m = e;
                        continue 'next;
                    }
                }
                if let Some(e) = d.strip_prefix("w") {
                    if let Some(f) =
                        e.strip_prefix(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'])
                    {
                        format.push(format!("%{c}w{}", &e[..e.len() - f.len()]));
                        m = f;
                        continue 'next;
                    }
                }
                if let Some(e) = d.strip_prefix("wf") {
                    if let Some(f) =
                        e.strip_prefix(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'])
                    {
                        format.push(format!("%{c}w{}", &e[..e.len() - f.len()]));
                        m = f;
                        continue 'next;
                    }
                }
                if d.strip_prefix("n").is_some() {
                    return None;
                }
                return None;
            }
            if !m.is_empty() {
                format.push(String::from(m));
            }
        }

        let arguments = args
            .iter()
            .map(|arg| AnyExpression::parse(arg, variables, functions))
            .collect::<Option<Vec<_>>>()?
            .into_iter()
            .map(AnyExpression::constant_fold)
            .collect();

        statements.push(Self::Print { format, arguments });

        Some(())
    }

    fn parse_exit(
        node: &Node<CallExpression>,
        variables: &VecMap<String, Type>,
        statements: &mut Vec<Self>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        let Node {
            node: CallExpression { callee, arguments },
            ..
        } = node;
        let Node {
            node: Expression::Identifier(callee),
            ..
        } = &**callee
        else {
            return None;
        };
        let Node {
            node: Identifier { name: callee },
            ..
        } = &**callee;

        if callee != "exit" {
            return None;
        }

        let [arg] = arguments.as_slice() else {
            return None;
        };

        let AnyExpression::I32(ExpressionI32::Constant(1)) =
            AnyExpression::parse(arg, variables, functions)?
        else {
            return None;
        };

        statements.push(Self::Panic);

        Some(())
    }
}

#[derive(Clone)]
pub struct VariableDeclaration {
    pub name: String,
    pub ty: Type,
}

#[derive(Clone)]
pub enum VariableAssignment {
    Normal {
        name: String,
        expr: Box<AnyExpression>,
    },
    Out {
        name: String,
        expr: Box<AnyExpression>,
    },
}

impl VariableAssignment {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        #[expect(clippy::too_many_lines)] // FIXME
        fn parse_inner(
            name: &str,
            ty: &Type,
            rhs: &Node<Expression>,
            variables: &VecMap<String, Type>,
            functions: &VecMap<String, Function>,
        ) -> Option<VariableAssignment> {
            match ty {
                Type::Bool => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::Bool(ExpressionBool::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::F16 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F16(ExpressionF16::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::F32 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F32(ExpressionF32::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::F64 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F64(ExpressionF64::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::U16 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::U16(ExpressionU16::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::U32 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::U32(ExpressionU32::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::I32 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::I32(ExpressionI32::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::U64 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::U64(ExpressionU64::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::I64 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::I64(ExpressionI64::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::U128 => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::U128(ExpressionU128::parse(
                        rhs, variables, functions,
                    )?)),
                }),
                Type::ArrayU16 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableU16(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableU16(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayU32 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableU32(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableU32(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayI32 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableI32(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableI32(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayU64 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableU64(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableU64(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayU128 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableU128(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableU128(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayF16 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableF16(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableF16(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayF32 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableF32(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableF32(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::ArrayF64 { shape } => {
                    match AnyExpression::parse(rhs, variables, functions)? {
                        AnyExpression::TableF64(table)
                            if table.shape().is_compatible(shape.as_ref()) =>
                        {
                            Some(VariableAssignment::Normal {
                                name: String::from(name),
                                expr: Box::new(AnyExpression::TableF64(table)),
                            })
                        }
                        _ => None,
                    }
                }
                Type::FloatingException => Some(VariableAssignment::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::FloatingException(
                        ExpressionFloatingException::parse(rhs, variables, functions)?,
                    )),
                }),
                Type::Out(_) => None,
            }
        }

        if let Node {
            node: Expression::Member(lhs),
            ..
        } = lhs
        {
            return Self::parse_float_from_bits(lhs, rhs, variables, functions);
        }

        let (identifier, out) = match lhs {
            Node {
                node: Expression::UnaryOperator(unop),
                ..
            } => match &**unop {
                Node {
                    node:
                        UnaryOperatorExpression {
                            operator:
                                Node {
                                    node: UnaryOperator::Indirection,
                                    ..
                                },
                            operand,
                        },
                    ..
                } => match &**operand {
                    Node {
                        node: Expression::Identifier(identifier),
                        ..
                    } => (identifier, true),
                    _ => return None,
                },
                _ => return None,
            },
            Node {
                node: Expression::Identifier(identifier),
                ..
            } => (identifier, false),
            _ => return None,
        };
        let Node {
            node: Identifier { name },
            ..
        } = &**identifier;

        match (variables.get(name)?, out) {
            (Type::Out(ty), true) => match parse_inner(name, ty, rhs, variables, functions)? {
                Self::Normal { name, expr } => Some(Self::Out { name, expr }),
                Self::Out { .. } => None,
            },
            // special-case for signgam in lgamma, which we transform into an
            // explicit parameter
            (Type::Out(ty), false) if matches!(**ty, Type::I32) && name == "signgam" => {
                match parse_inner(name, ty, rhs, variables, functions)? {
                    Self::Normal { name, expr } => Some(Self::Out { name, expr }),
                    Self::Out { .. } => None,
                }
            }
            (Type::Out(_), false) | (_, true) => None,
            (ty, false) => match parse_inner(name, ty, rhs, variables, functions)? {
                Self::Normal { name, expr } => Some(Self::Normal { name, expr }),
                Self::Out { .. } => None,
            },
        }
    }

    fn parse_float_from_bits(
        lhs: &Node<MemberExpression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let Node {
            node:
                MemberExpression {
                    operator:
                        Node {
                            node: MemberOperator::Direct,
                            ..
                        },
                    expression,
                    identifier:
                        Node {
                            node: Identifier { name: fieldname },
                            ..
                        },
                },
            ..
        } = lhs
        else {
            return None;
        };
        let Node {
            node: Expression::Identifier(identifier),
            ..
        } = &**expression
        else {
            return None;
        };
        let Node {
            node: Identifier { name },
            ..
        } = &**identifier;
        match (variables.get(name)?, fieldname.as_str()) {
            (Type::F16, "f") => {
                let expr = ExpressionF16::parse(rhs, variables, functions)?;

                Some(Self::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F16(expr)),
                })
            }
            (Type::F16, "u") => {
                let expr = ExpressionU16::parse(rhs, variables, functions)?;

                Some(Self::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F16(ExpressionF16::F16FromBits(Box::new(
                        expr,
                    )))),
                })
            }
            (Type::F32, "f") => {
                let expr = ExpressionF32::parse(rhs, variables, functions)?;

                Some(Self::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F32(expr)),
                })
            }
            (Type::F32, "u") => {
                let expr = ExpressionU32::parse(rhs, variables, functions)?;

                Some(Self::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F32(ExpressionF32::F32FromBits(Box::new(
                        expr,
                    )))),
                })
            }
            (Type::F64, "f") => {
                let expr = ExpressionF64::parse(rhs, variables, functions)?;

                Some(Self::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F64(expr)),
                })
            }
            (Type::F64, "u") => {
                let expr = ExpressionU64::parse(rhs, variables, functions)?;

                Some(Self::Normal {
                    name: String::from(name),
                    expr: Box::new(AnyExpression::F64(ExpressionF64::F64FromBits(Box::new(
                        expr,
                    )))),
                })
            }
            _ => None,
        }
    }
}

#[derive(Clone)]
pub enum AnyExpression {
    Bool(ExpressionBool),
    F16(ExpressionF16),
    F32(ExpressionF32),
    F64(ExpressionF64),
    U16(ExpressionU16),
    U32(ExpressionU32),
    I32(ExpressionI32),
    U64(ExpressionU64),
    I64(ExpressionI64),
    U128(ExpressionU128),
    TableU16(ExpressionTableU16),
    TableU32(ExpressionTableU32),
    TableI32(ExpressionTableI32),
    TableU64(ExpressionTableU64),
    TableU128(ExpressionTableU128),
    TableF16(ExpressionTableF16),
    TableF32(ExpressionTableF32),
    TableF64(ExpressionTableF64),
    FloatingException(ExpressionFloatingException),
}

impl TypedExpression for AnyExpression {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match &node.node {
            Expression::Constant(constant) => Self::parse_constant(constant),
            Expression::Identifier(identifier) => Self::parse_identifier(identifier, variables),
            Expression::Conditional(conditional) => {
                Self::parse_conditional(conditional, variables, functions)
            }
            Expression::BinaryOperator(operator) => {
                let Node {
                    node: BinaryOperatorExpression { operator, lhs, rhs },
                    ..
                } = &**operator;

                match operator {
                    Node {
                        node: BinaryOperator::BitwiseAnd,
                        ..
                    } => Self::parse_binary_and(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::BitwiseOr,
                        ..
                    } => Self::parse_binary_or(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::BitwiseXor,
                        ..
                    } => Self::parse_binary_xor(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::ShiftLeft,
                        ..
                    } => Self::parse_shift_left(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::ShiftRight,
                        ..
                    } => Self::parse_shift_right(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Divide,
                        ..
                    } => Self::parse_divide(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Multiply,
                        ..
                    } => Self::parse_multiply(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Index,
                        ..
                    } => Self::parse_index(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Minus,
                        ..
                    } => Self::parse_minus(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Plus,
                        ..
                    } => Self::parse_plus(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Modulo,
                        ..
                    } => Self::parse_modulo(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::LogicalAnd,
                        ..
                    } => Self::parse_logical_and(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::LogicalOr,
                        ..
                    } => Self::parse_logical_or(lhs, rhs, variables, functions),
                    Node {
                        node: BinaryOperator::Greater,
                        ..
                    } => Some(Self::Bool(ExpressionBool::Greater(Comparison::parse(
                        lhs, rhs, variables, functions,
                    )?))),
                    Node {
                        node: BinaryOperator::GreaterOrEqual,
                        ..
                    } => Some(Self::Bool(ExpressionBool::GreaterOrEqual(
                        Comparison::parse(lhs, rhs, variables, functions)?,
                    ))),
                    Node {
                        node: BinaryOperator::Less,
                        ..
                    } => Some(Self::Bool(ExpressionBool::Less(Comparison::parse(
                        lhs, rhs, variables, functions,
                    )?))),
                    Node {
                        node: BinaryOperator::LessOrEqual,
                        ..
                    } => Some(Self::Bool(ExpressionBool::LessOrEqual(Comparison::parse(
                        lhs, rhs, variables, functions,
                    )?))),
                    Node {
                        node: BinaryOperator::Equals,
                        ..
                    } => Some(Self::Bool(ExpressionBool::Equals(Comparison::parse(
                        lhs, rhs, variables, functions,
                    )?))),
                    Node {
                        node: BinaryOperator::NotEquals,
                        ..
                    } => Some(Self::Bool(ExpressionBool::NotEqual(Comparison::parse(
                        lhs, rhs, variables, functions,
                    )?))),
                    _ => None,
                }
            }
            Expression::UnaryOperator(operator) => {
                let Node {
                    node: UnaryOperatorExpression { operator, operand },
                    ..
                } = &**operator;

                match operator {
                    Node {
                        node: UnaryOperator::Minus,
                        ..
                    } => Self::parse_unary_minus(operand, variables, functions),
                    Node {
                        node: UnaryOperator::Plus,
                        ..
                    } => Self::parse_unary_plus(operand, variables, functions),
                    Node {
                        node: UnaryOperator::Negate,
                        ..
                    } => Self::parse_unary_not(operand, variables, functions),
                    Node {
                        node: UnaryOperator::Complement,
                        ..
                    } => Self::parse_unary_complement(operand, variables, functions),
                    Node {
                        node: UnaryOperator::PreDecrement,
                        ..
                    } => Self::parse_pre_decrement(operand, variables, functions),
                    Node {
                        node: UnaryOperator::Indirection,
                        ..
                    } => Self::parse_indirection(operand, variables),
                    Node {
                        node: UnaryOperator::PostIncrement,
                        ..
                    } => Self::parse_post_increment(operand, variables, functions),
                    Node {
                        node: UnaryOperator::PostDecrement,
                        ..
                    } => Self::parse_post_decrement(operand, variables, functions),
                    _ => None,
                }
            }
            Expression::Member(member) => {
                Self::parse_f16_32_64_to_bits(member, variables, functions)
            }
            Expression::Call(call) => Self::parse_call(call, variables, functions),
            Expression::Cast(cast) => Self::parse_cast(cast, variables, functions),
            Expression::SizeOfVal(sizeof) => Self::parse_size_of_val(sizeof, variables, functions),
            _ => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Bool(expr) => Self::Bool(expr.constant_fold()),
            Self::F16(expr) => Self::F16(expr.constant_fold()),
            Self::F32(expr) => Self::F32(expr.constant_fold()),
            Self::F64(expr) => Self::F64(expr.constant_fold()),
            Self::U16(expr) => Self::U16(expr.constant_fold()),
            Self::U32(expr) => Self::U32(expr.constant_fold()),
            Self::I32(expr) => Self::I32(expr.constant_fold()),
            Self::U64(expr) => Self::U64(expr.constant_fold()),
            Self::I64(expr) => Self::I64(expr.constant_fold()),
            Self::U128(expr) => Self::U128(expr.constant_fold()),
            Self::TableF16(expr) => Self::TableF16(expr.constant_fold()),
            Self::TableF32(expr) => Self::TableF32(expr.constant_fold()),
            Self::TableF64(expr) => Self::TableF64(expr.constant_fold()),
            Self::TableU16(expr) => Self::TableU16(expr.constant_fold()),
            Self::TableU32(expr) => Self::TableU32(expr.constant_fold()),
            Self::TableI32(expr) => Self::TableI32(expr.constant_fold()),
            Self::TableU64(expr) => Self::TableU64(expr.constant_fold()),
            Self::TableU128(expr) => Self::TableU128(expr.constant_fold()),
            Self::FloatingException(expr) => Self::FloatingException(expr.constant_fold()),
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_any_expression(self)
    }

    fn declare_variable(_name: String) -> Option<VariableDeclaration> {
        None
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        match self {
            Self::Bool(expr) => expr.declare_variable_like(name),
            Self::F16(expr) => expr.declare_variable_like(name),
            Self::F32(expr) => expr.declare_variable_like(name),
            Self::F64(expr) => expr.declare_variable_like(name),
            Self::U16(expr) => expr.declare_variable_like(name),
            Self::U32(expr) => expr.declare_variable_like(name),
            Self::I32(expr) => expr.declare_variable_like(name),
            Self::U64(expr) => expr.declare_variable_like(name),
            Self::I64(expr) => expr.declare_variable_like(name),
            Self::U128(expr) => expr.declare_variable_like(name),
            Self::TableF16(expr) => expr.declare_variable_like(name),
            Self::TableF32(expr) => expr.declare_variable_like(name),
            Self::TableF64(expr) => expr.declare_variable_like(name),
            Self::TableU16(expr) => expr.declare_variable_like(name),
            Self::TableU32(expr) => expr.declare_variable_like(name),
            Self::TableI32(expr) => expr.declare_variable_like(name),
            Self::TableU64(expr) => expr.declare_variable_like(name),
            Self::TableU128(expr) => expr.declare_variable_like(name),
            Self::FloatingException(expr) => expr.declare_variable_like(name),
        }
    }

    #[expect(clippy::unimplemented)]
    fn identifier(_name: String) -> Self {
        unimplemented!("untyped variable")
    }

    fn identifier_like(&self, name: String) -> Self {
        match self {
            Self::Bool(expr) => expr.identifier_like(name).into(),
            Self::F16(expr) => expr.identifier_like(name).into(),
            Self::F32(expr) => expr.identifier_like(name).into(),
            Self::F64(expr) => expr.identifier_like(name).into(),
            Self::U16(expr) => expr.identifier_like(name).into(),
            Self::U32(expr) => expr.identifier_like(name).into(),
            Self::I32(expr) => expr.identifier_like(name).into(),
            Self::U64(expr) => expr.identifier_like(name).into(),
            Self::I64(expr) => expr.identifier_like(name).into(),
            Self::U128(expr) => expr.identifier_like(name).into(),
            Self::TableF16(expr) => expr.identifier_like(name).into(),
            Self::TableF32(expr) => expr.identifier_like(name).into(),
            Self::TableF64(expr) => expr.identifier_like(name).into(),
            Self::TableU16(expr) => expr.identifier_like(name).into(),
            Self::TableU32(expr) => expr.identifier_like(name).into(),
            Self::TableI32(expr) => expr.identifier_like(name).into(),
            Self::TableU64(expr) => expr.identifier_like(name).into(),
            Self::TableU128(expr) => expr.identifier_like(name).into(),
            Self::FloatingException(expr) => expr.identifier_like(name).into(),
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Bool(expr) => expr.purity(),
            Self::F16(expr) => expr.purity(),
            Self::F32(expr) => expr.purity(),
            Self::F64(expr) => expr.purity(),
            Self::U16(expr) => expr.purity(),
            Self::U32(expr) => expr.purity(),
            Self::I32(expr) => expr.purity(),
            Self::U64(expr) => expr.purity(),
            Self::I64(expr) => expr.purity(),
            Self::U128(expr) => expr.purity(),
            Self::TableF16(expr) => expr.purity(),
            Self::TableF32(expr) => expr.purity(),
            Self::TableF64(expr) => expr.purity(),
            Self::TableU16(expr) => expr.purity(),
            Self::TableU32(expr) => expr.purity(),
            Self::TableI32(expr) => expr.purity(),
            Self::TableU64(expr) => expr.purity(),
            Self::TableU128(expr) => expr.purity(),
            Self::FloatingException(expr) => expr.purity(),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Bool(expr) => expr.variables(set),
            Self::F16(expr) => expr.variables(set),
            Self::F32(expr) => expr.variables(set),
            Self::F64(expr) => expr.variables(set),
            Self::U16(expr) => expr.variables(set),
            Self::U32(expr) => expr.variables(set),
            Self::I32(expr) => expr.variables(set),
            Self::U64(expr) => expr.variables(set),
            Self::I64(expr) => expr.variables(set),
            Self::U128(expr) => expr.variables(set),
            Self::TableF16(expr) => expr.variables(set),
            Self::TableF32(expr) => expr.variables(set),
            Self::TableF64(expr) => expr.variables(set),
            Self::TableU16(expr) => expr.variables(set),
            Self::TableU32(expr) => expr.variables(set),
            Self::TableI32(expr) => expr.variables(set),
            Self::TableU64(expr) => expr.variables(set),
            Self::TableU128(expr) => expr.variables(set),
            Self::FloatingException(expr) => expr.variables(set),
        }
    }
}

impl AnyExpression {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_constant(node: &Node<Constant>) -> Option<Self> {
        // adapted from https://github.com/rust-lang/compiler-builtins/blob/9eed6826fa6f47b2d4d21b4bf7fb2e91b83dbe7f/libm/src/math/support/hex_float.rs#L7-L31
        // TODO: replace with https://github.com/rust-lang/rust/issues/160626
        fn parse_hexf16(s: &str) -> Option<f16> {
            #[expect(clippy::option_if_let_else)]
            match libm::support::hex_float::parse_hex_exact(s, 16, 10) {
                #[expect(clippy::cast_possible_truncation)]
                Ok(bits) => Some(f16::from_bits(bits as u16)),
                Err(_) => None,
            }
        }
        fn parse_hexf32(s: &str) -> Option<f32> {
            match libm::support::hex_float::parse_any(s, 32, 23, libm::support::Round::Nearest) {
                #[expect(clippy::cast_possible_truncation)]
                Ok((bits, libm::support::Status::OK)) => Some(f32::from_bits(bits as u32)),
                Ok((bits, status)) if status.inexact() => {
                    #[expect(clippy::cast_possible_truncation)]
                    let value = f32::from_bits(bits as u32);
                    eprintln!(
                        "warning: {s} is too precise for f32, rounded to {value:x}",
                        value = libm::support::Hexf(value)
                    );
                    Some(value)
                }
                Ok(_) | Err(_) => None,
            }
        }
        const fn parse_hexf64(s: &str) -> Option<f64> {
            match libm::support::hex_float::parse_hex_exact(s, 64, 52) {
                #[expect(clippy::cast_possible_truncation)]
                Ok(bits) => Some(f64::from_bits(bits as u64)),
                Err(_) => None,
            }
        }

        match node {
            Node {
                node:
                    Constant::Float(Float {
                        base,
                        suffix:
                            FloatSuffix {
                                format:
                                    FloatFormat::TS18661Format(TS18661FloatType {
                                        format: TS18661FloatFormat::BinaryInterchange,
                                        width: 16,
                                    }),
                                imaginary: false,
                            },
                        number,
                    }),
                ..
            } => {
                let val = match base {
                    FloatBase::Decimal => number.parse().ok()?,
                    FloatBase::Hexadecimal => parse_hexf16(&format!("0x{number}"))?,
                };

                Some(Self::F16(ExpressionF16::Constant(val)))
            }
            Node {
                node:
                    Constant::Float(Float {
                        base,
                        suffix:
                            FloatSuffix {
                                format: FloatFormat::Float,
                                imaginary: false,
                            },
                        number,
                    }),
                ..
            } => {
                let val = match base {
                    FloatBase::Decimal => number.parse().ok()?,
                    FloatBase::Hexadecimal => parse_hexf32(&format!("0x{number}"))?,
                };

                Some(Self::F32(ExpressionF32::Constant(val)))
            }
            Node {
                node:
                    Constant::Float(Float {
                        base,
                        suffix:
                            FloatSuffix {
                                format: FloatFormat::Double,
                                imaginary: false,
                            },
                        number,
                    }),
                ..
            } => {
                let val = match base {
                    FloatBase::Decimal => number.parse().ok()?,
                    FloatBase::Hexadecimal => parse_hexf64(&format!("0x{number}"))?,
                };

                Some(Self::F64(ExpressionF64::Constant(val)))
            }
            // https://en.cppreference.com/cpp/language/integer_literal
            Node {
                node:
                    Constant::Integer(Integer {
                        base,
                        number,
                        suffix:
                            IntegerSuffix {
                                size: IntegerSize::Int | IntegerSize::Long,
                                unsigned: false,
                                imaginary: false,
                            },
                    }),
                ..
            } => {
                let radix = match base {
                    IntegerBase::Binary => 2,
                    IntegerBase::Octal => 8,
                    IntegerBase::Decimal => 10,
                    IntegerBase::Hexadecimal => 16,
                };

                if let Ok(x) = i32::from_str_radix(number, radix) {
                    return Some(Self::I32(ExpressionI32::Constant(x)));
                }

                if matches!(
                    base,
                    IntegerBase::Binary | IntegerBase::Octal | IntegerBase::Hexadecimal
                ) && let Ok(x) = u32::from_str_radix(number, radix)
                {
                    return Some(Self::U32(ExpressionU32::Constant(x)));
                }

                if let Ok(x) = i64::from_str_radix(number, radix) {
                    return Some(Self::I64(ExpressionI64::Constant(x)));
                }

                if matches!(
                    base,
                    IntegerBase::Binary | IntegerBase::Octal | IntegerBase::Hexadecimal
                ) && let Ok(x) = u64::from_str_radix(number, radix)
                {
                    return Some(Self::U64(ExpressionU64::Constant(x)));
                }

                None
            }
            Node {
                node:
                    Constant::Integer(Integer {
                        base,
                        number,
                        suffix:
                            IntegerSuffix {
                                size: IntegerSize::Int | IntegerSize::Long,
                                unsigned: true,
                                imaginary: false,
                            },
                    }),
                ..
            } => {
                let radix = match base {
                    IntegerBase::Binary => 2,
                    IntegerBase::Octal => 8,
                    IntegerBase::Decimal => 10,
                    IntegerBase::Hexadecimal => 16,
                };

                if let Ok(x) = u32::from_str_radix(number, radix) {
                    return Some(Self::U32(ExpressionU32::Constant(x)));
                }

                if let Ok(x) = u64::from_str_radix(number, radix) {
                    return Some(Self::U64(ExpressionU64::Constant(x)));
                }

                None
            }
            Node {
                node:
                    Constant::Integer(Integer {
                        base,
                        number,
                        suffix:
                            IntegerSuffix {
                                size: IntegerSize::LongLong,
                                unsigned: false,
                                imaginary: false,
                            },
                    }),
                ..
            } => {
                let radix = match base {
                    IntegerBase::Binary => 2,
                    IntegerBase::Octal => 8,
                    IntegerBase::Decimal => 10,
                    IntegerBase::Hexadecimal => 16,
                };

                if let Ok(x) = i64::from_str_radix(number, radix) {
                    return Some(Self::I64(ExpressionI64::Constant(x)));
                }

                if matches!(
                    base,
                    IntegerBase::Binary | IntegerBase::Octal | IntegerBase::Hexadecimal
                ) && let Ok(x) = u64::from_str_radix(number, radix)
                {
                    return Some(Self::U64(ExpressionU64::Constant(x)));
                }

                None
            }
            Node {
                node:
                    Constant::Integer(Integer {
                        base,
                        number,
                        suffix:
                            IntegerSuffix {
                                size: IntegerSize::LongLong,
                                unsigned: true,
                                imaginary: false,
                            },
                    }),
                ..
            } => {
                let radix = match base {
                    IntegerBase::Binary => 2,
                    IntegerBase::Octal => 8,
                    IntegerBase::Decimal => 10,
                    IntegerBase::Hexadecimal => 16,
                };

                if let Ok(x) = u64::from_str_radix(number, radix) {
                    return Some(Self::U64(ExpressionU64::Constant(x)));
                }

                None
            }
            _ => None,
        }
    }

    fn parse_identifier(node: &Node<Identifier>, variables: &VecMap<String, Type>) -> Option<Self> {
        let Node {
            node: Identifier { name },
            ..
        } = node;

        if name == "INT64_MIN" && !variables.contains_key("INT64_MIN") {
            return Some(Self::I64(ExpressionI64::Constant(i64::MIN)));
        }

        match variables.get(name)? {
            Type::Bool => Some(Self::Bool(ExpressionBool::Identifier(String::from(name)))),
            Type::F16 => Some(Self::F16(ExpressionF16::Identifier(String::from(name)))),
            Type::F32 => Some(Self::F32(ExpressionF32::Identifier(String::from(name)))),
            Type::F64 => Some(Self::F64(ExpressionF64::Identifier(String::from(name)))),
            Type::U16 => Some(Self::U16(ExpressionU16::Identifier(String::from(name)))),
            Type::U32 => Some(Self::U32(ExpressionU32::Identifier(String::from(name)))),
            Type::I32 => Some(Self::I32(ExpressionI32::Identifier(String::from(name)))),
            Type::U64 => Some(Self::U64(ExpressionU64::Identifier(String::from(name)))),
            Type::I64 => Some(Self::I64(ExpressionI64::Identifier(String::from(name)))),
            Type::U128 => Some(Self::U128(ExpressionU128::Identifier(String::from(name)))),
            Type::ArrayU16 { shape } => Some(Self::TableU16(ExpressionTableU16::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayU32 { shape } => Some(Self::TableU32(ExpressionTableU32::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayI32 { shape } => Some(Self::TableI32(ExpressionTableI32::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayU64 { shape } => Some(Self::TableU64(ExpressionTableU64::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayU128 { shape } => Some(Self::TableU128(ExpressionTableU128::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayF16 { shape } => Some(Self::TableF16(ExpressionTableF16::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayF32 { shape } => Some(Self::TableF32(ExpressionTableF32::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::ArrayF64 { shape } => Some(Self::TableF64(ExpressionTableF64::Identifier {
                name: String::from(name),
                shape: shape.clone(),
            })),
            Type::FloatingException => Some(Self::FloatingException(
                ExpressionFloatingException::Identifier(String::from(name)),
            )),
            Type::Out(_) => None,
        }
    }

    fn parse_conditional(
        node: &Node<ConditionalExpression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let Node {
            node:
                ConditionalExpression {
                    condition,
                    then_expression,
                    else_expression,
                },
            ..
        } = node;

        let condition = ExpressionBool::parse(condition, variables, functions)?.constant_fold();

        let then = Self::parse(then_expression, variables, functions)?;
        let r#else = Self::parse(else_expression, variables, functions)?;

        match (then, r#else) {
            (Self::F16(then), Self::F16(r#else)) => Some(Self::F16(ExpressionF16::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::F16(then), Self::F32(r#else)) => Some(Self::F32(ExpressionF32::Conditional {
                condition: Box::new(condition),
                then: Box::new(ExpressionF32::F32FromF16(Box::new(then))),
                r#else: Box::new(r#else),
            })),
            (Self::F32(then), Self::F16(r#else)) => Some(Self::F32(ExpressionF32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(ExpressionF32::F32FromF16(Box::new(r#else))),
            })),
            (Self::F32(then), Self::F32(r#else)) => Some(Self::F32(ExpressionF32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::I32(then), Self::F64(r#else)) => Some(Self::F64(ExpressionF64::Conditional {
                condition: Box::new(condition),
                then: Box::new(ExpressionF64::F64FromI32(Box::new(then))),
                r#else: Box::new(r#else),
            })),
            (Self::U64(then), Self::F64(r#else)) => Some(Self::F64(ExpressionF64::Conditional {
                condition: Box::new(condition),
                then: Box::new(ExpressionF64::U64AsF64(Box::new(then))),
                r#else: Box::new(r#else),
            })),
            (Self::I64(then), Self::F64(r#else)) => Some(Self::F64(ExpressionF64::Conditional {
                condition: Box::new(condition),
                then: Box::new(ExpressionF64::I64AsF64(Box::new(then))),
                r#else: Box::new(r#else),
            })),
            (Self::F64(then), Self::F64(r#else)) => Some(Self::F64(ExpressionF64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::U32(then), Self::U32(r#else)) => Some(Self::U32(ExpressionU32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::I32(then), Self::I32(r#else)) => Some(Self::I32(ExpressionI32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::U64(then), Self::I32(r#else)) => Some(Self::U64(ExpressionU64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(ExpressionU64::I32AsU64(Box::new(r#else))),
            })),
            (Self::U64(then), Self::U64(r#else)) => Some(Self::U64(ExpressionU64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::I32(then), Self::I64(r#else)) => Some(Self::I64(ExpressionI64::Conditional {
                condition: Box::new(condition),
                then: Box::new(ExpressionI64::I64FromI32(Box::new(then))),
                r#else: Box::new(r#else),
            })),
            (Self::I64(then), Self::I64(r#else)) => Some(Self::I64(ExpressionI64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            })),
            (Self::U128(then), Self::U128(r#else)) => {
                Some(Self::U128(ExpressionU128::Conditional {
                    condition: Box::new(condition),
                    then: Box::new(then),
                    r#else: Box::new(r#else),
                }))
            }
            (Self::TableF32(then), Self::TableF32(r#else)) if then.shape() == r#else.shape() => {
                Some(Self::TableF32(ExpressionTableF32::Conditional {
                    condition: Box::new(condition),
                    then: Box::new(then),
                    r#else: Box::new(r#else),
                }))
            }
            _ => None,
        }
    }

    fn parse_binary_and(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::U16(lhs), Self::U16(rhs)) => Some(Self::U16(ExpressionU16::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::BinaryAnd {
                left: Box::new(ExpressionU32::U32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryAnd {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::U32(rhs)) => Some(Self::U64(ExpressionU64::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::U64FromU32(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::I64(rhs)) => Some(Self::U64(ExpressionU64::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I64AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::I32(rhs)) => Some(Self::U128(ExpressionU128::BinaryAnd {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::I32AsU128(Box::new(rhs))),
            })),
            _ => None,
        }
    }

    fn parse_binary_or(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::U16(lhs), Self::U16(rhs)) => Some(Self::U16(ExpressionU16::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::BinaryOr {
                left: Box::new(ExpressionU32::U32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryOr {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::U16(rhs)) => Some(Self::I32(ExpressionI32::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(ExpressionI32::I32FromU16(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::BinaryOr {
                left: Box::new(ExpressionU32::I32AsU32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I64(rhs)) => Some(Self::U64(ExpressionU64::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I64AsU64(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::BinaryOr {
                left: Box::new(ExpressionI64::I64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::BinaryOr {
                left: Box::new(ExpressionU64::I64AsU64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::BinaryOr {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    fn parse_binary_xor(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::Bool(lhs), Self::Bool(rhs)) => Some(Self::Bool(ExpressionBool::LogicalXor {
                lhs: Box::new(lhs),
                rhs: Box::new(rhs),
            })),
            (Self::Bool(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryXor {
                left: Box::new(ExpressionI32::I32FromBool(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::U16(rhs)) => Some(Self::U16(ExpressionU16::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryXor {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::Bool(rhs)) => Some(Self::I32(ExpressionI32::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(ExpressionI32::I32FromBool(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::Bool(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::BinaryXor {
                left: Box::new(ExpressionU64::U64FromBool(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::BinaryXor {
                left: Box::new(ExpressionU64::I32AsU64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::BinaryXor {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    fn parse_shift_left(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::Bool(lhs), Self::Bool(rhs)) => Some(Self::I32(ExpressionI32::ShiftLeft {
                left: Box::new(ExpressionI32::I32FromBool(Box::new(lhs))),
                right: Box::new(ExpressionI32::I32FromBool(Box::new(rhs))),
            })),
            (Self::U16(lhs), Self::U16(rhs)) => Some(Self::U16(ExpressionU16::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::ShiftLeft {
                left: Box::new(ExpressionU32::U32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::ShiftLeft {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::ShiftLeft {
                left: Box::new(ExpressionU32::I32AsU32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I64(rhs)) => Some(Self::U64(ExpressionU64::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I64AsU64(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::I32(rhs)) => Some(Self::U128(ExpressionU128::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::I32AsU128(Box::new(rhs))),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::ShiftLeft {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    fn parse_shift_right(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::U16(lhs), Self::U16(rhs)) => Some(Self::U16(ExpressionU16::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::ShiftRight {
                left: Box::new(ExpressionU32::U32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::ShiftRight {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::I32(rhs)) => Some(Self::U128(ExpressionU128::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::I32AsU128(Box::new(rhs))),
            })),
            (Self::U128(lhs), Self::U64(rhs)) => Some(Self::U128(ExpressionU128::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::U128FromU64(Box::new(rhs))),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::ShiftRight {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    fn parse_divide(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::F16(lhs), Self::F16(rhs)) => Some(Self::F16(ExpressionF16::Divide {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F16(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Divide {
                left: Box::new(ExpressionF32::F32FromF16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::F32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Divide {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Divide {
                left: Box::new(ExpressionF32::I32AsF32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::F64(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Divide {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Divide {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::Divide {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Divide {
                left: Box::new(ExpressionF64::F64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::Divide {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Divide {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::Divide {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            _ => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_multiply(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::F16(lhs), Self::F16(rhs)) => Some(Self::F16(ExpressionF16::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F16(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Multiply {
                left: Box::new(ExpressionF32::F32FromF16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::F32(lhs), Self::F16(rhs)) => Some(Self::F32(ExpressionF32::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionF32::F32FromF16(Box::new(rhs))),
            })),
            (Self::F32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Multiply {
                left: Box::new(ExpressionF32::I32AsF32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::F32(lhs), Self::I32(rhs)) => Some(Self::F32(ExpressionF32::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionF32::I32AsF32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Multiply {
                left: Box::new(ExpressionF64::F64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Multiply {
                left: Box::new(ExpressionF64::U64AsF64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::F64(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F64(lhs), Self::I32(rhs)) => Some(Self::F64(ExpressionF64::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionF64::F64FromI32(Box::new(rhs))),
            })),
            (Self::F64(lhs), Self::I64(rhs)) => Some(Self::F64(ExpressionF64::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionF64::I64AsF64(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Multiply {
                left: Box::new(ExpressionU32::I32AsU32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Multiply {
                left: Box::new(ExpressionU64::U64FromU32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Multiply {
                left: Box::new(ExpressionU64::I32AsU64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::U16(rhs)) => Some(Self::U64(ExpressionU64::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::U64FromU16(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U32(rhs)) => Some(Self::U64(ExpressionU64::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::U64FromU32(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::Multiply {
                left: Box::new(ExpressionI64::I64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Multiply {
                left: Box::new(ExpressionU64::I64AsU64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Multiply {
                left: Box::new(ExpressionF64::I64AsF64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::U64(rhs)) => Some(Self::U128(ExpressionU128::Multiply {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::U128FromU64(Box::new(rhs))),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::Multiply {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_index(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        let index = match rhs {
            Self::U16(index) => ExpressionUsize::UsizeFromU16(Box::new(index)),
            Self::U32(index) => ExpressionUsize::U32AsUsize(Box::new(index)),
            Self::I32(index) => ExpressionUsize::I32AsUsize(Box::new(index)),
            Self::U64(index) => ExpressionUsize::U64AsUsize(Box::new(index)),
            Self::I64(index) => ExpressionUsize::I64AsUsize(Box::new(index)),
            _ => return None,
        };

        match lhs {
            Self::TableU16(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::U16(ExpressionU16::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableU16(ExpressionTableU16::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableU32(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::U32(ExpressionU32::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableU32(ExpressionTableU32::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableI32(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::I32(ExpressionI32::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableI32(ExpressionTableI32::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableU64(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::U64(ExpressionU64::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableU64(ExpressionTableU64::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableU128(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::U128(ExpressionU128::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableU128(ExpressionTableU128::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableF16(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::F16(ExpressionF16::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableF16(ExpressionTableF16::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableF32(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::F32(ExpressionF32::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableF32(ExpressionTableF32::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            Self::TableF64(table) => match table.shape().ndim() {
                0 => None,
                1 => Some(Self::F64(ExpressionF64::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
                _ => Some(Self::TableF64(ExpressionTableF64::Index {
                    table: Box::new(table),
                    index: Box::new(index),
                })),
            },
            _ => None,
        }
    }

    fn parse_minus(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::F16(lhs), Self::F16(rhs)) => Some(Self::F16(ExpressionF16::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F16(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Subtract {
                left: Box::new(ExpressionF32::F32FromF16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::F32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F64(lhs), Self::I32(rhs)) => Some(Self::F64(ExpressionF64::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionF64::F64FromI32(Box::new(rhs))),
            })),
            (Self::F64(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Subtract {
                left: Box::new(ExpressionF64::F64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::Bool(rhs)) => Some(Self::I32(ExpressionI32::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionI32::I32FromBool(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Subtract {
                left: Box::new(ExpressionU32::I32AsU32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Subtract {
                left: Box::new(ExpressionU64::I32AsU64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::Subtract {
                left: Box::new(ExpressionI64::I64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Subtract {
                left: Box::new(ExpressionF32::I32AsF32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::U32(rhs)) => Some(Self::U64(ExpressionU64::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::U64FromU32(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I64(rhs)) => Some(Self::U64(ExpressionU64::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I64AsU64(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Subtract {
                left: Box::new(ExpressionU64::I64AsU64(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::Subtract {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::Subtract {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    fn parse_plus(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::F16(lhs), Self::F16(rhs)) => Some(Self::F16(ExpressionF16::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F32(lhs), Self::F32(rhs)) => Some(Self::F32(ExpressionF32::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::F64(lhs), Self::I32(rhs)) => Some(Self::F64(ExpressionF64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionF64::F64FromI32(Box::new(rhs))),
            })),
            (Self::F64(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U16(rhs)) => Some(Self::U32(ExpressionU32::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::U32FromU16(Box::new(rhs))),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::Bool(rhs)) => Some(Self::I32(ExpressionI32::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionI32::I32FromBool(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Add {
                left: Box::new(ExpressionU32::I32AsU32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::Add {
                left: Box::new(ExpressionI64::I64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::I32(lhs), Self::F64(rhs)) => Some(Self::F64(ExpressionF64::Add {
                left: Box::new(ExpressionF64::F64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::U64(rhs)) => Some(Self::U64(ExpressionU64::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U64(lhs), Self::I32(rhs)) => Some(Self::U64(ExpressionU64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::I64(rhs)) => Some(Self::U64(ExpressionU64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I64AsU64(Box::new(rhs))),
            })),
            (Self::U64(lhs), Self::Bool(rhs)) => Some(Self::U64(ExpressionU64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::U64FromBool(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I32(rhs)) => Some(Self::I64(ExpressionI64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::U32(rhs)) => Some(Self::I64(ExpressionI64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromU32(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::U64(rhs)) => Some(Self::I64(ExpressionI64::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::U64AsI64(Box::new(rhs))),
            })),
            (Self::I64(lhs), Self::I64(rhs)) => Some(Self::I64(ExpressionI64::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U128(lhs), Self::I32(rhs)) => Some(Self::U128(ExpressionU128::Add {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::I32AsU128(Box::new(rhs))),
            })),
            (Self::U128(lhs), Self::U128(rhs)) => Some(Self::U128(ExpressionU128::Add {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::TableF64(lhs), Self::I32(rhs)) if lhs.shape().ndim() >= 1 => {
                Some(Self::TableF64(ExpressionTableF64::SliceFrom {
                    table: Box::new(lhs),
                    start: Box::new(ExpressionUsize::I32AsUsize(Box::new(rhs))),
                }))
            }
            _ => None,
        }
    }

    fn parse_modulo(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = Self::parse(lhs, variables, functions)?;
        let rhs = Self::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (Self::U16(lhs), Self::U16(rhs)) => Some(Self::U16(ExpressionU16::Modulo {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Modulo {
                left: Box::new(ExpressionU32::U32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U16(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::Modulo {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::U32(rhs)) => Some(Self::U32(ExpressionU32::Modulo {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            (Self::U32(lhs), Self::I32(rhs)) => Some(Self::U32(ExpressionU32::Modulo {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            })),
            (Self::I32(lhs), Self::I32(rhs)) => Some(Self::I32(ExpressionI32::Modulo {
                left: Box::new(lhs),
                right: Box::new(rhs),
            })),
            _ => None,
        }
    }

    fn parse_logical_and(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = ExpressionBool::parse(lhs, variables, functions)?;
        let rhs = ExpressionBool::parse(rhs, variables, functions)?;

        Some(Self::Bool(ExpressionBool::LogicalAnd {
            lhs: Box::new(lhs),
            rhs: Box::new(rhs),
        }))
    }

    fn parse_logical_or(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = ExpressionBool::parse(lhs, variables, functions)?;
        let rhs = ExpressionBool::parse(rhs, variables, functions)?;

        Some(Self::Bool(ExpressionBool::LogicalOr {
            lhs: Box::new(lhs),
            rhs: Box::new(rhs),
        }))
    }

    fn parse_unary_minus(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::F16(expr) => Some(Self::F16(ExpressionF16::Negate(Box::new(expr)))),
            Self::F32(expr) => Some(Self::F32(ExpressionF32::Negate(Box::new(expr)))),
            Self::F64(expr) => Some(Self::F64(ExpressionF64::Negate(Box::new(expr)))),
            Self::U32(expr) => Some(Self::U32(ExpressionU32::WrappingNegate(Box::new(expr)))),
            Self::I32(expr) => Some(Self::I32(ExpressionI32::Negate(Box::new(expr)))),
            Self::I64(expr) => Some(Self::I64(ExpressionI64::Negate(Box::new(expr)))),
            _ => None,
        }
    }

    fn parse_unary_plus(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::F16(_)
            | Self::F32(_)
            | Self::F64(_)
            | Self::U16(_)
            | Self::U32(_)
            | Self::I32(_)
            | Self::U64(_)
            | Self::I64(_)
            | Self::U128(_) => Some(expr),
            Self::Bool(_)
            | Self::TableU16(_)
            | Self::TableU32(_)
            | Self::TableI32(_)
            | Self::TableU64(_)
            | Self::TableU128(_)
            | Self::TableF16(_)
            | Self::TableF32(_)
            | Self::TableF64(_)
            | Self::FloatingException(_) => None,
        }
    }

    fn parse_unary_not(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::Bool(expr) => Some(Self::Bool(ExpressionBool::Not(Box::new(expr)))),
            Self::U32(expr) => Some(Self::Bool(ExpressionBool::Equals(Comparison::U32 {
                left: Box::new(expr),
                right: Box::new(ExpressionU32::Constant(0)),
            }))),
            Self::I32(expr) => Some(Self::Bool(ExpressionBool::Equals(Comparison::I32 {
                left: Box::new(expr),
                right: Box::new(ExpressionI32::Constant(0)),
            }))),
            Self::U64(expr) => Some(Self::Bool(ExpressionBool::Equals(Comparison::U64 {
                left: Box::new(expr),
                right: Box::new(ExpressionU64::Constant(0)),
            }))),
            Self::I64(expr) => Some(Self::Bool(ExpressionBool::Equals(Comparison::I64 {
                left: Box::new(expr),
                right: Box::new(ExpressionI64::Constant(0)),
            }))),
            Self::U128(expr) => Some(Self::Bool(ExpressionBool::Equals(Comparison::U128 {
                left: Box::new(expr),
                right: Box::new(ExpressionU128::Constant(0)),
            }))),
            _ => None,
        }
    }

    fn parse_unary_complement(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::U32(expr) => Some(Self::U32(ExpressionU32::BinaryNot(Box::new(expr)))),
            Self::I32(expr) => Some(Self::I32(ExpressionI32::BinaryNot(Box::new(expr)))),
            Self::U64(expr) => Some(Self::U64(ExpressionU64::BinaryNot(Box::new(expr)))),
            _ => None,
        }
    }

    fn parse_pre_decrement(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::I32(ExpressionI32::Identifier(name)) => {
                Some(Self::I32(ExpressionI32::PreDecrement(name)))
            }
            _ => None,
        }
    }

    fn parse_indirection(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
    ) -> Option<Self> {
        let Node {
            node: Expression::Identifier(identifier),
            ..
        } = expr
        else {
            return None;
        };
        let Node {
            node: Identifier { name },
            ..
        } = &**identifier;
        let Type::Out(ty) = variables.get(name)? else {
            return None;
        };

        match &**ty {
            Type::F64 => Some(Self::F64(ExpressionF64::Deref(String::from(name)))),
            Type::I32 => Some(Self::I32(ExpressionI32::Deref(String::from(name)))),
            Type::U64 => Some(Self::U64(ExpressionU64::Deref(String::from(name)))),
            Type::I64 => Some(Self::I64(ExpressionI64::Deref(String::from(name)))),
            Type::U128 => Some(Self::U128(ExpressionU128::Deref(String::from(name)))),
            _ => None,
        }
    }

    fn parse_post_increment(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::I32(ExpressionI32::Identifier(name)) => {
                Some(Self::I32(ExpressionI32::PostIncrement(name)))
            }
            _ => None,
        }
    }

    fn parse_post_decrement(
        expr: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let expr = Self::parse(expr, variables, functions)?;

        match expr {
            Self::U32(ExpressionU32::Identifier(name)) => {
                Some(Self::U32(ExpressionU32::PostDecrement(name)))
            }
            Self::I32(ExpressionI32::Identifier(name)) => {
                Some(Self::I32(ExpressionI32::PostDecrement(name)))
            }
            _ => None,
        }
    }

    fn parse_f16_32_64_to_bits(
        node: &Node<MemberExpression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let Node {
            node:
                MemberExpression {
                    operator:
                        Node {
                            node: MemberOperator::Direct,
                            ..
                        },
                    expression,
                    identifier:
                        Node {
                            node: Identifier { name: fieldname },
                            ..
                        },
                },
            ..
        } = node
        else {
            return None;
        };

        match (
            Self::parse(expression, variables, functions)?,
            fieldname.as_str(),
        ) {
            (Self::F16(expr), "f") => Some(Self::F16(expr)),
            (Self::F16(expr), "u") => Some(Self::U16(ExpressionU16::F16ToBits(Box::new(expr)))),
            (Self::F32(expr), "f") => Some(Self::F32(expr)),
            (Self::F32(expr), "u") => Some(Self::U32(ExpressionU32::F32ToBits(Box::new(expr)))),
            (Self::F64(expr), "f") => Some(Self::F64(expr)),
            (Self::F64(expr), "u") => Some(Self::U64(ExpressionU64::F64ToBits(Box::new(expr)))),
            _ => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_function_call_parameters(
        function: &Function,
        arguments: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Vec<Self>> {
        let (Function::Unit { parameters, .. }
        | Function::F16 { parameters, .. }
        | Function::F32 { parameters, .. }
        | Function::F64 { parameters, .. }
        | Function::U16 { parameters, .. }
        | Function::U32 { parameters, .. }
        | Function::I32 { parameters, .. }
        | Function::U64 { parameters, .. }
        | Function::I64 { parameters, .. }
        | Function::U128 { parameters, .. }
        | Function::FloatingException { parameters, .. }) = function;
        if arguments.len() != parameters.len() {
            return None;
        }
        let mut typed_arguments = Vec::with_capacity(arguments.len());
        for (arg, param) in arguments.iter().zip(parameters.values()) {
            typed_arguments.push(match param {
                Type::Bool => Self::Bool(ExpressionBool::parse(arg, variables, functions)?),
                Type::F16 => Self::F16(ExpressionF16::parse(arg, variables, functions)?),
                Type::F32 => Self::F32(ExpressionF32::parse(arg, variables, functions)?),
                Type::F64 => Self::F64(ExpressionF64::parse(arg, variables, functions)?),
                Type::U16 => Self::U16(ExpressionU16::parse(arg, variables, functions)?),
                Type::U32 => Self::U32(ExpressionU32::parse(arg, variables, functions)?),
                Type::I32 => Self::I32(ExpressionI32::parse(arg, variables, functions)?),
                Type::U64 => Self::U64(ExpressionU64::parse(arg, variables, functions)?),
                Type::I64 => Self::I64(ExpressionI64::parse(arg, variables, functions)?),
                Type::U128 => Self::U128(ExpressionU128::parse(arg, variables, functions)?),
                Type::ArrayF16 { shape } => {
                    let expr = ExpressionTableF16::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableF16(expr)
                }
                Type::ArrayF32 { shape } => {
                    let expr = ExpressionTableF32::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableF32(expr)
                }
                Type::ArrayF64 { shape } => {
                    let expr = ExpressionTableF64::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableF64(expr)
                }
                Type::ArrayU16 { shape } => {
                    let expr = ExpressionTableU16::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableU16(expr)
                }
                Type::ArrayU32 { shape } => {
                    let expr = ExpressionTableU32::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableU32(expr)
                }
                Type::ArrayI32 { shape } => {
                    let expr = ExpressionTableI32::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableI32(expr)
                }
                Type::ArrayU64 { shape } => {
                    let expr = ExpressionTableU64::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableU64(expr)
                }
                Type::ArrayU128 { shape } => {
                    let expr = ExpressionTableU128::parse(arg, variables, functions)?;
                    if !expr.shape().is_compatible(shape.as_ref()) {
                        return None;
                    }
                    Self::TableU128(expr)
                }
                Type::FloatingException => Self::FloatingException(
                    ExpressionFloatingException::parse(arg, variables, functions)?,
                ),
                Type::Out(ty) => match arg {
                    Node {
                        node: Expression::Identifier(identifier),
                        ..
                    } => {
                        let Node {
                            node: Identifier { name },
                            ..
                        } = &**identifier;

                        let Type::Out(ty) = variables.get(name)? else {
                            return None;
                        };
                        match &**ty {
                            Type::F64 => {
                                Self::F64(ExpressionF64::Identifier(name.clone())) // not quite correct
                            }
                            _ => return None,
                        }
                    }
                    Node {
                        node: Expression::UnaryOperator(unop),
                        ..
                    } => match &**unop {
                        Node {
                            node:
                                UnaryOperatorExpression {
                                    operator:
                                        Node {
                                            node: UnaryOperator::Address,
                                            ..
                                        },
                                    operand,
                                },
                            ..
                        } => match &**ty {
                            Type::F64 => match ExpressionF64::parse(operand, variables, functions)?
                            {
                                ExpressionF64::Identifier(name) => {
                                    Self::F64(ExpressionF64::AsMut(name))
                                }
                                _ => return None,
                            },
                            Type::I32 => match ExpressionI32::parse(operand, variables, functions)?
                            {
                                ExpressionI32::Identifier(name) => {
                                    Self::I32(ExpressionI32::AsMut(name))
                                }
                                _ => return None,
                            },
                            Type::U64 => match ExpressionU64::parse(operand, variables, functions)?
                            {
                                ExpressionU64::Identifier(name) => {
                                    Self::U64(ExpressionU64::AsMut(name))
                                }
                                _ => return None,
                            },
                            Type::I64 => match ExpressionI64::parse(operand, variables, functions)?
                            {
                                ExpressionI64::Identifier(name) => {
                                    Self::I64(ExpressionI64::AsMut(name))
                                }
                                _ => return None,
                            },
                            Type::U128 => {
                                match ExpressionU128::parse(operand, variables, functions)? {
                                    ExpressionU128::Identifier(name) => {
                                        Self::U128(ExpressionU128::AsMut(name))
                                    }
                                    _ => return None,
                                }
                            }
                            _ => return None,
                        },
                        _ => return None,
                    },
                    _ => return None,
                },
            });
        }
        Some(typed_arguments)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_call(
        node: &Node<CallExpression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let Node {
            node: CallExpression { callee, arguments },
            ..
        } = node;
        let Node {
            node: Expression::Identifier(identifier),
            ..
        } = &**callee
        else {
            return None;
        };
        let Node {
            node: Identifier { name },
            ..
        } = &**identifier;
        if let Some(function) = functions.get(name) {
            let typed_arguments =
                Self::parse_function_call_parameters(function, arguments, variables, functions)?;
            return match function {
                Function::Unit { .. } => return None,
                Function::F16 { .. } => Some(Self::F16(ExpressionF16::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::F32 { .. } => Some(Self::F32(ExpressionF32::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::F64 { .. } => Some(Self::F64(ExpressionF64::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::U16 { .. } => Some(Self::U16(ExpressionU16::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::U32 { .. } => Some(Self::U32(ExpressionU32::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::I32 { .. } => Some(Self::I32(ExpressionI32::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::U64 { .. } => Some(Self::U64(ExpressionU64::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::I64 { .. } => Some(Self::I64(ExpressionI64::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::U128 { .. } => Some(Self::U128(ExpressionU128::FunctionCall {
                    name: name.clone(),
                    arguments: typed_arguments,
                })),
                Function::FloatingException { .. } => Some(Self::FloatingException(
                    ExpressionFloatingException::FunctionCall {
                        name: name.clone(),
                        arguments: typed_arguments,
                    },
                )),
            };
        }
        match name.as_str() {
            "__builtin_expect" => Self::parse_expect_hint(arguments, variables, functions),
            "__builtin_fmaf" => Self::parse_fused_multiply_add_f32(arguments, variables, functions),
            "__builtin_fma" => Self::parse_fused_multiply_add_f64(arguments, variables, functions),
            "sqrtf" | "__builtin_sqrtf" => Self::parse_sqrt_f32(arguments, variables, functions),
            "__builtin_sqrt" => Self::parse_sqrt_f64(arguments, variables, functions),
            "__builtin_fabsf" => Self::parse_abs_f32(arguments, variables, functions),
            "__builtin_fabs" => Self::parse_abs_f64(arguments, variables, functions),
            "__builtin_copysignf" => Self::parse_copysign_f32(arguments, variables, functions),
            "__builtin_copysign" => Self::parse_copysign_f64(arguments, variables, functions),
            "__builtin_floorf" => Self::parse_floor_f32(arguments, variables, functions),
            "__builtin_floor" => Self::parse_floor_f64(arguments, variables, functions),
            "__builtin_clz" => Self::parse_count_leading_zeros_u32(arguments, variables, functions),
            "__builtin_clzll" => {
                Self::parse_count_leading_zeros_u64(arguments, variables, functions)
            }
            "__builtin_ctz" => {
                Self::parse_count_trailing_zeros_u32(arguments, variables, functions)
            }
            "__builtin_ctzll" => {
                Self::parse_count_trailing_zeros_u64(arguments, variables, functions)
            }
            "__builtin_popcount" => Self::parse_count_ones_u32(arguments, variables, functions),
            "__builtin_inff" => Self::parse_inf_f32(arguments, variables, functions),
            "__builtin_fminf" => Self::parse_fmin_f32(arguments, variables, functions),
            "__builtin_fmaxf" => Self::parse_fmax_f32(arguments, variables, functions),
            "__builtin_fmax" => Self::parse_fmax_f64(arguments, variables, functions),
            "__builtin_roundevenf" => {
                Self::parse_round_ties_even_f32(arguments, variables, functions)
            }
            "__builtin_roundeven" => {
                Self::parse_round_ties_even_f64(arguments, variables, functions)
            }
            "__builtin_roundf" => {
                Self::parse_round_ties_away_from_zero_f32(arguments, variables, functions)
            }
            "__builtin_round" => {
                Self::parse_round_ties_away_from_zero_f64(arguments, variables, functions)
            }
            "__builtin_nanf" => Self::parse_nan_f32(arguments),
            "__builtin_ldexp" => Self::parse_load_exponent_f64(arguments, variables, functions),
            "fetestexcept" => Self::parse_fetestexcept(arguments, variables, functions),
            "feclearexcept" => Self::parse_feclearexcept(arguments, variables, functions),
            "fegetexceptflag" => Self::parse_fegetexceptflag(arguments, variables, functions),
            "fesetexceptflag" => Self::parse_fesetexceptflag(arguments, variables, functions),
            "feraiseexcept" => Self::parse_feraiseexcept(arguments, variables, functions),
            _ => None,
        }
    }

    fn parse_expect_hint(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [expr, expect] = args else {
            return None;
        };
        let expr = match Self::parse(expr, variables, functions)? {
            Self::Bool(expr) => expr,
            Self::U32(expr) => ExpressionBool::NotEqual(Comparison::U32 {
                left: Box::new(expr),
                right: Box::new(ExpressionU32::Constant(0)),
            }),
            Self::I32(expr) => ExpressionBool::NotEqual(Comparison::I32 {
                left: Box::new(expr),
                right: Box::new(ExpressionI32::Constant(0)),
            }),
            Self::F16(_)
            | Self::F32(_)
            | Self::F64(_)
            | Self::U16(_)
            | Self::U64(_)
            | Self::I64(_)
            | Self::U128(_)
            | Self::TableU16(_)
            | Self::TableU32(_)
            | Self::TableI32(_)
            | Self::TableU64(_)
            | Self::TableU128(_)
            | Self::TableF16(_)
            | Self::TableF32(_)
            | Self::TableF64(_)
            | Self::FloatingException(_) => {
                return None;
            }
        };
        let Self::I32(ExpressionI32::Constant(expect)) = Self::parse(expect, variables, functions)?
        else {
            return None;
        };
        match expect {
            0 => Some(Self::Bool(ExpressionBool::Unlikely(Box::new(expr)))),
            1 => Some(Self::Bool(ExpressionBool::Likely(Box::new(expr)))),
            _ => None,
        }
    }

    fn parse_fused_multiply_add_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [a, b, c] = args else {
            return None;
        };
        let a = ExpressionF32::parse(a, variables, functions)?;
        let b = ExpressionF32::parse(b, variables, functions)?;
        let c = ExpressionF32::parse(c, variables, functions)?;
        Some(Self::F32(ExpressionF32::FusedMultiplyAdd {
            a: Box::new(a),
            b: Box::new(b),
            c: Box::new(c),
        }))
    }

    fn parse_fused_multiply_add_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [a, b, c] = args else {
            return None;
        };
        let a = ExpressionF64::parse(a, variables, functions)?;
        let b = ExpressionF64::parse(b, variables, functions)?;
        let c = ExpressionF64::parse(c, variables, functions)?;
        Some(Self::F64(ExpressionF64::FusedMultiplyAdd {
            a: Box::new(a),
            b: Box::new(b),
            c: Box::new(c),
        }))
    }

    fn parse_sqrt_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        Some(Self::F32(ExpressionF32::Sqrt(Box::new(x))))
    }

    fn parse_sqrt_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        Some(Self::F64(ExpressionF64::Sqrt(Box::new(x))))
    }

    fn parse_abs_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        Some(Self::F32(ExpressionF32::Abs(Box::new(x))))
    }

    fn parse_abs_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        Some(Self::F64(ExpressionF64::Abs(Box::new(x))))
    }

    fn parse_copysign_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x, y] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        let y = ExpressionF32::parse(y, variables, functions)?;
        Some(Self::F32(ExpressionF32::Copysign {
            left: Box::new(x),
            right: Box::new(y),
        }))
    }

    fn parse_copysign_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x, y] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        let y = ExpressionF64::parse(y, variables, functions)?;
        Some(Self::F64(ExpressionF64::Copysign {
            left: Box::new(x),
            right: Box::new(y),
        }))
    }

    fn parse_floor_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        Some(Self::F32(ExpressionF32::Floor(Box::new(x))))
    }

    fn parse_floor_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        Some(Self::F64(ExpressionF64::Floor(Box::new(x))))
    }

    fn parse_count_leading_zeros_u32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionU32::parse(x, variables, functions)?;
        Some(Self::I32(ExpressionI32::U32AsI32(Box::new(
            ExpressionU32::CountLeadingZerosU32(Box::new(x)),
        ))))
    }

    fn parse_count_leading_zeros_u64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionU64::parse(x, variables, functions)?;
        Some(Self::I32(ExpressionI32::U32AsI32(Box::new(
            ExpressionU32::CountLeadingZerosU64(Box::new(x)),
        ))))
    }

    fn parse_count_trailing_zeros_u32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionU32::parse(x, variables, functions)?;
        Some(Self::I32(ExpressionI32::U32AsI32(Box::new(
            ExpressionU32::CountTrailingZerosU32(Box::new(x)),
        ))))
    }

    fn parse_count_trailing_zeros_u64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionU64::parse(x, variables, functions)?;
        Some(Self::I32(ExpressionI32::U32AsI32(Box::new(
            ExpressionU32::CountTrailingZerosU64(Box::new(x)),
        ))))
    }

    fn parse_count_ones_u32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionU32::parse(x, variables, functions)?;
        Some(Self::I32(ExpressionI32::U32AsI32(Box::new(
            ExpressionU32::CountOnesU32(Box::new(x)),
        ))))
    }

    const fn parse_inf_f32(
        args: &[Node<Expression>],
        _variables: &VecMap<String, Type>,
        _functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        if !args.is_empty() {
            return None;
        }
        Some(Self::F32(ExpressionF32::Constant(f32::INFINITY)))
    }

    fn parse_fmin_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x, y] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        let y = ExpressionF32::parse(y, variables, functions)?;
        Some(Self::F32(ExpressionF32::FMin {
            left: Box::new(x),
            right: Box::new(y),
        }))
    }

    fn parse_fmax_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x, y] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        let y = ExpressionF32::parse(y, variables, functions)?;
        Some(Self::F32(ExpressionF32::FMax {
            left: Box::new(x),
            right: Box::new(y),
        }))
    }

    fn parse_fmax_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x, y] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        let y = ExpressionF64::parse(y, variables, functions)?;
        Some(Self::F64(ExpressionF64::FMax {
            left: Box::new(x),
            right: Box::new(y),
        }))
    }

    fn parse_round_ties_even_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        Some(Self::F32(ExpressionF32::RoundTiesEven(Box::new(x))))
    }

    fn parse_round_ties_even_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        Some(Self::F64(ExpressionF64::RoundTiesEven(Box::new(x))))
    }

    fn parse_round_ties_away_from_zero_f32(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF32::parse(x, variables, functions)?;
        Some(Self::F32(ExpressionF32::RoundTiesAwayFromZero(Box::new(x))))
    }

    fn parse_round_ties_away_from_zero_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        Some(Self::F64(ExpressionF64::RoundTiesAwayFromZero(Box::new(x))))
    }

    const fn parse_nan_f32(args: &[Node<Expression>]) -> Option<Self> {
        let [
            Node {
                node: Expression::StringLiteral(_),
                ..
            },
        ] = args
        else {
            return None;
        };
        Some(Self::F32(ExpressionF32::Constant(f32::NAN)))
    }

    fn parse_load_exponent_f64(
        args: &[Node<Expression>],
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [x, exp] = args else {
            return None;
        };
        let x = ExpressionF64::parse(x, variables, functions)?;
        let exp = ExpressionI32::parse(exp, variables, functions)?;
        Some(Self::F64(ExpressionF64::LoadExponent {
            x: Box::new(x),
            exp: Box::new(exp),
        }))
    }

    const fn parse_fetestexcept(
        args: &[Node<Expression>],
        _variables: &VecMap<String, Type>,
        _functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [_x] = args else {
            return None;
        };
        // TODO: actually parse the argument
        Some(Self::I32(ExpressionI32::Constant(0)))
    }

    const fn parse_feclearexcept(
        args: &[Node<Expression>],
        _variables: &VecMap<String, Type>,
        _functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [_x] = args else {
            return None;
        };
        // TODO: actually parse the argument
        Some(Self::I32(ExpressionI32::Constant(0)))
    }

    const fn parse_fegetexceptflag(
        args: &[Node<Expression>],
        _variables: &VecMap<String, Type>,
        _functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [_x, _y] = args else {
            return None;
        };
        // TODO: actually parse the argument
        Some(Self::I32(ExpressionI32::Constant(0)))
    }

    const fn parse_fesetexceptflag(
        args: &[Node<Expression>],
        _variables: &VecMap<String, Type>,
        _functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [_x, _y] = args else {
            return None;
        };
        // TODO: actually parse the argument
        Some(Self::I32(ExpressionI32::Constant(0)))
    }

    const fn parse_feraiseexcept(
        args: &[Node<Expression>],
        _variables: &VecMap<String, Type>,
        _functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let [_x] = args else {
            return None;
        };
        // TODO: actually parse the argument
        Some(Self::I32(ExpressionI32::Constant(0)))
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn parse_cast(
        node: &Node<CastExpression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let Node {
            node:
                CastExpression {
                    type_name:
                        Node {
                            node:
                                TypeName {
                                    specifiers,
                                    declarator,
                                },
                            ..
                        },
                    expression,
                },
            ..
        } = node;
        let (ty, table_cast) = match (specifiers.as_slice(), declarator) {
            (
                [
                    Node {
                        node:
                            SpecifierQualifier::TypeQualifier(Node {
                                node: TypeQualifier::Const,
                                ..
                            }),
                        ..
                    },
                    Node {
                        node: SpecifierQualifier::TypeSpecifier(ty),
                        ..
                    },
                ]
                | [
                    Node {
                        node: SpecifierQualifier::TypeSpecifier(ty),
                        ..
                    },
                ],
                Some(Node {
                    node:
                        Declarator {
                            kind:
                                Node {
                                    node: DeclaratorKind::Abstract,
                                    ..
                                },
                            derived,
                            extensions,
                        },
                    ..
                }),
            ) if extensions.is_empty()
                && matches!(derived.as_slice(), [Node { node: DerivedDeclarator::Pointer(qualifiers), .. }] if qualifiers.is_empty()) =>
            {
                (ty, true)
            }
            (
                [
                    Node {
                        node: SpecifierQualifier::TypeSpecifier(ty),
                        ..
                    },
                ],
                None,
            ) => (ty, false),
            _ => return None,
        };
        match (Type::parse(ty)?, table_cast) {
            (Type::U32, false) => {
                let expr = ExpressionU32::parse(expression, variables, functions)?;
                Some(Self::U32(expr))
            }
            (Type::I32, false) => {
                let expr = ExpressionI32::parse(expression, variables, functions)?;
                Some(Self::I32(expr))
            }
            (Type::U64, false) => {
                let expr = ExpressionU64::parse(expression, variables, functions)?;
                Some(Self::U64(expr))
            }
            (Type::I64, false) => {
                let expr = ExpressionI64::parse(expression, variables, functions)?;
                Some(Self::I64(expr))
            }
            (Type::U128, false) => {
                let expr = ExpressionU128::parse(expression, variables, functions)?;
                Some(Self::U128(expr))
            }
            (Type::F16, false) => {
                let expr = ExpressionF16::parse(expression, variables, functions)?;
                Some(Self::F16(expr))
            }
            (Type::F32, false) => {
                let expr = ExpressionF32::parse(expression, variables, functions)?;
                Some(Self::F32(expr))
            }
            (Type::F64, false) => {
                let expr = ExpressionF64::parse(expression, variables, functions)?;
                Some(Self::F64(expr))
            }
            (Type::U64, true) => match Self::parse(expression, variables, functions)? {
                Self::TableF64(table) => Some(Self::TableU64(ExpressionTableU64::TableF64ToBits(
                    Box::new(table),
                ))),
                Self::TableU64(table) => Some(Self::TableU64(table)),
                _ => None,
            },
            (Type::F64, true) => match Self::parse(expression, variables, functions)? {
                Self::TableF64(table) => Some(Self::TableF64(table)),
                _ => None,
            },
            _ => None,
        }
    }

    fn parse_size_of_val(
        node: &Node<SizeOfVal>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let Node {
            node: SizeOfVal(node),
            ..
        } = node;
        let sizeof = match Self::parse(node, variables, functions)? {
            Self::Bool(_) => 1,
            Self::F16(_) | Self::U16(_) => 2,
            Self::F32(_) | Self::U32(_) | Self::I32(_) => 4,
            Self::F64(_) | Self::U64(_) | Self::I64(_) => 8,
            Self::U128(_) => 16,
            Self::TableF16(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 2,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableF32(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 4,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableF64(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 8,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableU16(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 2,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableU32(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 4,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableI32(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 4,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableU64(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 8,
                TableShapeRef::Slice(_) => return None,
            },
            Self::TableU128(x) => match x.shape() {
                TableShapeRef::Array(x) => x.iter().copied().product::<usize>() * 16,
                TableShapeRef::Slice(_) => return None,
            },
            Self::FloatingException(_) => return None,
        };
        // TODO: return as usize
        #[expect(clippy::cast_possible_truncation)] // FIXME
        Some(Self::U32(ExpressionU32::Constant(sizeof as u32)))
    }
}

#[derive(Clone)]
pub enum ExpressionUnit {
    Unit,
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionU16 {
    Constant(u16),
    Identifier(String),
    U32AsU16(Box<ExpressionU32>),
    I32AsU16(Box<ExpressionI32>),
    F16ToBits(Box<ExpressionF16>),
    BinaryAnd {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryOr {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryXor {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftLeft {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftRight {
        left: Box<Self>,
        right: Box<Self>,
    },
    Modulo {
        left: Box<Self>,
        right: Box<Self>,
    },
    Index {
        table: Box<ExpressionTableU16>,
        index: Box<ExpressionUsize>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionU32 {
    Constant(u32),
    Identifier(String),
    U32FromBool(Box<ExpressionBool>),
    U32FromU16(Box<ExpressionU16>),
    I32AsU32(Box<ExpressionI32>),
    F32ToBits(Box<ExpressionF32>),
    F32AsU32(Box<ExpressionF32>),
    F64AsU32(Box<ExpressionF64>),
    U64AsU32(Box<ExpressionU64>),
    BinaryNot(Box<Self>),
    BinaryAnd {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryOr {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryXor {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftLeft {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftRight {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    PostDecrement(String),
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Divide {
        left: Box<Self>,
        right: Box<Self>,
    },
    Modulo {
        left: Box<Self>,
        right: Box<Self>,
    },
    WrappingNegate(Box<Self>),
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    Index {
        table: Box<ExpressionTableU32>,
        index: Box<ExpressionUsize>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
    CountLeadingZerosU32(Box<Self>),
    CountLeadingZerosU64(Box<ExpressionU64>),
    CountTrailingZerosU32(Box<Self>),
    CountTrailingZerosU64(Box<ExpressionU64>),
    CountOnesU32(Box<Self>),
}

#[derive(Clone)]
pub enum ExpressionI32 {
    Constant(i32),
    Identifier(String),
    AsMut(String),
    Deref(String),
    U32AsI32(Box<ExpressionU32>),
    U64AsI32(Box<ExpressionU64>),
    I64AsI32(Box<ExpressionI64>),
    U128AsI32(Box<ExpressionU128>),
    I32FromBool(Box<ExpressionBool>),
    I32FromU16(Box<ExpressionU16>),
    F32AsI32(Box<ExpressionF32>),
    F64AsI32(Box<ExpressionF64>),
    BinaryNot(Box<Self>),
    BinaryAnd {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryOr {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryXor {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftLeft {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftRight {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    PreDecrement(String),
    PostIncrement(String),
    PostDecrement(String),
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Divide {
        left: Box<Self>,
        right: Box<Self>,
    },
    Modulo {
        left: Box<Self>,
        right: Box<Self>,
    },
    Negate(Box<Self>),
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    Index {
        table: Box<ExpressionTableI32>,
        index: Box<ExpressionUsize>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionU64 {
    Constant(u64),
    Identifier(String),
    AsMut(String),
    Deref(String),
    F64ToBits(Box<ExpressionF64>),
    I32AsU64(Box<ExpressionI32>),
    I64AsU64(Box<ExpressionI64>),
    F64AsU64(Box<ExpressionF64>),
    U64FromBool(Box<ExpressionBool>),
    U64FromU16(Box<ExpressionU16>),
    U64FromU32(Box<ExpressionU32>),
    U128AsU64(Box<ExpressionU128>),
    ShiftLeft {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftRight {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryNot(Box<Self>),
    BinaryAnd {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryOr {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryXor {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Divide {
        left: Box<Self>,
        right: Box<Self>,
    },
    Index {
        table: Box<ExpressionTableU64>,
        index: Box<ExpressionUsize>,
    },
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionI64 {
    Constant(i64),
    Identifier(String),
    AsMut(String),
    Deref(String),
    I64FromBool(Box<ExpressionBool>),
    I64FromU16(Box<ExpressionU16>),
    I64FromU32(Box<ExpressionU32>),
    I64FromI32(Box<ExpressionI32>),
    U64AsI64(Box<ExpressionU64>),
    F64AsI64(Box<ExpressionF64>),
    BinaryAnd {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryOr {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryXor {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftLeft {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftRight {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Negate(Box<Self>),
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionU128 {
    Constant(u128),
    Identifier(String),
    AsMut(String),
    Deref(String),
    I32AsU128(Box<ExpressionI32>),
    I64AsU128(Box<ExpressionI64>),
    U128FromU64(Box<ExpressionU64>),
    BinaryAnd {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryOr {
        left: Box<Self>,
        right: Box<Self>,
    },
    BinaryXor {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftLeft {
        left: Box<Self>,
        right: Box<Self>,
    },
    ShiftRight {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Index {
        table: Box<ExpressionTableU128>,
        index: Box<ExpressionUsize>,
    },
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionUsize {
    Constant(usize),
    UsizeFromU16(Box<ExpressionU16>),
    U32AsUsize(Box<ExpressionU32>),
    I32AsUsize(Box<ExpressionI32>),
    U64AsUsize(Box<ExpressionU64>),
    I64AsUsize(Box<ExpressionI64>),
}

#[derive(Clone)]
pub enum ExpressionF32 {
    Constant(f32),
    Identifier(String),
    F32FromBits(Box<ExpressionU32>),
    F32FromF16(Box<ExpressionF16>),
    F64AsF32(Box<ExpressionF64>),
    U32AsF32(Box<ExpressionU32>),
    I32AsF32(Box<ExpressionI32>),
    I64AsF32(Box<ExpressionI64>),
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    Divide {
        left: Box<Self>,
        right: Box<Self>,
    },
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    FusedMultiplyAdd {
        a: Box<Self>,
        b: Box<Self>,
        c: Box<Self>,
    },
    Copysign {
        left: Box<Self>,
        right: Box<Self>,
    },
    FMin {
        left: Box<Self>,
        right: Box<Self>,
    },
    FMax {
        left: Box<Self>,
        right: Box<Self>,
    },
    Negate(Box<Self>),
    Sqrt(Box<Self>),
    Abs(Box<Self>),
    Floor(Box<Self>),
    RoundTiesEven(Box<Self>),
    RoundTiesAwayFromZero(Box<Self>),
    Index {
        table: Box<ExpressionTableF32>,
        index: Box<ExpressionUsize>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionF64 {
    Constant(f64),
    Identifier(String),
    AsMut(String),
    Deref(String),
    F64FromBits(Box<ExpressionU64>),
    F64FromF16(Box<ExpressionF16>),
    F64FromF32(Box<ExpressionF32>),
    F64FromI32(Box<ExpressionI32>),
    U64AsF64(Box<ExpressionU64>),
    I64AsF64(Box<ExpressionI64>),
    Negate(Box<Self>),
    Sqrt(Box<Self>),
    Abs(Box<Self>),
    Floor(Box<Self>),
    RoundTiesEven(Box<Self>),
    RoundTiesAwayFromZero(Box<Self>),
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Divide {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    FusedMultiplyAdd {
        a: Box<Self>,
        b: Box<Self>,
        c: Box<Self>,
    },
    Copysign {
        left: Box<Self>,
        right: Box<Self>,
    },
    FMax {
        left: Box<Self>,
        right: Box<Self>,
    },
    LoadExponent {
        x: Box<Self>,
        exp: Box<ExpressionI32>,
    },
    Index {
        table: Box<ExpressionTableF64>,
        index: Box<ExpressionUsize>,
    },
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionF16 {
    Constant(f16),
    Identifier(String),
    F16FromBits(Box<ExpressionU16>),
    F32AsF16(Box<ExpressionF32>),
    F64AsF16(Box<ExpressionF64>),
    I32AsF16(Box<ExpressionI32>),
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
    Subtract {
        left: Box<Self>,
        right: Box<Self>,
    },
    Add {
        left: Box<Self>,
        right: Box<Self>,
    },
    Multiply {
        left: Box<Self>,
        right: Box<Self>,
    },
    Divide {
        left: Box<Self>,
        right: Box<Self>,
    },
    Index {
        table: Box<ExpressionTableF16>,
        index: Box<ExpressionUsize>,
    },
    Negate(Box<Self>),
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

#[derive(Clone)]
pub enum ExpressionTableU16 {
    Constant(ndarray::Array<u16, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
}

impl ExpressionTableU16 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableU32 {
    Constant(ndarray::Array<u32, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
}

impl ExpressionTableU32 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableI32 {
    Constant(ndarray::Array<i32, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
}

impl ExpressionTableI32 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableU64 {
    Constant(ndarray::Array<u64, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    TableF64ToBits(Box<ExpressionTableF64>),
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
}

impl ExpressionTableU64 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::TableF64ToBits(table) => table.shape(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableU128 {
    Constant(ndarray::Array<u128, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
}

impl ExpressionTableU128 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableF16 {
    Constant(ndarray::Array<f16, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
}

impl ExpressionTableF16 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
            Self::Conditional { then, .. } => then.shape(),
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableF32 {
    Constant(ndarray::Array<f32, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
    Conditional {
        condition: Box<ExpressionBool>,
        then: Box<Self>,
        r#else: Box<Self>,
    },
}

impl ExpressionTableF32 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
            Self::Conditional { then, .. } => then.shape(),
        }
    }
}

#[derive(Clone)]
pub enum ExpressionTableF64 {
    Constant(ndarray::Array<f64, IxDyn>),
    Dynamic(ndarray::Array<ExpressionF64, IxDyn>),
    Identifier {
        name: String,
        shape: TableShapeVec,
    },
    Index {
        table: Box<Self>,
        index: Box<ExpressionUsize>,
    },
    SliceFrom {
        table: Box<Self>,
        start: Box<ExpressionUsize>,
    },
}

#[derive(Copy, Clone, PartialEq, Eq)]
enum TableShapeRef<'a> {
    Array(&'a [usize]),
    Slice(&'a [usize]),
}

impl TableShapeRef<'_> {
    fn into_vec(self) -> TableShapeVec {
        match self {
            Self::Array(shape) => TableShapeVec::Array(Vec::from(shape)),
            Self::Slice(shape) => TableShapeVec::Slice(Vec::from(shape)),
        }
    }

    const fn ndim(self) -> usize {
        match self {
            Self::Array(shape) => shape.len(),
            Self::Slice(shape) => shape.len() + 1,
        }
    }

    #[expect(clippy::indexing_slicing)] // FIXME
    fn is_compatible(self, ty: Self) -> bool {
        match (self, ty) {
            (Self::Array(expr_shape), Self::Array(type_shape))
            | (Self::Slice(expr_shape), Self::Slice(type_shape)) => expr_shape == type_shape,
            (Self::Array(expr_shape), Self::Slice(type_shape)) => &expr_shape[1..] == type_shape,
            (Self::Slice(_expr_shape), Self::Array(_type_shape)) => false,
        }
    }
}

#[derive(Clone, PartialEq, Eq)]
pub enum TableShapeVec {
    Array(Vec<usize>),
    Slice(Vec<usize>),
}

impl TableShapeVec {
    const fn as_ref(&self) -> TableShapeRef<'_> {
        match self {
            Self::Array(shape) => TableShapeRef::Array(shape.as_slice()),
            Self::Slice(shape) => TableShapeRef::Slice(shape.as_slice()),
        }
    }
}

impl ExpressionTableF64 {
    #[expect(clippy::indexing_slicing)] // FIXME
    fn shape(&self) -> TableShapeRef<'_> {
        match self {
            Self::Constant(array) => TableShapeRef::Array(array.shape()),
            Self::Dynamic(array) => TableShapeRef::Array(array.shape()),
            Self::Identifier { shape, .. } => shape.as_ref(),
            Self::Index { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Array(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Array(shape),
            },
            Self::SliceFrom { table, .. } => match table.shape() {
                TableShapeRef::Array(shape) => TableShapeRef::Slice(&shape[1..]),
                TableShapeRef::Slice(shape) => TableShapeRef::Slice(shape),
            },
        }
    }
}

#[derive(Clone)]
pub enum ExpressionBool {
    Constant(bool),
    Identifier(String),
    Not(Box<Self>),
    Greater(Comparison),
    GreaterOrEqual(Comparison),
    Less(Comparison),
    LessOrEqual(Comparison),
    Equals(Comparison),
    NotEqual(Comparison),
    LogicalAnd { lhs: Box<Self>, rhs: Box<Self> },
    LogicalOr { lhs: Box<Self>, rhs: Box<Self> },
    LogicalXor { lhs: Box<Self>, rhs: Box<Self> },
    Likely(Box<Self>),
    Unlikely(Box<Self>),
}

impl TypedExpression for ExpressionBool {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::Bool(expr) => Some(expr),
            AnyExpression::U32(expr) => Some(Self::NotEqual(Comparison::U32 {
                left: Box::new(expr),
                right: Box::new(ExpressionU32::Constant(0)),
            })),
            AnyExpression::I32(expr) => Some(Self::NotEqual(Comparison::I32 {
                left: Box::new(expr),
                right: Box::new(ExpressionI32::Constant(0)),
            })),
            AnyExpression::U64(expr) => Some(Self::NotEqual(Comparison::U64 {
                left: Box::new(expr),
                right: Box::new(ExpressionU64::Constant(0)),
            })),
            AnyExpression::I64(expr) => Some(Self::NotEqual(Comparison::I64 {
                left: Box::new(expr),
                right: Box::new(ExpressionI64::Constant(0)),
            })),
            _ => None,
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    #[expect(clippy::float_cmp)]
    fn constant_fold(self) -> Self {
        match self {
            Self::Constant(_) | Self::Identifier(_) => self,
            Self::Not(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(!value),
                Self::Not(expr) => *expr,
                Self::Greater(comparison) => Self::LessOrEqual(comparison),
                Self::GreaterOrEqual(comparison) => Self::Less(comparison),
                Self::Less(comparison) => Self::GreaterOrEqual(comparison),
                Self::LessOrEqual(comparison) => Self::Greater(comparison),
                Self::Equals(comparison) => Self::NotEqual(comparison),
                Self::NotEqual(comparison) => Self::Equals(comparison),
                expr @ (Self::Identifier(_)
                | Self::LogicalAnd { .. }
                | Self::LogicalOr { .. }
                | Self::LogicalXor { .. }
                | Self::Likely(_)
                | Self::Unlikely(_)) => Self::Not(Box::new(expr)),
            },
            Self::Greater(Comparison::F16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF16::Constant(left), ExpressionF16::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::F16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::F32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF32::Constant(left), ExpressionF32::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::F32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::F64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF64::Constant(left), ExpressionF64::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::F64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::U16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU16::Constant(left), ExpressionU16::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::U16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::U32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU32::Constant(left), ExpressionU32::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::U32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::I32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI32::Constant(left), ExpressionI32::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::I32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::U64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU64::Constant(left), ExpressionU64::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::U64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::I64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI64::Constant(left), ExpressionI64::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::I64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Greater(Comparison::U128 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU128::Constant(left), ExpressionU128::Constant(right)) => {
                        Self::Constant(left > right)
                    }
                    (left, right) => Self::Greater(Comparison::U128 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::F16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF16::Constant(left), ExpressionF16::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::F16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::F32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF32::Constant(left), ExpressionF32::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::F32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::F64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF64::Constant(left), ExpressionF64::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::F64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::U16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU16::Constant(left), ExpressionU16::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::U16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::U32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU32::Constant(left), ExpressionU32::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::U32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::I32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI32::Constant(left), ExpressionI32::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::I32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::U64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU64::Constant(left), ExpressionU64::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::U64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::I64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI64::Constant(left), ExpressionI64::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::I64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::GreaterOrEqual(Comparison::U128 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU128::Constant(left), ExpressionU128::Constant(right)) => {
                        Self::Constant(left >= right)
                    }
                    (left, right) => Self::GreaterOrEqual(Comparison::U128 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::F16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF16::Constant(left), ExpressionF16::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::F16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::F32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF32::Constant(left), ExpressionF32::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::F32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::F64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF64::Constant(left), ExpressionF64::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::F64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::U16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU16::Constant(left), ExpressionU16::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::U16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::U32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU32::Constant(left), ExpressionU32::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::U32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::I32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI32::Constant(left), ExpressionI32::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::I32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::U64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU64::Constant(left), ExpressionU64::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::U64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::I64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI64::Constant(left), ExpressionI64::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::I64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Less(Comparison::U128 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU128::Constant(left), ExpressionU128::Constant(right)) => {
                        Self::Constant(left < right)
                    }
                    (left, right) => Self::Less(Comparison::U128 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::F16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF16::Constant(left), ExpressionF16::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::F16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::F32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF32::Constant(left), ExpressionF32::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::F32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::F64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF64::Constant(left), ExpressionF64::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::F64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::U16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU16::Constant(left), ExpressionU16::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::U16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::U32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU32::Constant(left), ExpressionU32::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::U32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::I32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI32::Constant(left), ExpressionI32::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::I32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::U64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU64::Constant(left), ExpressionU64::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::U64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::I64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI64::Constant(left), ExpressionI64::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::I64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LessOrEqual(Comparison::U128 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU128::Constant(left), ExpressionU128::Constant(right)) => {
                        Self::Constant(left <= right)
                    }
                    (left, right) => Self::LessOrEqual(Comparison::U128 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::F16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF16::Constant(left), ExpressionF16::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::F16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::F32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF32::Constant(left), ExpressionF32::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::F32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::F64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF64::Constant(left), ExpressionF64::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::F64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::U16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU16::Constant(left), ExpressionU16::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::U16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::U32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU32::Constant(left), ExpressionU32::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::U32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::I32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI32::Constant(left), ExpressionI32::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::I32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::U64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU64::Constant(left), ExpressionU64::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::U64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::I64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI64::Constant(left), ExpressionI64::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::I64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::Equals(Comparison::U128 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU128::Constant(left), ExpressionU128::Constant(right)) => {
                        Self::Constant(left == right)
                    }
                    (left, right) => Self::Equals(Comparison::U128 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::F16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF16::Constant(left), ExpressionF16::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::F16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::F32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF32::Constant(left), ExpressionF32::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::F32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::F64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionF64::Constant(left), ExpressionF64::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::F64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::U16 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU16::Constant(left), ExpressionU16::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::U16 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::U32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU32::Constant(left), ExpressionU32::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::U32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::I32 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI32::Constant(left), ExpressionI32::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (ExpressionI32::I32FromBool(expr), ExpressionI32::Constant(0)) => *expr,
                    (left, right) => Self::NotEqual(Comparison::I32 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::U64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU64::Constant(left), ExpressionU64::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::U64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::I64 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionI64::Constant(left), ExpressionI64::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::I64 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::NotEqual(Comparison::U128 { left, right }) => {
                match (left.constant_fold(), right.constant_fold()) {
                    (ExpressionU128::Constant(left), ExpressionU128::Constant(right)) => {
                        Self::Constant(left != right)
                    }
                    (left, right) => Self::NotEqual(Comparison::U128 {
                        left: Box::new(left),
                        right: Box::new(right),
                    }),
                }
            }
            Self::LogicalAnd { lhs, rhs } => match (lhs.constant_fold(), rhs.constant_fold()) {
                (Self::Constant(lhs), Self::Constant(rhs)) => Self::Constant(lhs && rhs),
                (Self::Constant(true), rhs) => rhs,
                (Self::Constant(false), _rhs) => Self::Constant(false),
                (lhs, Self::Constant(true)) => lhs,
                (_lhs, Self::Constant(false)) => Self::Constant(false),
                (Self::Not(lhs), Self::Not(rhs)) => {
                    Self::Not(Box::new(Self::LogicalOr { lhs, rhs }))
                }
                (lhs, rhs) => Self::LogicalAnd {
                    lhs: Box::new(lhs),
                    rhs: Box::new(rhs),
                },
            },
            Self::LogicalOr { lhs, rhs } => match (lhs.constant_fold(), rhs.constant_fold()) {
                (Self::Constant(lhs), Self::Constant(rhs)) => Self::Constant(lhs || rhs),
                (Self::Constant(true), _rhs) => Self::Constant(true),
                (Self::Constant(false), rhs) => rhs,
                (_lhs, Self::Constant(true)) => Self::Constant(true),
                (lhs, Self::Constant(false)) => lhs,
                (Self::Not(lhs), Self::Not(rhs)) => {
                    Self::Not(Box::new(Self::LogicalAnd { lhs, rhs }))
                }
                (lhs, rhs) => Self::LogicalOr {
                    lhs: Box::new(lhs),
                    rhs: Box::new(rhs),
                },
            },
            Self::LogicalXor { lhs, rhs } => match (lhs.constant_fold(), rhs.constant_fold()) {
                (Self::Constant(lhs), Self::Constant(rhs)) => Self::Constant(lhs ^ rhs),
                (Self::Constant(true), rhs) => Self::Not(Box::new(rhs)).constant_fold(),
                (Self::Constant(false), rhs) => rhs,
                (lhs, Self::Constant(true)) => Self::Not(Box::new(lhs)).constant_fold(),
                (lhs, Self::Constant(false)) => lhs,
                (Self::Not(lhs), Self::Not(rhs)) => Self::LogicalXor { lhs, rhs },
                (lhs, rhs) => Self::LogicalXor {
                    lhs: Box::new(lhs),
                    rhs: Box::new(rhs),
                },
            },
            Self::Likely(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value),
                expr => Self::Likely(Box::new(expr)),
            },
            Self::Unlikely(expr) => match expr.constant_fold() {
                Self::Constant(value) => Self::Constant(value),
                expr => Self::Unlikely(Box::new(expr)),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_bool(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::Bool,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Constant(_) => Purity::Pure,
            Self::Identifier(_) => Purity::MaybePure,
            Self::Not(expr) | Self::Likely(expr) | Self::Unlikely(expr) => expr.purity(),
            Self::Greater(expr)
            | Self::GreaterOrEqual(expr)
            | Self::Less(expr)
            | Self::LessOrEqual(expr)
            | Self::Equals(expr)
            | Self::NotEqual(expr) => expr.purity(),
            Self::LogicalAnd { lhs, rhs }
            | Self::LogicalOr { lhs, rhs }
            | Self::LogicalXor { lhs, rhs } => lhs.purity().min(rhs.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Constant(_) => (),
            Self::Identifier(name) => {
                set.insert(name.as_str());
            }
            Self::Not(expr) | Self::Likely(expr) | Self::Unlikely(expr) => expr.variables(set),
            Self::Greater(expr)
            | Self::GreaterOrEqual(expr)
            | Self::Less(expr)
            | Self::LessOrEqual(expr)
            | Self::Equals(expr)
            | Self::NotEqual(expr) => expr.variables(set),
            Self::LogicalAnd { lhs, rhs }
            | Self::LogicalOr { lhs, rhs }
            | Self::LogicalXor { lhs, rhs } => {
                lhs.variables(set);
                rhs.variables(set);
            }
        }
    }
}

impl From<ExpressionBool> for AnyExpression {
    fn from(expr: ExpressionBool) -> Self {
        Self::Bool(expr)
    }
}

#[derive(Clone)]
pub enum ExpressionFloatingException {
    Identifier(String),
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

impl TypedExpression for ExpressionFloatingException {
    fn parse(
        node: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        match AnyExpression::parse(node, variables, functions)? {
            AnyExpression::FloatingException(expr) => Some(expr),
            AnyExpression::Bool(_)
            | AnyExpression::F16(_)
            | AnyExpression::F32(_)
            | AnyExpression::F64(_)
            | AnyExpression::U16(_)
            | AnyExpression::U32(_)
            | AnyExpression::I32(_)
            | AnyExpression::U64(_)
            | AnyExpression::I64(_)
            | AnyExpression::U128(_)
            | AnyExpression::TableU16(_)
            | AnyExpression::TableU32(_)
            | AnyExpression::TableI32(_)
            | AnyExpression::TableU64(_)
            | AnyExpression::TableU128(_)
            | AnyExpression::TableF16(_)
            | AnyExpression::TableF32(_)
            | AnyExpression::TableF64(_) => None,
        }
    }

    fn constant_fold(self) -> Self {
        match self {
            Self::Identifier(_) => self,
            Self::FunctionCall { name, arguments } => Self::FunctionCall {
                name,
                arguments: arguments
                    .into_iter()
                    .map(AnyExpression::constant_fold)
                    .collect(),
            },
        }
    }

    fn map(self, mapper: &mut impl Mapper) -> Self {
        mapper.map_expression_floating_exception(self)
    }

    fn declare_variable(name: String) -> Option<VariableDeclaration> {
        Some(VariableDeclaration {
            name,
            ty: Type::FloatingException,
        })
    }

    fn declare_variable_like(&self, name: String) -> Option<VariableDeclaration> {
        Self::declare_variable(name)
    }

    fn identifier(name: String) -> Self {
        Self::Identifier(name)
    }

    fn identifier_like(&self, name: String) -> Self {
        Self::identifier(name)
    }

    fn purity(&self) -> Purity {
        match self {
            Self::Identifier(_) => Purity::MaybePure,
            Self::FunctionCall { .. } => Purity::Impure,
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::Identifier(name) => {
                set.insert(name.as_str());
            }
            Self::FunctionCall { arguments, .. } => {
                for arg in arguments {
                    arg.variables(set);
                }
            }
        }
    }
}

impl From<ExpressionFloatingException> for AnyExpression {
    fn from(expr: ExpressionFloatingException) -> Self {
        Self::FloatingException(expr)
    }
}

#[derive(Clone)]
pub enum Comparison {
    F16 {
        left: Box<ExpressionF16>,
        right: Box<ExpressionF16>,
    },
    F32 {
        left: Box<ExpressionF32>,
        right: Box<ExpressionF32>,
    },
    F64 {
        left: Box<ExpressionF64>,
        right: Box<ExpressionF64>,
    },
    U16 {
        left: Box<ExpressionU16>,
        right: Box<ExpressionU16>,
    },
    U32 {
        left: Box<ExpressionU32>,
        right: Box<ExpressionU32>,
    },
    I32 {
        left: Box<ExpressionI32>,
        right: Box<ExpressionI32>,
    },
    U64 {
        left: Box<ExpressionU64>,
        right: Box<ExpressionU64>,
    },
    I64 {
        left: Box<ExpressionI64>,
        right: Box<ExpressionI64>,
    },
    U128 {
        left: Box<ExpressionU128>,
        right: Box<ExpressionU128>,
    },
}

impl Comparison {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse(
        lhs: &Node<Expression>,
        rhs: &Node<Expression>,
        variables: &VecMap<String, Type>,
        functions: &VecMap<String, Function>,
    ) -> Option<Self> {
        let lhs = AnyExpression::parse(lhs, variables, functions)?;
        let rhs = AnyExpression::parse(rhs, variables, functions)?;

        match (lhs, rhs) {
            (AnyExpression::F16(lhs), AnyExpression::F16(rhs)) => Some(Self::F16 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::F16(lhs), AnyExpression::F32(rhs)) => Some(Self::F32 {
                left: Box::new(ExpressionF32::F32FromF16(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::F16(lhs), AnyExpression::I32(rhs)) => Some(Self::F16 {
                left: Box::new(lhs),
                right: Box::new(ExpressionF16::I32AsF16(Box::new(rhs))),
            }),
            (AnyExpression::F32(lhs), AnyExpression::F16(rhs)) => Some(Self::F32 {
                left: Box::new(lhs),
                right: Box::new(ExpressionF32::F32FromF16(Box::new(rhs))),
            }),
            (AnyExpression::F32(lhs), AnyExpression::F32(rhs)) => Some(Self::F32 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::F32(lhs), AnyExpression::F64(rhs)) => Some(Self::F64 {
                left: Box::new(ExpressionF64::F64FromF32(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::F32(lhs), AnyExpression::I32(rhs)) => Some(Self::F32 {
                left: Box::new(lhs),
                right: Box::new(ExpressionF32::I32AsF32(Box::new(rhs))),
            }),
            (AnyExpression::F64(lhs), AnyExpression::F32(rhs)) => Some(Self::F64 {
                left: Box::new(lhs),
                right: Box::new(ExpressionF64::F64FromF32(Box::new(rhs))),
            }),
            (AnyExpression::F64(lhs), AnyExpression::F64(rhs)) => Some(Self::F64 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::F64(lhs), AnyExpression::I32(rhs)) => Some(Self::F64 {
                left: Box::new(lhs),
                right: Box::new(ExpressionF64::F64FromI32(Box::new(rhs))),
            }),
            (AnyExpression::U16(lhs), AnyExpression::U16(rhs)) => Some(Self::U16 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::U16(lhs), AnyExpression::U32(rhs)) => Some(Self::U32 {
                left: Box::new(ExpressionU32::U32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::U16(lhs), AnyExpression::I32(rhs)) => Some(Self::I32 {
                left: Box::new(ExpressionI32::I32FromU16(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::U32(lhs), AnyExpression::U16(rhs)) => Some(Self::U32 {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::U32FromU16(Box::new(rhs))),
            }),
            (AnyExpression::U32(lhs), AnyExpression::U32(rhs)) => Some(Self::U32 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::U32(lhs), AnyExpression::I32(rhs)) => Some(Self::U32 {
                left: Box::new(lhs),
                right: Box::new(ExpressionU32::I32AsU32(Box::new(rhs))),
            }),
            (AnyExpression::I32(lhs), AnyExpression::F32(rhs)) => Some(Self::F32 {
                left: Box::new(ExpressionF32::I32AsF32(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::I32(lhs), AnyExpression::U16(rhs)) => Some(Self::I32 {
                left: Box::new(lhs),
                right: Box::new(ExpressionI32::I32FromU16(Box::new(rhs))),
            }),
            (AnyExpression::I32(lhs), AnyExpression::U32(rhs)) => Some(Self::U32 {
                left: Box::new(ExpressionU32::I32AsU32(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::I32(lhs), AnyExpression::I32(rhs)) => Some(Self::I32 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::I32(lhs), AnyExpression::I64(rhs)) => Some(Self::I64 {
                left: Box::new(ExpressionI64::I64FromI32(Box::new(lhs))),
                right: Box::new(rhs),
            }),
            (AnyExpression::U64(lhs), AnyExpression::U32(rhs)) => Some(Self::U64 {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::U64FromU32(Box::new(rhs))),
            }),
            (AnyExpression::U64(lhs), AnyExpression::I32(rhs)) => Some(Self::U64 {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I32AsU64(Box::new(rhs))),
            }),
            (AnyExpression::U64(lhs), AnyExpression::U64(rhs)) => Some(Self::U64 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::U64(lhs), AnyExpression::I64(rhs)) => Some(Self::U64 {
                left: Box::new(lhs),
                right: Box::new(ExpressionU64::I64AsU64(Box::new(rhs))),
            }),
            (AnyExpression::I64(lhs), AnyExpression::I32(rhs)) => Some(Self::I64 {
                left: Box::new(lhs),
                right: Box::new(ExpressionI64::I64FromI32(Box::new(rhs))),
            }),
            (AnyExpression::I64(lhs), AnyExpression::I64(rhs)) => Some(Self::I64 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            (AnyExpression::U128(lhs), AnyExpression::I32(rhs)) => Some(Self::U128 {
                left: Box::new(lhs),
                right: Box::new(ExpressionU128::I32AsU128(Box::new(rhs))),
            }),
            (AnyExpression::U128(lhs), AnyExpression::U128(rhs)) => Some(Self::U128 {
                left: Box::new(lhs),
                right: Box::new(rhs),
            }),
            _ => None,
        }
    }

    fn purity(&self) -> Purity {
        match self {
            Self::F16 { left, right } => left.purity().min(right.purity()),
            Self::F32 { left, right } => left.purity().min(right.purity()),
            Self::F64 { left, right } => left.purity().min(right.purity()),
            Self::U16 { left, right } => left.purity().min(right.purity()),
            Self::U32 { left, right } => left.purity().min(right.purity()),
            Self::I32 { left, right } => left.purity().min(right.purity()),
            Self::U64 { left, right } => left.purity().min(right.purity()),
            Self::I64 { left, right } => left.purity().min(right.purity()),
            Self::U128 { left, right } => left.purity().min(right.purity()),
        }
    }

    fn variables<'a>(&'a self, set: &mut VecSet<&'a str>) {
        match self {
            Self::F16 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::F32 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::F64 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::U16 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::U32 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::I32 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::U64 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::I64 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
            Self::U128 { left, right } => {
                left.variables(set);
                right.variables(set);
            }
        }
    }
}

impl VariableDeclaration {
    #[expect(clippy::too_many_lines)] // FIXME
    fn parse<T: TypedExpression>(
        node: &Node<Declaration>,
        variables: &mut VecMap<String, Type>,
        statements: &mut Vec<PortedStatement<T>>,
        functions: &VecMap<String, Function>,
    ) -> Option<()> {
        {
            let mut constants = VecMap::with_capacity(1);
            ConstantExpression::parse(node, &mut constants);
            if let Some((varname, constant)) = constants.pop() {
                if !constants.is_empty() {
                    return None;
                }

                match constant {
                    ConstantExpression::F16(value) => {
                        variables.insert(varname.clone(), Type::F16);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::F16,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::F16(ExpressionF16::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::F32(value) => {
                        variables.insert(varname.clone(), Type::F32);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::F32,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::F32(ExpressionF32::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::F64(value) => {
                        variables.insert(varname.clone(), Type::F64);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::F64,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::F64(ExpressionF64::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::U16(value) => {
                        variables.insert(varname.clone(), Type::U16);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U16,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U16(ExpressionU16::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::U32(value) => {
                        variables.insert(varname.clone(), Type::U32);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U32,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U32(ExpressionU32::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::I32(value) => {
                        variables.insert(varname.clone(), Type::I32);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::I32,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::I32(ExpressionI32::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::U64(value) => {
                        variables.insert(varname.clone(), Type::U64);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U64,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U64(ExpressionU64::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::I64(value) => {
                        variables.insert(varname.clone(), Type::I64);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::I64,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::I64(ExpressionI64::Constant(value))),
                            },
                        ));
                    }
                    ConstantExpression::U128(value) => {
                        variables.insert(varname.clone(), Type::U128);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U128,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U128(ExpressionU128::Constant(
                                    value,
                                ))),
                            },
                        ));
                    }
                    ConstantExpression::TableU16(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayU16 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayU16 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableU16(
                                    ExpressionTableU16::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableU32(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayU32 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayU32 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableU32(
                                    ExpressionTableU32::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableI32(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayI32 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayI32 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableI32(
                                    ExpressionTableI32::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableU64(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayU64 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayU64 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableU64(
                                    ExpressionTableU64::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableU128(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayU128 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayU128 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableU128(
                                    ExpressionTableU128::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableF16(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayF16 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayF16 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableF16(
                                    ExpressionTableF16::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableF32(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayF32 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayF32 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableF32(
                                    ExpressionTableF32::Constant(array),
                                )),
                            },
                        ));
                    }
                    ConstantExpression::TableF64(array) => {
                        variables.insert(
                            varname.clone(),
                            Type::ArrayF64 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        );
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::ArrayF64 {
                                shape: TableShapeVec::Array(Vec::from(array.shape())),
                            },
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::TableF64(
                                    ExpressionTableF64::Constant(array),
                                )),
                            },
                        ));
                    }
                }

                return Some(());
            }
        }

        // TODO: maybe we want to also handle const-ness here
        let (ty, r#const) = match node.node.specifiers.as_slice() {
            [
                Node {
                    node:
                        DeclarationSpecifier::StorageClass(Node {
                            node: StorageClassSpecifier::Static,
                            ..
                        }),
                    ..
                },
                Node {
                    node:
                        DeclarationSpecifier::TypeQualifier(Node {
                            node: TypeQualifier::Const,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                Node {
                    node:
                        DeclarationSpecifier::TypeQualifier(Node {
                            node: TypeQualifier::Const,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ] => (ty, true),
            [
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ]
            | [
                // TODO: can we really just ignore this volatile?
                Node {
                    node:
                        DeclarationSpecifier::TypeQualifier(Node {
                            node: TypeQualifier::Volatile,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
            ] => (ty, false),
            [
                // TODO: can we really just ignore this volatile?
                Node {
                    node:
                        DeclarationSpecifier::TypeQualifier(Node {
                            node: TypeQualifier::Volatile,
                            ..
                        }),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::TypeSpecifier(ty),
                    ..
                },
                Node {
                    node: DeclarationSpecifier::Extension(extensions),
                    ..
                },
            ] => {
                for extension in extensions {
                    match extension {
                        Node {
                            node:
                                Extension::Attribute(Attribute {
                                    name: Node { node: name, .. },
                                    arguments,
                                }),
                            ..
                        } if name == "unused" => (),
                        _ => return None,
                    }
                }
                (ty, false)
            }
            _ => return None,
        };

        let ty = Type::parse(ty)?;

        for Node {
            node:
                InitDeclarator {
                    declarator:
                        Node {
                            node:
                                Declarator {
                                    kind,
                                    derived,
                                    extensions,
                                },
                            ..
                        },
                    initializer,
                },
            ..
        } in node.node.declarators.as_slice()
        {
            let Node {
                node:
                    DeclaratorKind::Identifier(Node {
                        node: Identifier { name },
                        ..
                    }),
                ..
            } = kind
            else {
                return None;
            };

            let varname = String::from(name);

            if !extensions.is_empty() {
                return None;
            }

            if let [
                Node {
                    node: DerivedDeclarator::Pointer(qualifiers),
                    ..
                },
            ] = derived.as_slice()
            {
                if !qualifiers.is_empty() {
                    return None;
                }

                if !r#const {
                    return None;
                }

                match initializer {
                    Some(initializer) => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };

                        match AnyExpression::parse(initializer, variables, functions)? {
                            AnyExpression::Bool(_)
                            | AnyExpression::F16(_)
                            | AnyExpression::F32(_)
                            | AnyExpression::F64(_)
                            | AnyExpression::U16(_)
                            | AnyExpression::U32(_)
                            | AnyExpression::I32(_)
                            | AnyExpression::U64(_)
                            | AnyExpression::I64(_)
                            | AnyExpression::U128(_)
                            | AnyExpression::FloatingException(_) => {
                                return None;
                            }
                            AnyExpression::TableU16(expr) => {
                                let Type::U16 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayU16 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayU16 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableU16(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableU32(expr) => {
                                let Type::U32 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayU32 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayU32 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableU32(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableI32(expr) => {
                                let Type::I32 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayI32 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayI32 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableI32(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableU64(expr) => {
                                let Type::U64 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayU64 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayU64 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableU64(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableU128(expr) => {
                                let Type::U128 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayU128 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayU128 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableU128(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableF16(expr) => {
                                let Type::F16 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayF16 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayF16 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableF16(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableF32(expr) => {
                                let Type::F32 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayF32 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayF32 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableF32(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                            AnyExpression::TableF64(expr) => {
                                let Type::F64 = ty else {
                                    return None;
                                };

                                if expr.shape().ndim() != 1 {
                                    return None;
                                }

                                variables.insert(
                                    varname.clone(),
                                    Type::ArrayF64 {
                                        shape: expr.shape().into_vec(),
                                    },
                                );
                                statements.push(PortedStatement::VariableDeclaration(Self {
                                    name: varname.clone(),
                                    ty: Type::ArrayF64 {
                                        shape: expr.shape().into_vec(),
                                    },
                                }));
                                statements.push(PortedStatement::VariableAssignment(
                                    VariableAssignment::Normal {
                                        name: varname,
                                        expr: Box::new(AnyExpression::TableF64(
                                            expr.constant_fold(),
                                        )),
                                    },
                                ));
                            }
                        }
                    }
                    None => match ty {
                        Type::F16 => {
                            variables.insert(
                                varname.clone(),
                                Type::ArrayF16 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            );
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname,
                                ty: Type::ArrayF16 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            }));
                        }
                        Type::F32 => {
                            variables.insert(
                                varname.clone(),
                                Type::ArrayF32 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            );
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname,
                                ty: Type::ArrayF32 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            }));
                        }
                        Type::F64 => {
                            variables.insert(
                                varname.clone(),
                                Type::ArrayF64 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            );
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname,
                                ty: Type::ArrayF64 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            }));
                        }
                        Type::U16 => {
                            variables.insert(
                                varname.clone(),
                                Type::ArrayU16 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            );
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname,
                                ty: Type::ArrayU16 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            }));
                        }
                        Type::U32 => {
                            variables.insert(
                                varname.clone(),
                                Type::ArrayU32 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            );
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname,
                                ty: Type::ArrayU32 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            }));
                        }
                        Type::I32 => {
                            variables.insert(
                                varname.clone(),
                                Type::ArrayI32 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            );
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname,
                                ty: Type::ArrayI32 {
                                    shape: TableShapeVec::Slice(Vec::new()),
                                },
                            }));
                        }
                        _ => return None,
                    },
                }

                return Some(());
            }

            if !derived.is_empty()
                && let Some(shape) = ConstantExpression::parse_table_shape(derived.as_slice())
            {
                let Some(Node {
                    node: Initializer::List(initializers),
                    ..
                }) = initializer
                else {
                    return None;
                };

                let shape = match shape {
                    TableShapeVec::Slice(mut shape) => {
                        shape.insert(0, initializers.len());
                        shape
                    }
                    TableShapeVec::Array(shape) => shape,
                };

                let Type::F64 = ty else {
                    return None;
                };

                let mut array =
                    ndarray::Array::from_shape_fn(shape.clone(), |_| ExpressionF64::Constant(0.0));
                ConstantExpression::parse_dynamic_table_f64_initializer(
                    array.view_mut(),
                    initializers.as_slice(),
                    variables,
                    functions,
                )?;

                variables.insert(
                    varname.clone(),
                    Type::ArrayF64 {
                        shape: TableShapeVec::Array(shape.clone()),
                    },
                );
                statements.push(PortedStatement::VariableDeclaration(Self {
                    name: varname.clone(),
                    ty: Type::ArrayF64 {
                        shape: TableShapeVec::Array(shape),
                    },
                }));
                statements.push(PortedStatement::VariableAssignment(
                    VariableAssignment::Normal {
                        name: varname,
                        expr: Box::new(AnyExpression::TableF64(
                            ExpressionTableF64::Dynamic(array).constant_fold(),
                        )),
                    },
                ));
                return Some(());
            }

            if !derived.is_empty() {
                return None;
            }

            if let Some(initializer) = initializer {
                match &ty {
                    Type::Bool => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionBool::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::Bool);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::Bool,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::Bool(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::F16 => match initializer {
                        Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } => {
                            let expr = ExpressionF16::parse(initializer, variables, functions)?;
                            variables.insert(varname.clone(), Type::F16);
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname.clone(),
                                ty: Type::F16,
                            }));
                            statements.push(PortedStatement::VariableAssignment(
                                VariableAssignment::Normal {
                                    name: varname,
                                    expr: Box::new(AnyExpression::F16(expr.constant_fold())),
                                },
                            ));
                        }
                        Node {
                            node: Initializer::List(items),
                            ..
                        } => {
                            let [
                                Node {
                                    node:
                                        InitializerListItem {
                                            designation,
                                            initializer,
                                        },
                                    ..
                                },
                            ] = items.as_slice()
                            else {
                                return None;
                            };
                            let [
                                Node {
                                    node:
                                        Designator::Member(Node {
                                            node: Identifier { name },
                                            ..
                                        }),
                                    ..
                                },
                            ] = designation.as_slice()
                            else {
                                return None;
                            };
                            let Node {
                                node: Initializer::Expression(initializer),
                                ..
                            } = &**initializer
                            else {
                                return None;
                            };
                            match name.as_str() {
                                "f" => {
                                    let expr =
                                        ExpressionF16::parse(initializer, variables, functions)?;
                                    variables.insert(varname.clone(), Type::F16);
                                    statements.push(PortedStatement::VariableDeclaration(Self {
                                        name: varname.clone(),
                                        ty: Type::F16,
                                    }));
                                    statements.push(PortedStatement::VariableAssignment(
                                        VariableAssignment::Normal {
                                            name: varname,
                                            expr: Box::new(AnyExpression::F16(
                                                expr.constant_fold(),
                                            )),
                                        },
                                    ));
                                }
                                "u" => {
                                    let expr =
                                        ExpressionU16::parse(initializer, variables, functions)?;
                                    variables.insert(varname.clone(), Type::F16);
                                    statements.push(PortedStatement::VariableDeclaration(Self {
                                        name: varname.clone(),
                                        ty: Type::F16,
                                    }));
                                    statements.push(PortedStatement::VariableAssignment(
                                        VariableAssignment::Normal {
                                            name: varname,
                                            expr: Box::new(AnyExpression::F16(
                                                ExpressionF16::F16FromBits(Box::new(expr))
                                                    .constant_fold(),
                                            )),
                                        },
                                    ));
                                }
                                _ => return None,
                            }
                        }
                    },
                    Type::F32 => match initializer {
                        Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } => {
                            let expr = ExpressionF32::parse(initializer, variables, functions)?;
                            variables.insert(varname.clone(), Type::F32);
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname.clone(),
                                ty: Type::F32,
                            }));
                            statements.push(PortedStatement::VariableAssignment(
                                VariableAssignment::Normal {
                                    name: varname,
                                    expr: Box::new(AnyExpression::F32(expr.constant_fold())),
                                },
                            ));
                        }
                        Node {
                            node: Initializer::List(items),
                            ..
                        } => {
                            let [
                                Node {
                                    node:
                                        InitializerListItem {
                                            designation,
                                            initializer,
                                        },
                                    ..
                                },
                            ] = items.as_slice()
                            else {
                                return None;
                            };
                            let [
                                Node {
                                    node:
                                        Designator::Member(Node {
                                            node: Identifier { name },
                                            ..
                                        }),
                                    ..
                                },
                            ] = designation.as_slice()
                            else {
                                return None;
                            };
                            let Node {
                                node: Initializer::Expression(initializer),
                                ..
                            } = &**initializer
                            else {
                                return None;
                            };
                            match name.as_str() {
                                "f" => {
                                    let expr =
                                        ExpressionF32::parse(initializer, variables, functions)?;
                                    variables.insert(varname.clone(), Type::F32);
                                    statements.push(PortedStatement::VariableDeclaration(Self {
                                        name: varname.clone(),
                                        ty: Type::F32,
                                    }));
                                    statements.push(PortedStatement::VariableAssignment(
                                        VariableAssignment::Normal {
                                            name: varname,
                                            expr: Box::new(AnyExpression::F32(
                                                expr.constant_fold(),
                                            )),
                                        },
                                    ));
                                }
                                "u" => {
                                    let expr =
                                        ExpressionU32::parse(initializer, variables, functions)?;
                                    variables.insert(varname.clone(), Type::F32);
                                    statements.push(PortedStatement::VariableDeclaration(Self {
                                        name: varname.clone(),
                                        ty: Type::F32,
                                    }));
                                    statements.push(PortedStatement::VariableAssignment(
                                        VariableAssignment::Normal {
                                            name: varname,
                                            expr: Box::new(AnyExpression::F32(
                                                ExpressionF32::F32FromBits(Box::new(expr))
                                                    .constant_fold(),
                                            )),
                                        },
                                    ));
                                }
                                _ => return None,
                            }
                        }
                    },
                    Type::F64 => match initializer {
                        Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } => {
                            let expr = ExpressionF64::parse(initializer, variables, functions)?;
                            variables.insert(varname.clone(), Type::F64);
                            statements.push(PortedStatement::VariableDeclaration(Self {
                                name: varname.clone(),
                                ty: Type::F64,
                            }));
                            statements.push(PortedStatement::VariableAssignment(
                                VariableAssignment::Normal {
                                    name: varname,
                                    expr: Box::new(AnyExpression::F64(expr.constant_fold())),
                                },
                            ));
                        }
                        Node {
                            node: Initializer::List(items),
                            ..
                        } => {
                            let [
                                Node {
                                    node:
                                        InitializerListItem {
                                            designation,
                                            initializer,
                                        },
                                    ..
                                },
                            ] = items.as_slice()
                            else {
                                return None;
                            };
                            let [
                                Node {
                                    node:
                                        Designator::Member(Node {
                                            node: Identifier { name },
                                            ..
                                        }),
                                    ..
                                },
                            ] = designation.as_slice()
                            else {
                                return None;
                            };
                            let Node {
                                node: Initializer::Expression(initializer),
                                ..
                            } = &**initializer
                            else {
                                return None;
                            };
                            match name.as_str() {
                                "f" => {
                                    let expr =
                                        ExpressionF64::parse(initializer, variables, functions)?;
                                    variables.insert(varname.clone(), Type::F64);
                                    statements.push(PortedStatement::VariableDeclaration(Self {
                                        name: varname.clone(),
                                        ty: Type::F64,
                                    }));
                                    statements.push(PortedStatement::VariableAssignment(
                                        VariableAssignment::Normal {
                                            name: varname,
                                            expr: Box::new(AnyExpression::F64(
                                                expr.constant_fold(),
                                            )),
                                        },
                                    ));
                                }
                                "u" => {
                                    let expr =
                                        ExpressionU64::parse(initializer, variables, functions)?;
                                    variables.insert(varname.clone(), Type::F64);
                                    statements.push(PortedStatement::VariableDeclaration(Self {
                                        name: varname.clone(),
                                        ty: Type::F64,
                                    }));
                                    statements.push(PortedStatement::VariableAssignment(
                                        VariableAssignment::Normal {
                                            name: varname,
                                            expr: Box::new(AnyExpression::F64(
                                                ExpressionF64::F64FromBits(Box::new(expr))
                                                    .constant_fold(),
                                            )),
                                        },
                                    ));
                                }
                                _ => return None,
                            }
                        }
                    },
                    Type::U16 => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionU16::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::U16);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U16,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U16(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::U32 => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionU32::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::U32);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U32,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U32(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::I32 => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionI32::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::I32);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::I32,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::I32(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::U64 => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionU64::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::U64);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U64,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U64(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::I64 => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionI64::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::I64);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::I64,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::I64(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::U128 => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr = ExpressionU128::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::U128);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::U128,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::U128(expr.constant_fold())),
                            },
                        ));
                    }
                    Type::FloatingException => {
                        let Node {
                            node: Initializer::Expression(initializer),
                            ..
                        } = initializer
                        else {
                            return None;
                        };
                        let expr =
                            ExpressionFloatingException::parse(initializer, variables, functions)?;
                        variables.insert(varname.clone(), Type::FloatingException);
                        statements.push(PortedStatement::VariableDeclaration(Self {
                            name: varname.clone(),
                            ty: Type::FloatingException,
                        }));
                        statements.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: varname,
                                expr: Box::new(AnyExpression::FloatingException(
                                    expr.constant_fold(),
                                )),
                            },
                        ));
                    }
                    Type::ArrayU16 { .. }
                    | Type::ArrayU32 { .. }
                    | Type::ArrayI32 { .. }
                    | Type::ArrayU64 { .. }
                    | Type::ArrayU128 { .. }
                    | Type::ArrayF16 { .. }
                    | Type::ArrayF32 { .. }
                    | Type::ArrayF64 { .. }
                    | Type::Out(_) => {
                        return None;
                    }
                }
            } else {
                variables.insert(varname.clone(), ty.clone());
                statements.push(PortedStatement::VariableDeclaration(Self {
                    name: varname,
                    ty: ty.clone(),
                }));
            }
        }

        Some(())
    }
}

pub trait Mapper: Sized {
    fn map_port(&mut self, port: Port) -> Port {
        let Port {
            constants,
            functions,
        } = port;

        Port {
            constants: self.map_constants(constants),
            functions: self.map_functions(functions),
        }
    }

    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_constant_expression(&mut self, constant: ConstantExpression) -> ConstantExpression {
        constant
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_function(&mut self, name: &str, function: Function) -> Function {
        match function {
            Function::Unit {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_unit_function(name, parameters, statements);
                Function::Unit {
                    parameters,
                    statements,
                }
            }
            Function::F16 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_f16_function(name, parameters, statements);
                Function::F16 {
                    parameters,
                    statements,
                }
            }
            Function::F32 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_f32_function(name, parameters, statements);
                Function::F32 {
                    parameters,
                    statements,
                }
            }
            Function::F64 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_f64_function(name, parameters, statements);
                Function::F64 {
                    parameters,
                    statements,
                }
            }
            Function::U16 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_u16_function(name, parameters, statements);
                Function::U16 {
                    parameters,
                    statements,
                }
            }
            Function::U32 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_u32_function(name, parameters, statements);
                Function::U32 {
                    parameters,
                    statements,
                }
            }
            Function::I32 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_i32_function(name, parameters, statements);
                Function::I32 {
                    parameters,
                    statements,
                }
            }
            Function::U64 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_u64_function(name, parameters, statements);
                Function::U64 {
                    parameters,
                    statements,
                }
            }
            Function::I64 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_i64_function(name, parameters, statements);
                Function::I64 {
                    parameters,
                    statements,
                }
            }
            Function::U128 {
                parameters,
                statements,
            } => {
                let (parameters, statements) = self.map_u128_function(name, parameters, statements);
                Function::U128 {
                    parameters,
                    statements,
                }
            }
            Function::FloatingException {
                parameters,
                statements,
            } => {
                let (parameters, statements) =
                    self.map_floating_exception_function(name, parameters, statements);
                Function::FloatingException {
                    parameters,
                    statements,
                }
            }
        }
    }

    fn map_unit_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionUnit>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionUnit>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_f16_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionF16>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionF16>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_f32_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionF32>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionF32>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_f64_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionF64>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionF64>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_u16_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU16>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionU16>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_u32_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU32>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionU32>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_i32_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionI32>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionI32>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_u64_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU64>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionU64>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_i64_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionI64>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionI64>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_u128_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionU128>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<ExpressionU128>>) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_floating_exception_function(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<ExpressionFloatingException>>,
    ) -> (
        VecMap<String, Type>,
        Vec<PortedStatement<ExpressionFloatingException>>,
    ) {
        self.map_typed_function(name, parameters, statements)
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        let _ = name;
        (
            self.map_parameters(name, parameters),
            self.map_scoped_statements(statements),
        )
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (name, self.map_type(r#type)))
            .collect()
    }

    fn map_type(&mut self, r#type: Type) -> Type {
        r#type
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect()
    }

    fn map_statement<T: TypedExpression>(
        &mut self,
        statement: PortedStatement<T>,
    ) -> PortedStatement<T> {
        match statement {
            PortedStatement::Noop => self.map_noop(),
            PortedStatement::VariableDeclaration(declaration) => {
                self.map_variable_declaration(declaration)
            }
            PortedStatement::VariableAssignment(assignment) => {
                self.map_variable_assignment(assignment)
            }
            PortedStatement::Scope(statements) => self.map_scope(statements),
            PortedStatement::If {
                condition,
                then,
                r#else,
            } => self.map_if_statement(*condition, then, r#else),
            PortedStatement::Return(expression) => self.map_return(*expression),
            PortedStatement::MatchI32 { expression, cases } => {
                self.map_match_i32(*expression, cases)
            }
            PortedStatement::Loop(body) => self.map_loop(body),
            PortedStatement::FunctionCall { name, arguments } => {
                self.map_function_call_statement(name, arguments)
            }
            PortedStatement::Print { format, arguments } => self.map_print(format, arguments),
            PortedStatement::Break => self.map_break(),
            PortedStatement::Panic => self.map_panic(),
        }
    }

    fn map_noop<T: TypedExpression>(&mut self) -> PortedStatement<T> {
        PortedStatement::Noop
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        PortedStatement::VariableDeclaration(declaration)
    }

    fn map_variable_assignment<T: TypedExpression>(
        &mut self,
        assignment: VariableAssignment,
    ) -> PortedStatement<T> {
        match assignment {
            VariableAssignment::Normal { name, expr } => {
                let (name, expr) = self.map_any_assignment(name, *expr);
                PortedStatement::VariableAssignment(VariableAssignment::Normal {
                    name,
                    expr: Box::new(expr),
                })
            }
            VariableAssignment::Out { name, expr } => {
                let (name, expr) = self.map_any_assignment(name, *expr);
                PortedStatement::VariableAssignment(VariableAssignment::Out {
                    name,
                    expr: Box::new(expr),
                })
            }
        }
    }

    fn map_any_assignment(
        &mut self,
        name: String,
        expression: AnyExpression,
    ) -> (String, AnyExpression) {
        (
            self.map_any_identifier(name),
            self.map_any_expression(expression),
        )
    }

    fn map_scope<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        PortedStatement::Scope(self.map_scoped_statements(statements))
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        PortedStatement::If {
            condition: Box::new(self.map_expression_bool(condition)),
            then: self.map_scoped_statements(then),
            r#else: r#else.map(|r#else| self.map_scoped_statements(r#else)),
        }
    }

    fn map_return<T: TypedExpression>(&mut self, expression: T) -> PortedStatement<T> {
        PortedStatement::Return(Box::new(expression.map(self)))
    }

    fn map_match_i32<T: TypedExpression>(
        &mut self,
        expression: ExpressionI32,
        cases: VecMap<Option<i32>, Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        PortedStatement::MatchI32 {
            expression: Box::new(self.map_expression_i32(expression)),
            cases: cases
                .into_iter()
                .map(|(case, statements)| (case, self.map_scoped_statements(statements)))
                .collect(),
        }
    }

    fn map_loop<T: TypedExpression>(
        &mut self,
        body: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        PortedStatement::Loop(self.map_scoped_statements(body))
    }

    fn map_function_call_statement<T: TypedExpression>(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> PortedStatement<T> {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        PortedStatement::FunctionCall { name, arguments }
    }

    fn map_any_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> (String, Vec<AnyExpression>) {
        (
            name,
            arguments
                .into_iter()
                .map(|argument| self.map_any_expression(argument))
                .collect(),
        )
    }

    fn map_print<T: TypedExpression>(
        &mut self,
        format: Vec<String>,
        arguments: Vec<AnyExpression>,
    ) -> PortedStatement<T> {
        PortedStatement::Print {
            format,
            arguments: arguments
                .into_iter()
                .map(|argument| self.map_any_expression(argument))
                .collect(),
        }
    }

    fn map_break<T: TypedExpression>(&mut self) -> PortedStatement<T> {
        PortedStatement::Break
    }

    fn map_panic<T: TypedExpression>(&mut self) -> PortedStatement<T> {
        PortedStatement::Panic
    }

    fn map_any_expression(&mut self, expression: AnyExpression) -> AnyExpression {
        match expression {
            AnyExpression::Bool(expression) => {
                AnyExpression::Bool(self.map_expression_bool(expression))
            }
            AnyExpression::F16(expression) => {
                AnyExpression::F16(self.map_expression_f16(expression))
            }
            AnyExpression::F32(expression) => {
                AnyExpression::F32(self.map_expression_f32(expression))
            }
            AnyExpression::F64(expression) => {
                AnyExpression::F64(self.map_expression_f64(expression))
            }
            AnyExpression::U16(expression) => {
                AnyExpression::U16(self.map_expression_u16(expression))
            }
            AnyExpression::U32(expression) => {
                AnyExpression::U32(self.map_expression_u32(expression))
            }
            AnyExpression::I32(expression) => {
                AnyExpression::I32(self.map_expression_i32(expression))
            }
            AnyExpression::U64(expression) => {
                AnyExpression::U64(self.map_expression_u64(expression))
            }
            AnyExpression::I64(expression) => {
                AnyExpression::I64(self.map_expression_i64(expression))
            }
            AnyExpression::U128(expression) => {
                AnyExpression::U128(self.map_expression_u128(expression))
            }
            AnyExpression::TableF16(expression) => {
                AnyExpression::TableF16(self.map_expression_table_f16(expression))
            }
            AnyExpression::TableF32(expression) => {
                AnyExpression::TableF32(self.map_expression_table_f32(expression))
            }
            AnyExpression::TableF64(expression) => {
                AnyExpression::TableF64(self.map_expression_table_f64(expression))
            }
            AnyExpression::TableU16(expression) => {
                AnyExpression::TableU16(self.map_expression_table_u16(expression))
            }
            AnyExpression::TableU32(expression) => {
                AnyExpression::TableU32(self.map_expression_table_u32(expression))
            }
            AnyExpression::TableI32(expression) => {
                AnyExpression::TableI32(self.map_expression_table_i32(expression))
            }
            AnyExpression::TableU64(expression) => {
                AnyExpression::TableU64(self.map_expression_table_u64(expression))
            }
            AnyExpression::TableU128(expression) => {
                AnyExpression::TableU128(self.map_expression_table_u128(expression))
            }
            AnyExpression::FloatingException(expression) => {
                AnyExpression::FloatingException(self.map_expression_floating_exception(expression))
            }
        }
    }

    fn map_expression_unit(&mut self, expression: ExpressionUnit) -> ExpressionUnit {
        match expression {
            ExpressionUnit::Unit => self.map_expression_unit_unit(),
            ExpressionUnit::FunctionCall { name, arguments } => {
                self.map_expression_unit_function_call(name, arguments)
            }
        }
    }

    fn map_expression_unit_unit(&mut self) -> ExpressionUnit {
        ExpressionUnit::Unit
    }

    fn map_expression_unit_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionUnit {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionUnit::FunctionCall { name, arguments }
    }

    fn map_expression_bool(&mut self, expression: ExpressionBool) -> ExpressionBool {
        match expression {
            ExpressionBool::Constant(value) => self.map_expression_bool_constant(value),
            ExpressionBool::Identifier(name) => self.map_expression_bool_identifier(name),
            ExpressionBool::Not(expr) => self.map_expression_bool_not(*expr),
            ExpressionBool::Greater(comparison) => self.map_expression_bool_greater(comparison),
            ExpressionBool::GreaterOrEqual(comparison) => {
                self.map_expression_bool_greater_or_equal(comparison)
            }
            ExpressionBool::Less(comparison) => self.map_expression_bool_less(comparison),
            ExpressionBool::LessOrEqual(comparison) => {
                self.map_expression_bool_less_or_equal(comparison)
            }
            ExpressionBool::Equals(comparison) => self.map_expression_bool_equals(comparison),
            ExpressionBool::NotEqual(comparison) => self.map_expression_bool_not_equal(comparison),
            ExpressionBool::LogicalAnd { lhs, rhs } => {
                self.map_expression_bool_logical_and(*lhs, *rhs)
            }
            ExpressionBool::LogicalOr { lhs, rhs } => {
                self.map_expression_bool_logical_or(*lhs, *rhs)
            }
            ExpressionBool::LogicalXor { lhs, rhs } => {
                self.map_expression_bool_logical_xor(*lhs, *rhs)
            }
            ExpressionBool::Likely(expr) => self.map_expression_bool_likely(*expr),
            ExpressionBool::Unlikely(expr) => self.map_expression_bool_unlikely(*expr),
        }
    }

    fn map_expression_bool_constant(&mut self, value: bool) -> ExpressionBool {
        ExpressionBool::Constant(value)
    }

    fn map_expression_bool_identifier(&mut self, name: String) -> ExpressionBool {
        ExpressionBool::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_bool_not(&mut self, expr: ExpressionBool) -> ExpressionBool {
        ExpressionBool::Not(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_bool_greater(&mut self, comparison: Comparison) -> ExpressionBool {
        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::Greater(Comparison::F16 {
                left: Box::new(self.map_expression_f16(*left)),
                right: Box::new(self.map_expression_f16(*right)),
            }),
            Comparison::F32 { left, right } => ExpressionBool::Greater(Comparison::F32 {
                left: Box::new(self.map_expression_f32(*left)),
                right: Box::new(self.map_expression_f32(*right)),
            }),
            Comparison::F64 { left, right } => ExpressionBool::Greater(Comparison::F64 {
                left: Box::new(self.map_expression_f64(*left)),
                right: Box::new(self.map_expression_f64(*right)),
            }),
            Comparison::U16 { left, right } => ExpressionBool::Greater(Comparison::U16 {
                left: Box::new(self.map_expression_u16(*left)),
                right: Box::new(self.map_expression_u16(*right)),
            }),
            Comparison::U32 { left, right } => ExpressionBool::Greater(Comparison::U32 {
                left: Box::new(self.map_expression_u32(*left)),
                right: Box::new(self.map_expression_u32(*right)),
            }),
            Comparison::I32 { left, right } => ExpressionBool::Greater(Comparison::I32 {
                left: Box::new(self.map_expression_i32(*left)),
                right: Box::new(self.map_expression_i32(*right)),
            }),
            Comparison::U64 { left, right } => ExpressionBool::Greater(Comparison::U64 {
                left: Box::new(self.map_expression_u64(*left)),
                right: Box::new(self.map_expression_u64(*right)),
            }),
            Comparison::I64 { left, right } => ExpressionBool::Greater(Comparison::I64 {
                left: Box::new(self.map_expression_i64(*left)),
                right: Box::new(self.map_expression_i64(*right)),
            }),
            Comparison::U128 { left, right } => ExpressionBool::Greater(Comparison::U128 {
                left: Box::new(self.map_expression_u128(*left)),
                right: Box::new(self.map_expression_u128(*right)),
            }),
        }
    }

    fn map_expression_bool_greater_or_equal(&mut self, comparison: Comparison) -> ExpressionBool {
        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::F16 {
                left: Box::new(self.map_expression_f16(*left)),
                right: Box::new(self.map_expression_f16(*right)),
            }),
            Comparison::F32 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::F32 {
                left: Box::new(self.map_expression_f32(*left)),
                right: Box::new(self.map_expression_f32(*right)),
            }),
            Comparison::F64 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::F64 {
                left: Box::new(self.map_expression_f64(*left)),
                right: Box::new(self.map_expression_f64(*right)),
            }),
            Comparison::U16 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U16 {
                left: Box::new(self.map_expression_u16(*left)),
                right: Box::new(self.map_expression_u16(*right)),
            }),
            Comparison::U32 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U32 {
                left: Box::new(self.map_expression_u32(*left)),
                right: Box::new(self.map_expression_u32(*right)),
            }),
            Comparison::I32 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::I32 {
                left: Box::new(self.map_expression_i32(*left)),
                right: Box::new(self.map_expression_i32(*right)),
            }),
            Comparison::U64 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U64 {
                left: Box::new(self.map_expression_u64(*left)),
                right: Box::new(self.map_expression_u64(*right)),
            }),
            Comparison::I64 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::I64 {
                left: Box::new(self.map_expression_i64(*left)),
                right: Box::new(self.map_expression_i64(*right)),
            }),
            Comparison::U128 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U128 {
                left: Box::new(self.map_expression_u128(*left)),
                right: Box::new(self.map_expression_u128(*right)),
            }),
        }
    }

    fn map_expression_bool_less(&mut self, comparison: Comparison) -> ExpressionBool {
        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::Less(Comparison::F16 {
                left: Box::new(self.map_expression_f16(*left)),
                right: Box::new(self.map_expression_f16(*right)),
            }),
            Comparison::F32 { left, right } => ExpressionBool::Less(Comparison::F32 {
                left: Box::new(self.map_expression_f32(*left)),
                right: Box::new(self.map_expression_f32(*right)),
            }),
            Comparison::F64 { left, right } => ExpressionBool::Less(Comparison::F64 {
                left: Box::new(self.map_expression_f64(*left)),
                right: Box::new(self.map_expression_f64(*right)),
            }),
            Comparison::U16 { left, right } => ExpressionBool::Less(Comparison::U16 {
                left: Box::new(self.map_expression_u16(*left)),
                right: Box::new(self.map_expression_u16(*right)),
            }),
            Comparison::U32 { left, right } => ExpressionBool::Less(Comparison::U32 {
                left: Box::new(self.map_expression_u32(*left)),
                right: Box::new(self.map_expression_u32(*right)),
            }),
            Comparison::I32 { left, right } => ExpressionBool::Less(Comparison::I32 {
                left: Box::new(self.map_expression_i32(*left)),
                right: Box::new(self.map_expression_i32(*right)),
            }),
            Comparison::U64 { left, right } => ExpressionBool::Less(Comparison::U64 {
                left: Box::new(self.map_expression_u64(*left)),
                right: Box::new(self.map_expression_u64(*right)),
            }),
            Comparison::I64 { left, right } => ExpressionBool::Less(Comparison::I64 {
                left: Box::new(self.map_expression_i64(*left)),
                right: Box::new(self.map_expression_i64(*right)),
            }),
            Comparison::U128 { left, right } => ExpressionBool::Less(Comparison::U128 {
                left: Box::new(self.map_expression_u128(*left)),
                right: Box::new(self.map_expression_u128(*right)),
            }),
        }
    }

    fn map_expression_bool_less_or_equal(&mut self, comparison: Comparison) -> ExpressionBool {
        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::LessOrEqual(Comparison::F16 {
                left: Box::new(self.map_expression_f16(*left)),
                right: Box::new(self.map_expression_f16(*right)),
            }),
            Comparison::F32 { left, right } => ExpressionBool::LessOrEqual(Comparison::F32 {
                left: Box::new(self.map_expression_f32(*left)),
                right: Box::new(self.map_expression_f32(*right)),
            }),
            Comparison::F64 { left, right } => ExpressionBool::LessOrEqual(Comparison::F64 {
                left: Box::new(self.map_expression_f64(*left)),
                right: Box::new(self.map_expression_f64(*right)),
            }),
            Comparison::U16 { left, right } => ExpressionBool::LessOrEqual(Comparison::U16 {
                left: Box::new(self.map_expression_u16(*left)),
                right: Box::new(self.map_expression_u16(*right)),
            }),
            Comparison::U32 { left, right } => ExpressionBool::LessOrEqual(Comparison::U32 {
                left: Box::new(self.map_expression_u32(*left)),
                right: Box::new(self.map_expression_u32(*right)),
            }),
            Comparison::I32 { left, right } => ExpressionBool::LessOrEqual(Comparison::I32 {
                left: Box::new(self.map_expression_i32(*left)),
                right: Box::new(self.map_expression_i32(*right)),
            }),
            Comparison::U64 { left, right } => ExpressionBool::LessOrEqual(Comparison::U64 {
                left: Box::new(self.map_expression_u64(*left)),
                right: Box::new(self.map_expression_u64(*right)),
            }),
            Comparison::I64 { left, right } => ExpressionBool::LessOrEqual(Comparison::I64 {
                left: Box::new(self.map_expression_i64(*left)),
                right: Box::new(self.map_expression_i64(*right)),
            }),
            Comparison::U128 { left, right } => ExpressionBool::LessOrEqual(Comparison::U128 {
                left: Box::new(self.map_expression_u128(*left)),
                right: Box::new(self.map_expression_u128(*right)),
            }),
        }
    }

    fn map_expression_bool_equals(&mut self, comparison: Comparison) -> ExpressionBool {
        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::Equals(Comparison::F16 {
                left: Box::new(self.map_expression_f16(*left)),
                right: Box::new(self.map_expression_f16(*right)),
            }),
            Comparison::F32 { left, right } => ExpressionBool::Equals(Comparison::F32 {
                left: Box::new(self.map_expression_f32(*left)),
                right: Box::new(self.map_expression_f32(*right)),
            }),
            Comparison::F64 { left, right } => ExpressionBool::Equals(Comparison::F64 {
                left: Box::new(self.map_expression_f64(*left)),
                right: Box::new(self.map_expression_f64(*right)),
            }),
            Comparison::U16 { left, right } => ExpressionBool::Equals(Comparison::U16 {
                left: Box::new(self.map_expression_u16(*left)),
                right: Box::new(self.map_expression_u16(*right)),
            }),
            Comparison::U32 { left, right } => ExpressionBool::Equals(Comparison::U32 {
                left: Box::new(self.map_expression_u32(*left)),
                right: Box::new(self.map_expression_u32(*right)),
            }),
            Comparison::I32 { left, right } => ExpressionBool::Equals(Comparison::I32 {
                left: Box::new(self.map_expression_i32(*left)),
                right: Box::new(self.map_expression_i32(*right)),
            }),
            Comparison::U64 { left, right } => ExpressionBool::Equals(Comparison::U64 {
                left: Box::new(self.map_expression_u64(*left)),
                right: Box::new(self.map_expression_u64(*right)),
            }),
            Comparison::I64 { left, right } => ExpressionBool::Equals(Comparison::I64 {
                left: Box::new(self.map_expression_i64(*left)),
                right: Box::new(self.map_expression_i64(*right)),
            }),
            Comparison::U128 { left, right } => ExpressionBool::Equals(Comparison::U128 {
                left: Box::new(self.map_expression_u128(*left)),
                right: Box::new(self.map_expression_u128(*right)),
            }),
        }
    }

    fn map_expression_bool_not_equal(&mut self, comparison: Comparison) -> ExpressionBool {
        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::NotEqual(Comparison::F16 {
                left: Box::new(self.map_expression_f16(*left)),
                right: Box::new(self.map_expression_f16(*right)),
            }),
            Comparison::F32 { left, right } => ExpressionBool::NotEqual(Comparison::F32 {
                left: Box::new(self.map_expression_f32(*left)),
                right: Box::new(self.map_expression_f32(*right)),
            }),
            Comparison::F64 { left, right } => ExpressionBool::NotEqual(Comparison::F64 {
                left: Box::new(self.map_expression_f64(*left)),
                right: Box::new(self.map_expression_f64(*right)),
            }),
            Comparison::U16 { left, right } => ExpressionBool::NotEqual(Comparison::U16 {
                left: Box::new(self.map_expression_u16(*left)),
                right: Box::new(self.map_expression_u16(*right)),
            }),
            Comparison::U32 { left, right } => ExpressionBool::NotEqual(Comparison::U32 {
                left: Box::new(self.map_expression_u32(*left)),
                right: Box::new(self.map_expression_u32(*right)),
            }),
            Comparison::I32 { left, right } => ExpressionBool::NotEqual(Comparison::I32 {
                left: Box::new(self.map_expression_i32(*left)),
                right: Box::new(self.map_expression_i32(*right)),
            }),
            Comparison::U64 { left, right } => ExpressionBool::NotEqual(Comparison::U64 {
                left: Box::new(self.map_expression_u64(*left)),
                right: Box::new(self.map_expression_u64(*right)),
            }),
            Comparison::I64 { left, right } => ExpressionBool::NotEqual(Comparison::I64 {
                left: Box::new(self.map_expression_i64(*left)),
                right: Box::new(self.map_expression_i64(*right)),
            }),
            Comparison::U128 { left, right } => ExpressionBool::NotEqual(Comparison::U128 {
                left: Box::new(self.map_expression_u128(*left)),
                right: Box::new(self.map_expression_u128(*right)),
            }),
        }
    }

    fn map_expression_bool_logical_and(
        &mut self,
        lhs: ExpressionBool,
        rhs: ExpressionBool,
    ) -> ExpressionBool {
        ExpressionBool::LogicalAnd {
            lhs: Box::new(self.map_expression_bool(lhs)),
            rhs: Box::new(self.map_expression_bool(rhs)),
        }
    }

    fn map_expression_bool_logical_or(
        &mut self,
        lhs: ExpressionBool,
        rhs: ExpressionBool,
    ) -> ExpressionBool {
        ExpressionBool::LogicalOr {
            lhs: Box::new(self.map_expression_bool(lhs)),
            rhs: Box::new(self.map_expression_bool(rhs)),
        }
    }

    fn map_expression_bool_logical_xor(
        &mut self,
        lhs: ExpressionBool,
        rhs: ExpressionBool,
    ) -> ExpressionBool {
        ExpressionBool::LogicalXor {
            lhs: Box::new(self.map_expression_bool(lhs)),
            rhs: Box::new(self.map_expression_bool(rhs)),
        }
    }

    fn map_expression_bool_likely(&mut self, expr: ExpressionBool) -> ExpressionBool {
        ExpressionBool::Likely(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_bool_unlikely(&mut self, expr: ExpressionBool) -> ExpressionBool {
        ExpressionBool::Unlikely(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_f16(&mut self, expression: ExpressionF16) -> ExpressionF16 {
        match expression {
            ExpressionF16::Constant(value) => self.map_expression_f16_constant(value),
            ExpressionF16::Identifier(name) => self.map_expression_f16_identifier(name),
            ExpressionF16::F16FromBits(expr) => self.map_expression_f16_from_bits(*expr),
            ExpressionF16::F32AsF16(expr) => self.map_expression_f32_as_f16(*expr),
            ExpressionF16::F64AsF16(expr) => self.map_expression_f64_as_f16(*expr),
            ExpressionF16::I32AsF16(expr) => self.map_expression_i32_as_f16(*expr),
            ExpressionF16::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_f16_conditional(*condition, *then, *r#else),
            ExpressionF16::Add { left, right } => self.map_expression_f16_add(*left, *right),
            ExpressionF16::Subtract { left, right } => {
                self.map_expression_f16_subtract(*left, *right)
            }
            ExpressionF16::Multiply { left, right } => {
                self.map_expression_f16_multiply(*left, *right)
            }
            ExpressionF16::Divide { left, right } => self.map_expression_f16_divide(*left, *right),
            ExpressionF16::Index { table, index } => self.map_expression_f16_index(*table, *index),
            ExpressionF16::Negate(expr) => self.map_expression_f16_negate(*expr),
            ExpressionF16::FunctionCall { name, arguments } => {
                self.map_expression_f16_function_call(name, arguments)
            }
        }
    }

    fn map_expression_f16_constant(&mut self, value: f16) -> ExpressionF16 {
        ExpressionF16::Constant(value)
    }

    fn map_expression_f16_identifier(&mut self, name: String) -> ExpressionF16 {
        ExpressionF16::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_f16_from_bits(&mut self, expr: ExpressionU16) -> ExpressionF16 {
        ExpressionF16::F16FromBits(Box::new(self.map_expression_u16(expr)))
    }

    fn map_expression_f32_as_f16(&mut self, expr: ExpressionF32) -> ExpressionF16 {
        ExpressionF16::F32AsF16(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f64_as_f16(&mut self, expr: ExpressionF64) -> ExpressionF16 {
        ExpressionF16::F64AsF16(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_i32_as_f16(&mut self, expr: ExpressionI32) -> ExpressionF16 {
        ExpressionF16::I32AsF16(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_f16_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF16,
        r#else: ExpressionF16,
    ) -> ExpressionF16 {
        ExpressionF16::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_f16(then)),
            r#else: Box::new(self.map_expression_f16(r#else)),
        }
    }

    fn map_expression_f16_add(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        ExpressionF16::Add {
            left: Box::new(self.map_expression_f16(left)),
            right: Box::new(self.map_expression_f16(right)),
        }
    }

    fn map_expression_f16_subtract(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        ExpressionF16::Subtract {
            left: Box::new(self.map_expression_f16(left)),
            right: Box::new(self.map_expression_f16(right)),
        }
    }

    fn map_expression_f16_multiply(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        ExpressionF16::Multiply {
            left: Box::new(self.map_expression_f16(left)),
            right: Box::new(self.map_expression_f16(right)),
        }
    }

    fn map_expression_f16_divide(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        ExpressionF16::Divide {
            left: Box::new(self.map_expression_f16(left)),
            right: Box::new(self.map_expression_f16(right)),
        }
    }

    fn map_expression_f16_index(
        &mut self,
        table: ExpressionTableF16,
        index: ExpressionUsize,
    ) -> ExpressionF16 {
        ExpressionF16::Index {
            table: Box::new(self.map_expression_table_f16(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_f16_negate(&mut self, expr: ExpressionF16) -> ExpressionF16 {
        ExpressionF16::Negate(Box::new(self.map_expression_f16(expr)))
    }

    fn map_expression_f16_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionF16 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionF16::FunctionCall { name, arguments }
    }

    fn map_expression_f32(&mut self, expression: ExpressionF32) -> ExpressionF32 {
        match expression {
            ExpressionF32::Constant(value) => self.map_expression_f32_constant(value),
            ExpressionF32::Identifier(name) => self.map_expression_f32_identifier(name),
            ExpressionF32::F32FromBits(expr) => self.map_expression_f32_from_bits(*expr),
            ExpressionF32::F32FromF16(expr) => self.map_expression_f32_from_f16(*expr),
            ExpressionF32::F64AsF32(expr) => self.map_expression_f64_as_f32(*expr),
            ExpressionF32::U32AsF32(expr) => self.map_expression_u32_as_f32(*expr),
            ExpressionF32::I32AsF32(expr) => self.map_expression_i32_as_f32(*expr),
            ExpressionF32::I64AsF32(expr) => self.map_expression_i64_as_f32(*expr),
            ExpressionF32::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_f32_conditional(*condition, *then, *r#else),
            ExpressionF32::Add { left, right } => self.map_expression_f32_add(*left, *right),
            ExpressionF32::Subtract { left, right } => {
                self.map_expression_f32_subtract(*left, *right)
            }
            ExpressionF32::Multiply { left, right } => {
                self.map_expression_f32_multiply(*left, *right)
            }
            ExpressionF32::Divide { left, right } => self.map_expression_f32_divide(*left, *right),
            ExpressionF32::FusedMultiplyAdd { a, b, c } => {
                self.map_expression_f32_fused_multiply_add(*a, *b, *c)
            }
            ExpressionF32::Copysign { left, right } => {
                self.map_expression_f32_copysign(*left, *right)
            }
            ExpressionF32::FMin { left, right } => self.map_expression_f32_fmin(*left, *right),
            ExpressionF32::FMax { left, right } => self.map_expression_f32_fmax(*left, *right),
            ExpressionF32::Negate(expr) => self.map_expression_f32_negate(*expr),
            ExpressionF32::Sqrt(expr) => self.map_expression_f32_sqrt(*expr),
            ExpressionF32::Abs(expr) => self.map_expression_f32_abs(*expr),
            ExpressionF32::Floor(expr) => self.map_expression_f32_floor(*expr),
            ExpressionF32::RoundTiesEven(expr) => self.map_expression_f32_round_ties_even(*expr),
            ExpressionF32::RoundTiesAwayFromZero(expr) => {
                self.map_expression_f32_round_ties_away_from_zero(*expr)
            }
            ExpressionF32::Index { table, index } => self.map_expression_f32_index(*table, *index),
            ExpressionF32::FunctionCall { name, arguments } => {
                self.map_expression_f32_function_call(name, arguments)
            }
        }
    }

    fn map_expression_f32_constant(&mut self, value: f32) -> ExpressionF32 {
        ExpressionF32::Constant(value)
    }

    fn map_expression_f32_identifier(&mut self, name: String) -> ExpressionF32 {
        ExpressionF32::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_f32_from_bits(&mut self, expr: ExpressionU32) -> ExpressionF32 {
        ExpressionF32::F32FromBits(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_f32_from_f16(&mut self, expr: ExpressionF16) -> ExpressionF32 {
        ExpressionF32::F32FromF16(Box::new(self.map_expression_f16(expr)))
    }

    fn map_expression_f64_as_f32(&mut self, expr: ExpressionF64) -> ExpressionF32 {
        ExpressionF32::F64AsF32(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_u32_as_f32(&mut self, expr: ExpressionU32) -> ExpressionF32 {
        ExpressionF32::U32AsF32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_i32_as_f32(&mut self, expr: ExpressionI32) -> ExpressionF32 {
        ExpressionF32::I32AsF32(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_i64_as_f32(&mut self, expr: ExpressionI64) -> ExpressionF32 {
        ExpressionF32::I64AsF32(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_f32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF32,
        r#else: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_f32(then)),
            r#else: Box::new(self.map_expression_f32(r#else)),
        }
    }

    fn map_expression_f32_add(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::Add {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_subtract(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::Subtract {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_multiply(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::Multiply {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_divide(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::Divide {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_fused_multiply_add(
        &mut self,
        a: ExpressionF32,
        b: ExpressionF32,
        c: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::FusedMultiplyAdd {
            a: Box::new(self.map_expression_f32(a)),
            b: Box::new(self.map_expression_f32(b)),
            c: Box::new(self.map_expression_f32(c)),
        }
    }

    fn map_expression_f32_copysign(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::Copysign {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_fmin(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::FMin {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_fmax(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::FMax {
            left: Box::new(self.map_expression_f32(left)),
            right: Box::new(self.map_expression_f32(right)),
        }
    }

    fn map_expression_f32_negate(&mut self, expr: ExpressionF32) -> ExpressionF32 {
        ExpressionF32::Negate(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_sqrt(&mut self, expr: ExpressionF32) -> ExpressionF32 {
        ExpressionF32::Sqrt(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_abs(&mut self, expr: ExpressionF32) -> ExpressionF32 {
        ExpressionF32::Abs(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_floor(&mut self, expr: ExpressionF32) -> ExpressionF32 {
        ExpressionF32::Floor(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_round_ties_even(&mut self, expr: ExpressionF32) -> ExpressionF32 {
        ExpressionF32::RoundTiesEven(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_round_ties_away_from_zero(
        &mut self,
        expr: ExpressionF32,
    ) -> ExpressionF32 {
        ExpressionF32::RoundTiesAwayFromZero(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_index(
        &mut self,
        table: ExpressionTableF32,
        index: ExpressionUsize,
    ) -> ExpressionF32 {
        ExpressionF32::Index {
            table: Box::new(self.map_expression_table_f32(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_f32_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionF32 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionF32::FunctionCall { name, arguments }
    }

    fn map_expression_f64(&mut self, expression: ExpressionF64) -> ExpressionF64 {
        match expression {
            ExpressionF64::Constant(value) => self.map_expression_f64_constant(value),
            ExpressionF64::Identifier(name) => self.map_expression_f64_identifier(name),
            ExpressionF64::AsMut(name) => self.map_expression_f64_as_mut(name),
            ExpressionF64::Deref(name) => self.map_expression_f64_deref(name),
            ExpressionF64::F64FromBits(expr) => self.map_expression_f64_from_bits(*expr),
            ExpressionF64::F64FromF16(expr) => self.map_expression_f64_from_f16(*expr),
            ExpressionF64::F64FromF32(expr) => self.map_expression_f64_from_f32(*expr),
            ExpressionF64::F64FromI32(expr) => self.map_expression_f64_from_i32(*expr),
            ExpressionF64::U64AsF64(expr) => self.map_expression_u64_as_f64(*expr),
            ExpressionF64::I64AsF64(expr) => self.map_expression_i64_as_f64(*expr),
            ExpressionF64::Negate(expr) => self.map_expression_f64_negate(*expr),
            ExpressionF64::Sqrt(expr) => self.map_expression_f64_sqrt(*expr),
            ExpressionF64::Abs(expr) => self.map_expression_f64_abs(*expr),
            ExpressionF64::Floor(expr) => self.map_expression_f64_floor(*expr),
            ExpressionF64::RoundTiesEven(expr) => self.map_expression_f64_round_ties_even(*expr),
            ExpressionF64::RoundTiesAwayFromZero(expr) => {
                self.map_expression_f64_round_ties_away_from_zero(*expr)
            }
            ExpressionF64::Add { left, right } => self.map_expression_f64_add(*left, *right),
            ExpressionF64::Subtract { left, right } => {
                self.map_expression_f64_subtract(*left, *right)
            }
            ExpressionF64::Multiply { left, right } => {
                self.map_expression_f64_multiply(*left, *right)
            }
            ExpressionF64::Divide { left, right } => self.map_expression_f64_divide(*left, *right),
            ExpressionF64::FusedMultiplyAdd { a, b, c } => {
                self.map_expression_f64_fused_multiply_add(*a, *b, *c)
            }
            ExpressionF64::Copysign { left, right } => {
                self.map_expression_f64_copysign(*left, *right)
            }
            ExpressionF64::FMax { left, right } => self.map_expression_f64_fmax(*left, *right),
            ExpressionF64::LoadExponent { x, exp } => {
                self.map_expression_f64_load_exponent(*x, *exp)
            }
            ExpressionF64::Index { table, index } => self.map_expression_f64_index(*table, *index),
            ExpressionF64::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_f64_conditional(*condition, *then, *r#else),
            ExpressionF64::FunctionCall { name, arguments } => {
                self.map_expression_f64_function_call(name, arguments)
            }
        }
    }

    fn map_expression_f64_constant(&mut self, value: f64) -> ExpressionF64 {
        ExpressionF64::Constant(value)
    }

    fn map_expression_f64_identifier(&mut self, name: String) -> ExpressionF64 {
        ExpressionF64::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_f64_as_mut(&mut self, name: String) -> ExpressionF64 {
        ExpressionF64::AsMut(self.map_any_identifier(name))
    }

    fn map_expression_f64_deref(&mut self, name: String) -> ExpressionF64 {
        ExpressionF64::Deref(self.map_any_identifier(name))
    }

    fn map_expression_f64_from_bits(&mut self, expr: ExpressionU64) -> ExpressionF64 {
        ExpressionF64::F64FromBits(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_f64_from_f16(&mut self, expr: ExpressionF16) -> ExpressionF64 {
        ExpressionF64::F64FromF16(Box::new(self.map_expression_f16(expr)))
    }

    fn map_expression_f64_from_f32(&mut self, expr: ExpressionF32) -> ExpressionF64 {
        ExpressionF64::F64FromF32(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f64_from_i32(&mut self, expr: ExpressionI32) -> ExpressionF64 {
        ExpressionF64::F64FromI32(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_u64_as_f64(&mut self, expr: ExpressionU64) -> ExpressionF64 {
        ExpressionF64::U64AsF64(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_i64_as_f64(&mut self, expr: ExpressionI64) -> ExpressionF64 {
        ExpressionF64::I64AsF64(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_f64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF64,
        r#else: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_f64(then)),
            r#else: Box::new(self.map_expression_f64(r#else)),
        }
    }

    fn map_expression_f64_add(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::Add {
            left: Box::new(self.map_expression_f64(left)),
            right: Box::new(self.map_expression_f64(right)),
        }
    }

    fn map_expression_f64_subtract(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::Subtract {
            left: Box::new(self.map_expression_f64(left)),
            right: Box::new(self.map_expression_f64(right)),
        }
    }

    fn map_expression_f64_multiply(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::Multiply {
            left: Box::new(self.map_expression_f64(left)),
            right: Box::new(self.map_expression_f64(right)),
        }
    }

    fn map_expression_f64_divide(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::Divide {
            left: Box::new(self.map_expression_f64(left)),
            right: Box::new(self.map_expression_f64(right)),
        }
    }

    fn map_expression_f64_fused_multiply_add(
        &mut self,
        a: ExpressionF64,
        b: ExpressionF64,
        c: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::FusedMultiplyAdd {
            a: Box::new(self.map_expression_f64(a)),
            b: Box::new(self.map_expression_f64(b)),
            c: Box::new(self.map_expression_f64(c)),
        }
    }

    fn map_expression_f64_copysign(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::Copysign {
            left: Box::new(self.map_expression_f64(left)),
            right: Box::new(self.map_expression_f64(right)),
        }
    }

    fn map_expression_f64_fmax(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::FMax {
            left: Box::new(self.map_expression_f64(left)),
            right: Box::new(self.map_expression_f64(right)),
        }
    }

    fn map_expression_f64_load_exponent(
        &mut self,
        x: ExpressionF64,
        exp: ExpressionI32,
    ) -> ExpressionF64 {
        ExpressionF64::LoadExponent {
            x: Box::new(self.map_expression_f64(x)),
            exp: Box::new(self.map_expression_i32(exp)),
        }
    }

    fn map_expression_f64_negate(&mut self, expr: ExpressionF64) -> ExpressionF64 {
        ExpressionF64::Negate(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_sqrt(&mut self, expr: ExpressionF64) -> ExpressionF64 {
        ExpressionF64::Sqrt(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_abs(&mut self, expr: ExpressionF64) -> ExpressionF64 {
        ExpressionF64::Abs(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_floor(&mut self, expr: ExpressionF64) -> ExpressionF64 {
        ExpressionF64::Floor(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_round_ties_even(&mut self, expr: ExpressionF64) -> ExpressionF64 {
        ExpressionF64::RoundTiesEven(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_round_ties_away_from_zero(
        &mut self,
        expr: ExpressionF64,
    ) -> ExpressionF64 {
        ExpressionF64::RoundTiesAwayFromZero(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_index(
        &mut self,
        table: ExpressionTableF64,
        index: ExpressionUsize,
    ) -> ExpressionF64 {
        ExpressionF64::Index {
            table: Box::new(self.map_expression_table_f64(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_f64_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionF64 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionF64::FunctionCall { name, arguments }
    }

    fn map_expression_u16(&mut self, expression: ExpressionU16) -> ExpressionU16 {
        match expression {
            ExpressionU16::Constant(value) => self.map_expression_u16_constant(value),
            ExpressionU16::Identifier(name) => self.map_expression_u16_identifier(name),
            ExpressionU16::U32AsU16(expr) => self.map_expression_u32_as_u16(*expr),
            ExpressionU16::I32AsU16(expr) => self.map_expression_i32_as_u16(*expr),
            ExpressionU16::F16ToBits(expr) => self.map_expression_f16_to_bits(*expr),
            ExpressionU16::BinaryAnd { left, right } => {
                self.map_expression_u16_binary_and(*left, *right)
            }
            ExpressionU16::BinaryOr { left, right } => {
                self.map_expression_u16_binary_or(*left, *right)
            }
            ExpressionU16::BinaryXor { left, right } => {
                self.map_expression_u16_binary_xor(*left, *right)
            }
            ExpressionU16::ShiftLeft { left, right } => {
                self.map_expression_u16_shift_left(*left, *right)
            }
            ExpressionU16::ShiftRight { left, right } => {
                self.map_expression_u16_shift_right(*left, *right)
            }
            ExpressionU16::Modulo { left, right } => self.map_expression_u16_modulo(*left, *right),
            ExpressionU16::Index { table, index } => self.map_expression_u16_index(*table, *index),
            ExpressionU16::FunctionCall { name, arguments } => {
                self.map_expression_u16_function_call(name, arguments)
            }
        }
    }

    fn map_expression_u16_constant(&mut self, value: u16) -> ExpressionU16 {
        ExpressionU16::Constant(value)
    }

    fn map_expression_u16_identifier(&mut self, name: String) -> ExpressionU16 {
        ExpressionU16::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_u32_as_u16(&mut self, expr: ExpressionU32) -> ExpressionU16 {
        ExpressionU16::U32AsU16(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_i32_as_u16(&mut self, expr: ExpressionI32) -> ExpressionU16 {
        ExpressionU16::I32AsU16(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_f16_to_bits(&mut self, expr: ExpressionF16) -> ExpressionU16 {
        ExpressionU16::F16ToBits(Box::new(self.map_expression_f16(expr)))
    }

    fn map_expression_u16_binary_and(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        ExpressionU16::BinaryAnd {
            left: Box::new(self.map_expression_u16(left)),
            right: Box::new(self.map_expression_u16(right)),
        }
    }

    fn map_expression_u16_binary_or(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        ExpressionU16::BinaryOr {
            left: Box::new(self.map_expression_u16(left)),
            right: Box::new(self.map_expression_u16(right)),
        }
    }

    fn map_expression_u16_binary_xor(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        ExpressionU16::BinaryXor {
            left: Box::new(self.map_expression_u16(left)),
            right: Box::new(self.map_expression_u16(right)),
        }
    }

    fn map_expression_u16_shift_left(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        ExpressionU16::ShiftLeft {
            left: Box::new(self.map_expression_u16(left)),
            right: Box::new(self.map_expression_u16(right)),
        }
    }

    fn map_expression_u16_shift_right(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        ExpressionU16::ShiftRight {
            left: Box::new(self.map_expression_u16(left)),
            right: Box::new(self.map_expression_u16(right)),
        }
    }

    fn map_expression_u16_modulo(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        ExpressionU16::Modulo {
            left: Box::new(self.map_expression_u16(left)),
            right: Box::new(self.map_expression_u16(right)),
        }
    }

    fn map_expression_u16_index(
        &mut self,
        table: ExpressionTableU16,
        index: ExpressionUsize,
    ) -> ExpressionU16 {
        ExpressionU16::Index {
            table: Box::new(self.map_expression_table_u16(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_u16_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU16 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionU16::FunctionCall { name, arguments }
    }

    fn map_expression_u32(&mut self, expression: ExpressionU32) -> ExpressionU32 {
        match expression {
            ExpressionU32::Constant(value) => self.map_expression_u32_constant(value),
            ExpressionU32::Identifier(name) => self.map_expression_u32_identifier(name),
            ExpressionU32::U32FromBool(expr) => self.map_expression_u32_from_bool(*expr),
            ExpressionU32::U32FromU16(expr) => self.map_expression_u32_from_u16(*expr),
            ExpressionU32::I32AsU32(expr) => self.map_expression_i32_as_u32(*expr),
            ExpressionU32::F32ToBits(expr) => self.map_expression_f32_to_bits(*expr),
            ExpressionU32::F32AsU32(expr) => self.map_expression_f32_as_u32(*expr),
            ExpressionU32::F64AsU32(expr) => self.map_expression_f64_as_u32(*expr),
            ExpressionU32::U64AsU32(expr) => self.map_expression_u64_as_u32(*expr),
            ExpressionU32::BinaryNot(expr) => self.map_expression_u32_binary_not(*expr),
            ExpressionU32::BinaryAnd { left, right } => {
                self.map_expression_u32_binary_and(*left, *right)
            }
            ExpressionU32::BinaryOr { left, right } => {
                self.map_expression_u32_binary_or(*left, *right)
            }
            ExpressionU32::BinaryXor { left, right } => {
                self.map_expression_u32_binary_xor(*left, *right)
            }
            ExpressionU32::ShiftLeft { left, right } => {
                self.map_expression_u32_shift_left(*left, *right)
            }
            ExpressionU32::ShiftRight { left, right } => {
                self.map_expression_u32_shift_right(*left, *right)
            }
            ExpressionU32::Add { left, right } => self.map_expression_u32_add(*left, *right),
            ExpressionU32::Subtract { left, right } => {
                self.map_expression_u32_subtract(*left, *right)
            }
            ExpressionU32::PostDecrement(name) => self.map_expression_u32_post_decrement(name),
            ExpressionU32::Multiply { left, right } => {
                self.map_expression_u32_multiply(*left, *right)
            }
            ExpressionU32::Divide { left, right } => self.map_expression_u32_divide(*left, *right),
            ExpressionU32::Modulo { left, right } => self.map_expression_u32_modulo(*left, *right),
            ExpressionU32::WrappingNegate(expr) => self.map_expression_u32_wrapping_negate(*expr),
            ExpressionU32::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_u32_conditional(*condition, *then, *r#else),
            ExpressionU32::Index { table, index } => self.map_expression_u32_index(*table, *index),
            ExpressionU32::FunctionCall { name, arguments } => {
                self.map_expression_u32_function_call(name, arguments)
            }
            ExpressionU32::CountLeadingZerosU32(expr) => {
                self.map_expression_count_leading_zeros_u32(*expr)
            }
            ExpressionU32::CountLeadingZerosU64(expr) => {
                self.map_expression_count_leading_zeros_u64(*expr)
            }
            ExpressionU32::CountTrailingZerosU32(expr) => {
                self.map_expression_count_trailing_zeros_u32(*expr)
            }
            ExpressionU32::CountTrailingZerosU64(expr) => {
                self.map_expression_count_trailing_zeros_u64(*expr)
            }
            ExpressionU32::CountOnesU32(expr) => self.map_expression_count_ones_u32(*expr),
        }
    }

    fn map_expression_u32_constant(&mut self, value: u32) -> ExpressionU32 {
        ExpressionU32::Constant(value)
    }

    fn map_expression_u32_identifier(&mut self, name: String) -> ExpressionU32 {
        ExpressionU32::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_u32_from_bool(&mut self, expr: ExpressionBool) -> ExpressionU32 {
        ExpressionU32::U32FromBool(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_u32_from_u16(&mut self, expr: ExpressionU16) -> ExpressionU32 {
        ExpressionU32::U32FromU16(Box::new(self.map_expression_u16(expr)))
    }

    fn map_expression_i32_as_u32(&mut self, expr: ExpressionI32) -> ExpressionU32 {
        ExpressionU32::I32AsU32(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_f32_to_bits(&mut self, expr: ExpressionF32) -> ExpressionU32 {
        ExpressionU32::F32ToBits(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f32_as_u32(&mut self, expr: ExpressionF32) -> ExpressionU32 {
        ExpressionU32::F32AsU32(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f64_as_u32(&mut self, expr: ExpressionF64) -> ExpressionU32 {
        ExpressionU32::F64AsU32(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_u64_as_u32(&mut self, expr: ExpressionU64) -> ExpressionU32 {
        ExpressionU32::U64AsU32(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_u32_binary_not(&mut self, expr: ExpressionU32) -> ExpressionU32 {
        ExpressionU32::BinaryNot(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_u32_binary_and(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::BinaryAnd {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_binary_or(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::BinaryOr {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_binary_xor(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::BinaryXor {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_shift_left(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::ShiftLeft {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_shift_right(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::ShiftRight {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_add(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::Add {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_subtract(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::Subtract {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_post_decrement(&mut self, name: String) -> ExpressionU32 {
        ExpressionU32::PostDecrement(self.map_any_identifier(name))
    }

    fn map_expression_u32_multiply(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::Multiply {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_divide(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::Divide {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_modulo(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::Modulo {
            left: Box::new(self.map_expression_u32(left)),
            right: Box::new(self.map_expression_u32(right)),
        }
    }

    fn map_expression_u32_wrapping_negate(&mut self, expr: ExpressionU32) -> ExpressionU32 {
        ExpressionU32::WrappingNegate(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_u32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU32,
        r#else: ExpressionU32,
    ) -> ExpressionU32 {
        ExpressionU32::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_u32(then)),
            r#else: Box::new(self.map_expression_u32(r#else)),
        }
    }

    fn map_expression_u32_index(
        &mut self,
        table: ExpressionTableU32,
        index: ExpressionUsize,
    ) -> ExpressionU32 {
        ExpressionU32::Index {
            table: Box::new(self.map_expression_table_u32(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_u32_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU32 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionU32::FunctionCall { name, arguments }
    }

    fn map_expression_count_leading_zeros_u32(&mut self, expr: ExpressionU32) -> ExpressionU32 {
        ExpressionU32::CountLeadingZerosU32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_count_leading_zeros_u64(&mut self, expr: ExpressionU64) -> ExpressionU32 {
        ExpressionU32::CountLeadingZerosU64(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_count_trailing_zeros_u32(&mut self, expr: ExpressionU32) -> ExpressionU32 {
        ExpressionU32::CountTrailingZerosU32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_count_trailing_zeros_u64(&mut self, expr: ExpressionU64) -> ExpressionU32 {
        ExpressionU32::CountTrailingZerosU64(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_count_ones_u32(&mut self, expr: ExpressionU32) -> ExpressionU32 {
        ExpressionU32::CountOnesU32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_i32(&mut self, expression: ExpressionI32) -> ExpressionI32 {
        match expression {
            ExpressionI32::Constant(value) => self.map_expression_i32_constant(value),
            ExpressionI32::Identifier(name) => self.map_expression_i32_identifier(name),
            ExpressionI32::AsMut(name) => self.map_expression_i32_as_mut(name),
            ExpressionI32::Deref(name) => self.map_expression_i32_deref(name),
            ExpressionI32::I32FromBool(expr) => self.map_expression_i32_from_bool(*expr),
            ExpressionI32::I32FromU16(expr) => self.map_expression_i32_from_u16(*expr),
            ExpressionI32::U32AsI32(expr) => self.map_expression_u32_as_i32(*expr),
            ExpressionI32::U64AsI32(expr) => self.map_expression_u64_as_i32(*expr),
            ExpressionI32::I64AsI32(expr) => self.map_expression_i64_as_i32(*expr),
            ExpressionI32::U128AsI32(expr) => self.map_expression_u128_as_i32(*expr),
            ExpressionI32::F32AsI32(expr) => self.map_expression_f32_as_i32(*expr),
            ExpressionI32::F64AsI32(expr) => self.map_expression_f64_as_i32(*expr),
            ExpressionI32::BinaryNot(expr) => self.map_expression_i32_binary_not(*expr),
            ExpressionI32::BinaryAnd { left, right } => {
                self.map_expression_i32_binary_and(*left, *right)
            }
            ExpressionI32::BinaryOr { left, right } => {
                self.map_expression_i32_binary_or(*left, *right)
            }
            ExpressionI32::BinaryXor { left, right } => {
                self.map_expression_i32_binary_xor(*left, *right)
            }
            ExpressionI32::ShiftLeft { left, right } => {
                self.map_expression_i32_shift_left(*left, *right)
            }
            ExpressionI32::ShiftRight { left, right } => {
                self.map_expression_i32_shift_right(*left, *right)
            }
            ExpressionI32::Add { left, right } => self.map_expression_i32_add(*left, *right),
            ExpressionI32::Subtract { left, right } => {
                self.map_expression_i32_subtract(*left, *right)
            }
            ExpressionI32::PreDecrement(name) => self.map_expression_i32_pre_decrement(name),
            ExpressionI32::PostIncrement(name) => self.map_expression_i32_post_increment(name),
            ExpressionI32::PostDecrement(name) => self.map_expression_i32_post_decrement(name),
            ExpressionI32::Multiply { left, right } => {
                self.map_expression_i32_multiply(*left, *right)
            }
            ExpressionI32::Divide { left, right } => self.map_expression_i32_divide(*left, *right),
            ExpressionI32::Modulo { left, right } => self.map_expression_i32_modulo(*left, *right),
            ExpressionI32::Negate(expr) => self.map_expression_i32_negate(*expr),
            ExpressionI32::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_i32_conditional(*condition, *then, *r#else),
            ExpressionI32::Index { table, index } => self.map_expression_i32_index(*table, *index),
            ExpressionI32::FunctionCall { name, arguments } => {
                self.map_expression_i32_function_call(name, arguments)
            }
        }
    }

    fn map_expression_i32_constant(&mut self, value: i32) -> ExpressionI32 {
        ExpressionI32::Constant(value)
    }

    fn map_expression_i32_identifier(&mut self, name: String) -> ExpressionI32 {
        ExpressionI32::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_i32_as_mut(&mut self, name: String) -> ExpressionI32 {
        ExpressionI32::AsMut(self.map_any_identifier(name))
    }

    fn map_expression_i32_deref(&mut self, name: String) -> ExpressionI32 {
        ExpressionI32::Deref(self.map_any_identifier(name))
    }

    fn map_expression_i32_from_bool(&mut self, expr: ExpressionBool) -> ExpressionI32 {
        ExpressionI32::I32FromBool(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_i32_from_u16(&mut self, expr: ExpressionU16) -> ExpressionI32 {
        ExpressionI32::I32FromU16(Box::new(self.map_expression_u16(expr)))
    }

    fn map_expression_u32_as_i32(&mut self, expr: ExpressionU32) -> ExpressionI32 {
        ExpressionI32::U32AsI32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_u64_as_i32(&mut self, expr: ExpressionU64) -> ExpressionI32 {
        ExpressionI32::U64AsI32(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_i64_as_i32(&mut self, expr: ExpressionI64) -> ExpressionI32 {
        ExpressionI32::I64AsI32(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_u128_as_i32(&mut self, expr: ExpressionU128) -> ExpressionI32 {
        ExpressionI32::U128AsI32(Box::new(self.map_expression_u128(expr)))
    }

    fn map_expression_f32_as_i32(&mut self, expr: ExpressionF32) -> ExpressionI32 {
        ExpressionI32::F32AsI32(Box::new(self.map_expression_f32(expr)))
    }

    fn map_expression_f64_as_i32(&mut self, expr: ExpressionF64) -> ExpressionI32 {
        ExpressionI32::F64AsI32(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_i32_binary_not(&mut self, expr: ExpressionI32) -> ExpressionI32 {
        ExpressionI32::BinaryNot(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_i32_binary_and(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::BinaryAnd {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_binary_or(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::BinaryOr {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_binary_xor(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::BinaryXor {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_shift_left(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::ShiftLeft {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_shift_right(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::ShiftRight {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_add(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::Add {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_subtract(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::Subtract {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_pre_decrement(&mut self, name: String) -> ExpressionI32 {
        ExpressionI32::PreDecrement(self.map_any_identifier(name))
    }

    fn map_expression_i32_post_increment(&mut self, name: String) -> ExpressionI32 {
        ExpressionI32::PostIncrement(self.map_any_identifier(name))
    }

    fn map_expression_i32_post_decrement(&mut self, name: String) -> ExpressionI32 {
        ExpressionI32::PostDecrement(self.map_any_identifier(name))
    }

    fn map_expression_i32_multiply(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::Multiply {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_divide(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::Divide {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_modulo(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::Modulo {
            left: Box::new(self.map_expression_i32(left)),
            right: Box::new(self.map_expression_i32(right)),
        }
    }

    fn map_expression_i32_negate(&mut self, expr: ExpressionI32) -> ExpressionI32 {
        ExpressionI32::Negate(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_i32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionI32,
        r#else: ExpressionI32,
    ) -> ExpressionI32 {
        ExpressionI32::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_i32(then)),
            r#else: Box::new(self.map_expression_i32(r#else)),
        }
    }

    fn map_expression_i32_index(
        &mut self,
        table: ExpressionTableI32,
        index: ExpressionUsize,
    ) -> ExpressionI32 {
        ExpressionI32::Index {
            table: Box::new(self.map_expression_table_i32(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_i32_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionI32 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionI32::FunctionCall { name, arguments }
    }

    fn map_expression_u64(&mut self, expression: ExpressionU64) -> ExpressionU64 {
        match expression {
            ExpressionU64::Constant(value) => self.map_expression_u64_constant(value),
            ExpressionU64::Identifier(name) => self.map_expression_u64_identifier(name),
            ExpressionU64::AsMut(name) => self.map_expression_u64_as_mut(name),
            ExpressionU64::Deref(name) => self.map_expression_u64_deref(name),
            ExpressionU64::U64FromBool(expr) => self.map_expression_u64_from_bool(*expr),
            ExpressionU64::U64FromU16(expr) => self.map_expression_u64_from_u16(*expr),
            ExpressionU64::U64FromU32(expr) => self.map_expression_u64_from_u32(*expr),
            ExpressionU64::I32AsU64(expr) => self.map_expression_i32_as_u64(*expr),
            ExpressionU64::I64AsU64(expr) => self.map_expression_i64_as_u64(*expr),
            ExpressionU64::U128AsU64(expr) => self.map_expression_u128_as_u64(*expr),
            ExpressionU64::F64ToBits(expr) => self.map_expression_f64_to_bits(*expr),
            ExpressionU64::F64AsU64(expr) => self.map_expression_f64_as_u64(*expr),
            ExpressionU64::BinaryNot(expr) => self.map_expression_u64_binary_not(*expr),
            ExpressionU64::BinaryAnd { left, right } => {
                self.map_expression_u64_binary_and(*left, *right)
            }
            ExpressionU64::BinaryOr { left, right } => {
                self.map_expression_u64_binary_or(*left, *right)
            }
            ExpressionU64::BinaryXor { left, right } => {
                self.map_expression_u64_binary_xor(*left, *right)
            }
            ExpressionU64::ShiftLeft { left, right } => {
                self.map_expression_u64_shift_left(*left, *right)
            }
            ExpressionU64::ShiftRight { left, right } => {
                self.map_expression_u64_shift_right(*left, *right)
            }
            ExpressionU64::Add { left, right } => self.map_expression_u64_add(*left, *right),
            ExpressionU64::Subtract { left, right } => {
                self.map_expression_u64_subtract(*left, *right)
            }
            ExpressionU64::Multiply { left, right } => {
                self.map_expression_u64_multiply(*left, *right)
            }
            ExpressionU64::Divide { left, right } => self.map_expression_u64_divide(*left, *right),
            ExpressionU64::Index { table, index } => self.map_expression_u64_index(*table, *index),
            ExpressionU64::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_u64_conditional(*condition, *then, *r#else),
            ExpressionU64::FunctionCall { name, arguments } => {
                self.map_expression_u64_function_call(name, arguments)
            }
        }
    }

    fn map_expression_u64_constant(&mut self, value: u64) -> ExpressionU64 {
        ExpressionU64::Constant(value)
    }

    fn map_expression_u64_identifier(&mut self, name: String) -> ExpressionU64 {
        ExpressionU64::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_u64_as_mut(&mut self, name: String) -> ExpressionU64 {
        ExpressionU64::AsMut(self.map_any_identifier(name))
    }

    fn map_expression_u64_deref(&mut self, name: String) -> ExpressionU64 {
        ExpressionU64::Deref(self.map_any_identifier(name))
    }

    fn map_expression_u64_from_bool(&mut self, expr: ExpressionBool) -> ExpressionU64 {
        ExpressionU64::U64FromBool(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_u64_from_u16(&mut self, expr: ExpressionU16) -> ExpressionU64 {
        ExpressionU64::U64FromU16(Box::new(self.map_expression_u16(expr)))
    }

    fn map_expression_u64_from_u32(&mut self, expr: ExpressionU32) -> ExpressionU64 {
        ExpressionU64::U64FromU32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_i32_as_u64(&mut self, expr: ExpressionI32) -> ExpressionU64 {
        ExpressionU64::I32AsU64(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_i64_as_u64(&mut self, expr: ExpressionI64) -> ExpressionU64 {
        ExpressionU64::I64AsU64(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_u128_as_u64(&mut self, expr: ExpressionU128) -> ExpressionU64 {
        ExpressionU64::U128AsU64(Box::new(self.map_expression_u128(expr)))
    }

    fn map_expression_f64_to_bits(&mut self, expr: ExpressionF64) -> ExpressionU64 {
        ExpressionU64::F64ToBits(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_f64_as_u64(&mut self, expr: ExpressionF64) -> ExpressionU64 {
        ExpressionU64::F64AsU64(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_u64_binary_not(&mut self, expr: ExpressionU64) -> ExpressionU64 {
        ExpressionU64::BinaryNot(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_u64_binary_and(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::BinaryAnd {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_binary_or(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::BinaryOr {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_binary_xor(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::BinaryXor {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_shift_left(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::ShiftLeft {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_shift_right(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::ShiftRight {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_add(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::Add {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_subtract(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::Subtract {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_multiply(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::Multiply {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_divide(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::Divide {
            left: Box::new(self.map_expression_u64(left)),
            right: Box::new(self.map_expression_u64(right)),
        }
    }

    fn map_expression_u64_index(
        &mut self,
        table: ExpressionTableU64,
        index: ExpressionUsize,
    ) -> ExpressionU64 {
        ExpressionU64::Index {
            table: Box::new(self.map_expression_table_u64(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_u64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU64,
        r#else: ExpressionU64,
    ) -> ExpressionU64 {
        ExpressionU64::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_u64(then)),
            r#else: Box::new(self.map_expression_u64(r#else)),
        }
    }

    fn map_expression_u64_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU64 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionU64::FunctionCall { name, arguments }
    }

    fn map_expression_i64(&mut self, expression: ExpressionI64) -> ExpressionI64 {
        match expression {
            ExpressionI64::Constant(value) => self.map_expression_i64_constant(value),
            ExpressionI64::Identifier(name) => self.map_expression_i64_identifier(name),
            ExpressionI64::AsMut(name) => self.map_expression_i64_as_mut(name),
            ExpressionI64::Deref(name) => self.map_expression_i64_deref(name),
            ExpressionI64::I64FromBool(expr) => self.map_expression_i64_from_bool(*expr),
            ExpressionI64::I64FromU16(expr) => self.map_expression_i64_from_u16(*expr),
            ExpressionI64::I64FromU32(expr) => self.map_expression_i64_from_u32(*expr),
            ExpressionI64::I64FromI32(expr) => self.map_expression_i64_from_i32(*expr),
            ExpressionI64::U64AsI64(expr) => self.map_expression_u64_as_i64(*expr),
            ExpressionI64::F64AsI64(expr) => self.map_expression_f64_as_i64(*expr),
            ExpressionI64::BinaryAnd { left, right } => {
                self.map_expression_i64_binary_and(*left, *right)
            }
            ExpressionI64::BinaryOr { left, right } => {
                self.map_expression_i64_binary_or(*left, *right)
            }
            ExpressionI64::BinaryXor { left, right } => {
                self.map_expression_i64_binary_xor(*left, *right)
            }
            ExpressionI64::ShiftLeft { left, right } => {
                self.map_expression_i64_shift_left(*left, *right)
            }
            ExpressionI64::ShiftRight { left, right } => {
                self.map_expression_i64_shift_right(*left, *right)
            }
            ExpressionI64::Add { left, right } => self.map_expression_i64_add(*left, *right),
            ExpressionI64::Subtract { left, right } => {
                self.map_expression_i64_subtract(*left, *right)
            }
            ExpressionI64::Multiply { left, right } => {
                self.map_expression_i64_multiply(*left, *right)
            }
            ExpressionI64::Negate(expr) => self.map_expression_i64_negate(*expr),
            ExpressionI64::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_i64_conditional(*condition, *then, *r#else),
            ExpressionI64::FunctionCall { name, arguments } => {
                self.map_expression_i64_function_call(name, arguments)
            }
        }
    }

    fn map_expression_i64_constant(&mut self, value: i64) -> ExpressionI64 {
        ExpressionI64::Constant(value)
    }

    fn map_expression_i64_identifier(&mut self, name: String) -> ExpressionI64 {
        ExpressionI64::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_i64_as_mut(&mut self, name: String) -> ExpressionI64 {
        ExpressionI64::AsMut(self.map_any_identifier(name))
    }

    fn map_expression_i64_deref(&mut self, name: String) -> ExpressionI64 {
        ExpressionI64::Deref(self.map_any_identifier(name))
    }

    fn map_expression_i64_from_bool(&mut self, expr: ExpressionBool) -> ExpressionI64 {
        ExpressionI64::I64FromBool(Box::new(self.map_expression_bool(expr)))
    }

    fn map_expression_i64_from_u16(&mut self, expr: ExpressionU16) -> ExpressionI64 {
        ExpressionI64::I64FromU16(Box::new(self.map_expression_u16(expr)))
    }

    fn map_expression_i64_from_u32(&mut self, expr: ExpressionU32) -> ExpressionI64 {
        ExpressionI64::I64FromU32(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_i64_from_i32(&mut self, expr: ExpressionI32) -> ExpressionI64 {
        ExpressionI64::I64FromI32(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_u64_as_i64(&mut self, expr: ExpressionU64) -> ExpressionI64 {
        ExpressionI64::U64AsI64(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_f64_as_i64(&mut self, expr: ExpressionF64) -> ExpressionI64 {
        ExpressionI64::F64AsI64(Box::new(self.map_expression_f64(expr)))
    }

    fn map_expression_i64_binary_and(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::BinaryAnd {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_binary_or(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::BinaryOr {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_binary_xor(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::BinaryXor {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_shift_left(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::ShiftLeft {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_shift_right(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::ShiftRight {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_add(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::Add {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_subtract(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::Subtract {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_multiply(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::Multiply {
            left: Box::new(self.map_expression_i64(left)),
            right: Box::new(self.map_expression_i64(right)),
        }
    }

    fn map_expression_i64_negate(&mut self, expr: ExpressionI64) -> ExpressionI64 {
        ExpressionI64::Negate(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_i64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionI64,
        r#else: ExpressionI64,
    ) -> ExpressionI64 {
        ExpressionI64::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_i64(then)),
            r#else: Box::new(self.map_expression_i64(r#else)),
        }
    }

    fn map_expression_i64_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionI64 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionI64::FunctionCall { name, arguments }
    }

    fn map_expression_u128(&mut self, expression: ExpressionU128) -> ExpressionU128 {
        match expression {
            ExpressionU128::Constant(value) => self.map_expression_u128_constant(value),
            ExpressionU128::Identifier(name) => self.map_expression_u128_identifier(name),
            ExpressionU128::AsMut(name) => self.map_expression_u128_as_mut(name),
            ExpressionU128::Deref(name) => self.map_expression_u128_deref(name),
            ExpressionU128::I32AsU128(expr) => self.map_expression_i32_as_u128(*expr),
            ExpressionU128::I64AsU128(expr) => self.map_expression_i64_as_u128(*expr),
            ExpressionU128::U128FromU64(expr) => self.map_expression_u128_from_u64(*expr),
            ExpressionU128::BinaryAnd { left, right } => {
                self.map_expression_u128_binary_and(*left, *right)
            }
            ExpressionU128::BinaryOr { left, right } => {
                self.map_expression_u128_binary_or(*left, *right)
            }
            ExpressionU128::BinaryXor { left, right } => {
                self.map_expression_u128_binary_xor(*left, *right)
            }
            ExpressionU128::ShiftLeft { left, right } => {
                self.map_expression_u128_shift_left(*left, *right)
            }
            ExpressionU128::ShiftRight { left, right } => {
                self.map_expression_u128_shift_right(*left, *right)
            }
            ExpressionU128::Add { left, right } => self.map_expression_u128_add(*left, *right),
            ExpressionU128::Subtract { left, right } => {
                self.map_expression_u128_subtract(*left, *right)
            }
            ExpressionU128::Multiply { left, right } => {
                self.map_expression_u128_multiply(*left, *right)
            }
            ExpressionU128::Index { table, index } => {
                self.map_expression_u128_index(*table, *index)
            }
            ExpressionU128::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_u128_conditional(*condition, *then, *r#else),
            ExpressionU128::FunctionCall { name, arguments } => {
                self.map_expression_u128_function_call(name, arguments)
            }
        }
    }

    fn map_expression_u128_constant(&mut self, value: u128) -> ExpressionU128 {
        ExpressionU128::Constant(value)
    }

    fn map_expression_u128_identifier(&mut self, name: String) -> ExpressionU128 {
        ExpressionU128::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_u128_as_mut(&mut self, name: String) -> ExpressionU128 {
        ExpressionU128::AsMut(self.map_any_identifier(name))
    }

    fn map_expression_u128_deref(&mut self, name: String) -> ExpressionU128 {
        ExpressionU128::Deref(self.map_any_identifier(name))
    }

    fn map_expression_u128_from_u64(&mut self, expr: ExpressionU64) -> ExpressionU128 {
        ExpressionU128::U128FromU64(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_i32_as_u128(&mut self, expr: ExpressionI32) -> ExpressionU128 {
        ExpressionU128::I32AsU128(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_i64_as_u128(&mut self, expr: ExpressionI64) -> ExpressionU128 {
        ExpressionU128::I64AsU128(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_u128_binary_and(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::BinaryAnd {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_binary_or(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::BinaryOr {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_binary_xor(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::BinaryXor {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_shift_left(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::ShiftLeft {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_shift_right(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::ShiftRight {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_add(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::Add {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_subtract(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::Subtract {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_multiply(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::Multiply {
            left: Box::new(self.map_expression_u128(left)),
            right: Box::new(self.map_expression_u128(right)),
        }
    }

    fn map_expression_u128_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU128,
        r#else: ExpressionU128,
    ) -> ExpressionU128 {
        ExpressionU128::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_u128(then)),
            r#else: Box::new(self.map_expression_u128(r#else)),
        }
    }

    fn map_expression_u128_index(
        &mut self,
        table: ExpressionTableU128,
        index: ExpressionUsize,
    ) -> ExpressionU128 {
        ExpressionU128::Index {
            table: Box::new(self.map_expression_table_u128(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_u128_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU128 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionU128::FunctionCall { name, arguments }
    }

    fn map_expression_usize(&mut self, expression: ExpressionUsize) -> ExpressionUsize {
        match expression {
            ExpressionUsize::Constant(value) => self.map_expression_usize_constant(value),
            ExpressionUsize::I32AsUsize(expr) => self.map_expression_i32_as_usize(*expr),
            ExpressionUsize::I64AsUsize(expr) => self.map_expression_i64_as_usize(*expr),
            ExpressionUsize::U32AsUsize(expr) => self.map_expression_u32_as_usize(*expr),
            ExpressionUsize::U64AsUsize(expr) => self.map_expression_u64_as_usize(*expr),
            ExpressionUsize::UsizeFromU16(expr) => self.map_expression_usize_from_u16(*expr),
        }
    }

    fn map_expression_usize_constant(&mut self, value: usize) -> ExpressionUsize {
        ExpressionUsize::Constant(value)
    }

    fn map_expression_i32_as_usize(&mut self, expr: ExpressionI32) -> ExpressionUsize {
        ExpressionUsize::I32AsUsize(Box::new(self.map_expression_i32(expr)))
    }

    fn map_expression_i64_as_usize(&mut self, expr: ExpressionI64) -> ExpressionUsize {
        ExpressionUsize::I64AsUsize(Box::new(self.map_expression_i64(expr)))
    }

    fn map_expression_u32_as_usize(&mut self, expr: ExpressionU32) -> ExpressionUsize {
        ExpressionUsize::U32AsUsize(Box::new(self.map_expression_u32(expr)))
    }

    fn map_expression_u64_as_usize(&mut self, expr: ExpressionU64) -> ExpressionUsize {
        ExpressionUsize::U64AsUsize(Box::new(self.map_expression_u64(expr)))
    }

    fn map_expression_usize_from_u16(&mut self, expr: ExpressionU16) -> ExpressionUsize {
        ExpressionUsize::UsizeFromU16(Box::new(self.map_expression_u16(expr)))
    }

    fn map_expression_table_u16(&mut self, expression: ExpressionTableU16) -> ExpressionTableU16 {
        match expression {
            ExpressionTableU16::Constant(value) => self.map_expression_table_u16_constant(value),
            ExpressionTableU16::Identifier { name, shape } => {
                self.map_expression_table_u16_identifier(name, shape)
            }
            ExpressionTableU16::Index { table, index } => {
                self.map_expression_table_u16_index(*table, *index)
            }
        }
    }

    fn map_expression_table_u16_constant(
        &mut self,
        value: ndarray::Array<u16, IxDyn>,
    ) -> ExpressionTableU16 {
        ExpressionTableU16::Constant(value)
    }

    fn map_expression_table_u16_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU16 {
        ExpressionTableU16::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_u16_index(
        &mut self,
        table: ExpressionTableU16,
        index: ExpressionUsize,
    ) -> ExpressionTableU16 {
        ExpressionTableU16::Index {
            table: Box::new(self.map_expression_table_u16(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_u32(&mut self, expression: ExpressionTableU32) -> ExpressionTableU32 {
        match expression {
            ExpressionTableU32::Constant(value) => self.map_expression_table_u32_constant(value),
            ExpressionTableU32::Identifier { name, shape } => {
                self.map_expression_table_u32_identifier(name, shape)
            }
            ExpressionTableU32::Index { table, index } => {
                self.map_expression_table_u32_index(*table, *index)
            }
        }
    }

    fn map_expression_table_u32_constant(
        &mut self,
        value: ndarray::Array<u32, IxDyn>,
    ) -> ExpressionTableU32 {
        ExpressionTableU32::Constant(value)
    }

    fn map_expression_table_u32_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU32 {
        ExpressionTableU32::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_u32_index(
        &mut self,
        table: ExpressionTableU32,
        index: ExpressionUsize,
    ) -> ExpressionTableU32 {
        ExpressionTableU32::Index {
            table: Box::new(self.map_expression_table_u32(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_i32(&mut self, expression: ExpressionTableI32) -> ExpressionTableI32 {
        match expression {
            ExpressionTableI32::Constant(value) => self.map_expression_table_i32_constant(value),
            ExpressionTableI32::Identifier { name, shape } => {
                self.map_expression_table_i32_identifier(name, shape)
            }
            ExpressionTableI32::Index { table, index } => {
                self.map_expression_table_i32_index(*table, *index)
            }
        }
    }

    fn map_expression_table_i32_constant(
        &mut self,
        value: ndarray::Array<i32, IxDyn>,
    ) -> ExpressionTableI32 {
        ExpressionTableI32::Constant(value)
    }

    fn map_expression_table_i32_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableI32 {
        ExpressionTableI32::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_i32_index(
        &mut self,
        table: ExpressionTableI32,
        index: ExpressionUsize,
    ) -> ExpressionTableI32 {
        ExpressionTableI32::Index {
            table: Box::new(self.map_expression_table_i32(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_u64(&mut self, expression: ExpressionTableU64) -> ExpressionTableU64 {
        match expression {
            ExpressionTableU64::Constant(value) => self.map_expression_table_u64_constant(value),
            ExpressionTableU64::Identifier { name, shape } => {
                self.map_expression_table_u64_identifier(name, shape)
            }
            ExpressionTableU64::TableF64ToBits(table) => {
                self.map_expression_table_f64_to_bits(*table)
            }
            ExpressionTableU64::Index { table, index } => {
                self.map_expression_table_u64_index(*table, *index)
            }
        }
    }

    fn map_expression_table_u64_constant(
        &mut self,
        value: ndarray::Array<u64, IxDyn>,
    ) -> ExpressionTableU64 {
        ExpressionTableU64::Constant(value)
    }

    fn map_expression_table_u64_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU64 {
        ExpressionTableU64::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_f64_to_bits(
        &mut self,
        table: ExpressionTableF64,
    ) -> ExpressionTableU64 {
        ExpressionTableU64::TableF64ToBits(Box::new(self.map_expression_table_f64(table)))
    }

    fn map_expression_table_u64_index(
        &mut self,
        table: ExpressionTableU64,
        index: ExpressionUsize,
    ) -> ExpressionTableU64 {
        ExpressionTableU64::Index {
            table: Box::new(self.map_expression_table_u64(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_u128(
        &mut self,
        expression: ExpressionTableU128,
    ) -> ExpressionTableU128 {
        match expression {
            ExpressionTableU128::Constant(value) => self.map_expression_table_u128_constant(value),
            ExpressionTableU128::Identifier { name, shape } => {
                self.map_expression_table_u128_identifier(name, shape)
            }
            ExpressionTableU128::Index { table, index } => {
                self.map_expression_table_u128_index(*table, *index)
            }
        }
    }

    fn map_expression_table_u128_constant(
        &mut self,
        value: ndarray::Array<u128, IxDyn>,
    ) -> ExpressionTableU128 {
        ExpressionTableU128::Constant(value)
    }

    fn map_expression_table_u128_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU128 {
        ExpressionTableU128::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_u128_index(
        &mut self,
        table: ExpressionTableU128,
        index: ExpressionUsize,
    ) -> ExpressionTableU128 {
        ExpressionTableU128::Index {
            table: Box::new(self.map_expression_table_u128(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_f16(&mut self, expression: ExpressionTableF16) -> ExpressionTableF16 {
        match expression {
            ExpressionTableF16::Constant(value) => self.map_expression_table_f16_constant(value),
            ExpressionTableF16::Identifier { name, shape } => {
                self.map_expression_table_f16_identifier(name, shape)
            }
            ExpressionTableF16::Index { table, index } => {
                self.map_expression_table_f16_index(*table, *index)
            }
            ExpressionTableF16::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_table_f16_conditional(*condition, *then, *r#else),
        }
    }

    fn map_expression_table_f16_constant(
        &mut self,
        value: ndarray::Array<f16, IxDyn>,
    ) -> ExpressionTableF16 {
        ExpressionTableF16::Constant(value)
    }

    fn map_expression_table_f16_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableF16 {
        ExpressionTableF16::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_f16_index(
        &mut self,
        table: ExpressionTableF16,
        index: ExpressionUsize,
    ) -> ExpressionTableF16 {
        ExpressionTableF16::Index {
            table: Box::new(self.map_expression_table_f16(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_f16_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionTableF16,
        r#else: ExpressionTableF16,
    ) -> ExpressionTableF16 {
        ExpressionTableF16::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_table_f16(then)),
            r#else: Box::new(self.map_expression_table_f16(r#else)),
        }
    }

    fn map_expression_table_f32(&mut self, expression: ExpressionTableF32) -> ExpressionTableF32 {
        match expression {
            ExpressionTableF32::Constant(value) => self.map_expression_table_f32_constant(value),
            ExpressionTableF32::Identifier { name, shape } => {
                self.map_expression_table_f32_identifier(name, shape)
            }
            ExpressionTableF32::Index { table, index } => {
                self.map_expression_table_f32_index(*table, *index)
            }
            ExpressionTableF32::Conditional {
                condition,
                then,
                r#else,
            } => self.map_expression_table_f32_conditional(*condition, *then, *r#else),
        }
    }

    fn map_expression_table_f32_constant(
        &mut self,
        value: ndarray::Array<f32, IxDyn>,
    ) -> ExpressionTableF32 {
        ExpressionTableF32::Constant(value)
    }

    fn map_expression_table_f32_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableF32 {
        ExpressionTableF32::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_f32_index(
        &mut self,
        table: ExpressionTableF32,
        index: ExpressionUsize,
    ) -> ExpressionTableF32 {
        ExpressionTableF32::Index {
            table: Box::new(self.map_expression_table_f32(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_f32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionTableF32,
        r#else: ExpressionTableF32,
    ) -> ExpressionTableF32 {
        ExpressionTableF32::Conditional {
            condition: Box::new(self.map_expression_bool(condition)),
            then: Box::new(self.map_expression_table_f32(then)),
            r#else: Box::new(self.map_expression_table_f32(r#else)),
        }
    }

    fn map_expression_table_f64(&mut self, expression: ExpressionTableF64) -> ExpressionTableF64 {
        match expression {
            ExpressionTableF64::Constant(value) => self.map_expression_table_f64_constant(value),
            ExpressionTableF64::Dynamic(value) => self.map_expression_table_f64_dynamic(value),
            ExpressionTableF64::Identifier { name, shape } => {
                self.map_expression_table_f64_identifier(name, shape)
            }
            ExpressionTableF64::Index { table, index } => {
                self.map_expression_table_f64_index(*table, *index)
            }
            ExpressionTableF64::SliceFrom { table, start } => {
                self.map_expression_table_f64_slice_from(*table, *start)
            }
        }
    }

    fn map_expression_table_f64_constant(
        &mut self,
        value: ndarray::Array<f64, IxDyn>,
    ) -> ExpressionTableF64 {
        ExpressionTableF64::Constant(value)
    }

    fn map_expression_table_f64_dynamic(
        &mut self,
        mut value: ndarray::Array<ExpressionF64, IxDyn>,
    ) -> ExpressionTableF64 {
        value.mapv_inplace(|expr| self.map_expression_f64(expr));
        ExpressionTableF64::Dynamic(value)
    }

    fn map_expression_table_f64_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableF64 {
        ExpressionTableF64::Identifier {
            name: self.map_any_identifier(name),
            shape,
        }
    }

    fn map_expression_table_f64_index(
        &mut self,
        table: ExpressionTableF64,
        index: ExpressionUsize,
    ) -> ExpressionTableF64 {
        ExpressionTableF64::Index {
            table: Box::new(self.map_expression_table_f64(table)),
            index: Box::new(self.map_expression_usize(index)),
        }
    }

    fn map_expression_table_f64_slice_from(
        &mut self,
        table: ExpressionTableF64,
        start: ExpressionUsize,
    ) -> ExpressionTableF64 {
        ExpressionTableF64::SliceFrom {
            table: Box::new(self.map_expression_table_f64(table)),
            start: Box::new(self.map_expression_usize(start)),
        }
    }

    fn map_expression_floating_exception(
        &mut self,
        expression: ExpressionFloatingException,
    ) -> ExpressionFloatingException {
        match expression {
            ExpressionFloatingException::Identifier(name) => {
                self.map_expression_floating_exception_identifier(name)
            }
            ExpressionFloatingException::FunctionCall { name, arguments } => {
                self.map_expression_floating_exception_function_call(name, arguments)
            }
        }
    }

    fn map_expression_floating_exception_identifier(
        &mut self,
        name: String,
    ) -> ExpressionFloatingException {
        ExpressionFloatingException::Identifier(self.map_any_identifier(name))
    }

    fn map_expression_floating_exception_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionFloatingException {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        ExpressionFloatingException::FunctionCall { name, arguments }
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        name
    }
}

// reorder function parameters, in function defintions and calls,
// so that out parameters come last
pub struct ReorderFunctionsBorrows {
    functions: VecMap<String, VecMap<String, usize>>,
}

impl ReorderFunctionsBorrows {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            functions: VecMap::new(),
        }
        .map_port(port)
    }
}

impl Mapper for ReorderFunctionsBorrows {
    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        for (name, function) in &functions {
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
                    let num_in = parameters
                        .values()
                        .filter(|ty| !matches!(ty, Type::Out(_)))
                        .count();

                    let mut i_in: usize = 0;
                    let mut i_out: usize = 0;
                    let indices = parameters
                        .iter()
                        .map(|(name, ty)| {
                            let i = if matches!(ty, Type::Out(_)) {
                                i_out += 1;
                                num_in + i_out
                            } else {
                                i_in += 1;
                                i_in
                            } - 1;
                            (String::from(name), i)
                        })
                        .collect();

                    self.functions.insert(String::from(name), indices);
                }
            }
        }

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    #[expect(clippy::indexing_slicing)]
    fn map_parameters(
        &mut self,
        name: &str,
        mut parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let indices = &self.functions[name];
        parameters.sort_by(|(name1, _ty1), (name2, _ty2)| indices[name1].cmp(&indices[name2]));

        parameters
            .into_iter()
            .map(|(name, r#type)| (name, self.map_type(r#type)))
            .collect()
    }

    #[expect(clippy::indexing_slicing)]
    fn map_any_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> (String, Vec<AnyExpression>) {
        let indices = &self.functions[name.as_str()];

        let mut argument_indices: Vec<(AnyExpression, usize)> = arguments
            .into_iter()
            .zip(indices.values().copied())
            .collect();
        argument_indices.sort_by_key(|(_arg, i)| *i);

        (
            name,
            argument_indices
                .into_iter()
                .map(|(argument, _i)| self.map_any_expression(argument))
                .collect(),
        )
    }
}

// rename variables to avoid variable shadowing
pub struct NoVariableShadowing {
    frames: Vec<VecMap<String, String>>,
}

impl NoVariableShadowing {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self { frames: Vec::new() }.map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved unshadowed variable")
    }
}

impl Mapper for NoVariableShadowing {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }
}

// rename variables to avoid variable shadowing even across scopes,
// e.g. for languages that don't support scopes
pub struct NoVariableShadowingWithoutScopes {
    reserved: VecSet<String>,
    all_identifiers: VecSet<String>,
    frames: Vec<VecMap<String, String>>,
}

impl NoVariableShadowingWithoutScopes {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            reserved: VecSet::new(),
            all_identifiers: VecSet::new(),
            frames: Vec::new(),
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            if !self.all_identifiers.contains(&new) {
                self.all_identifiers.insert(new.clone());
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved unshadowed variable")
    }
}

impl Mapper for NoVariableShadowingWithoutScopes {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.reserved.extend(constants.keys().cloned());

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.reserved.extend(functions.keys().cloned());

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.all_identifiers.clear();
        self.all_identifiers.extend(self.reserved.iter().cloned());
        self.frames.clear();
        self.frames.push(
            self.reserved
                .iter()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.clear();
        self.all_identifiers.clear();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }
}

// replace `f(&mut x)` with `let xb = &mut x; f(xb); x = *xb;`
// does *not* handle `f(x)` for out x
// only transforms function call statements and assignments,
//  so nested function calls need to be lifted by another mapper first
pub struct ExplicitBorrowInReadWrite {
    frames: Vec<VecMap<String, String>>,
    functions: VecMap<String, VecMap<String, Type>>,
}

impl ExplicitBorrowInReadWrite {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            functions: VecMap::new(),
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn allocate_variable(&mut self, name: String) -> String {
        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .last_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn make_function_call_borrows_explicit<T: TypedExpression>(
        &mut self,
        name: &str,
        arguments: Vec<AnyExpression>,
    ) -> (
        Vec<PortedStatement<T>>,
        Vec<AnyExpression>,
        Vec<PortedStatement<T>>,
    ) {
        #[expect(clippy::indexing_slicing)]
        let parameters = self.functions[name].clone();

        let mut prefix = Vec::new();
        let mut suffix = Vec::new();

        let arguments = arguments
            .into_iter()
            .zip(parameters)
            .map(|(arg, (name, ty))| {
                let Type::Out(_) = ty else {
                    return arg;
                };

                match arg {
                    AnyExpression::F64(ExpressionF64::AsMut(id)) => {
                        let name = self.allocate_variable(format!("{name}_{id}"));
                        prefix.push(PortedStatement::VariableDeclaration(VariableDeclaration {
                            name: name.clone(),
                            ty: Type::Out(Box::new(Type::F64)),
                        }));
                        prefix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: name.clone(),
                                expr: Box::new(AnyExpression::F64(ExpressionF64::AsMut(
                                    id.clone(),
                                ))),
                            },
                        ));
                        suffix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: id,
                                expr: Box::new(AnyExpression::F64(ExpressionF64::Deref(
                                    name.clone(),
                                ))),
                            },
                        ));
                        AnyExpression::F64(ExpressionF64::Identifier(name))
                    }
                    AnyExpression::I32(ExpressionI32::AsMut(id)) => {
                        let name: String = self.allocate_variable(format!("{name}_{id}"));
                        prefix.push(PortedStatement::VariableDeclaration(VariableDeclaration {
                            name: name.clone(),
                            ty: Type::Out(Box::new(Type::I32)),
                        }));
                        prefix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: name.clone(),
                                expr: Box::new(AnyExpression::I32(ExpressionI32::AsMut(
                                    id.clone(),
                                ))),
                            },
                        ));
                        suffix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: id,
                                expr: Box::new(AnyExpression::I32(ExpressionI32::Deref(
                                    name.clone(),
                                ))),
                            },
                        ));
                        AnyExpression::I32(ExpressionI32::Identifier(name))
                    }
                    AnyExpression::U64(ExpressionU64::AsMut(id)) => {
                        let name: String = self.allocate_variable(format!("{name}_{id}"));
                        prefix.push(PortedStatement::VariableDeclaration(VariableDeclaration {
                            name: name.clone(),
                            ty: Type::Out(Box::new(Type::U64)),
                        }));
                        prefix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: name.clone(),
                                expr: Box::new(AnyExpression::U64(ExpressionU64::AsMut(
                                    id.clone(),
                                ))),
                            },
                        ));
                        suffix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: id,
                                expr: Box::new(AnyExpression::U64(ExpressionU64::Deref(
                                    name.clone(),
                                ))),
                            },
                        ));
                        AnyExpression::U64(ExpressionU64::Identifier(name))
                    }
                    AnyExpression::I64(ExpressionI64::AsMut(id)) => {
                        let name: String = self.allocate_variable(format!("{name}_{id}"));
                        prefix.push(PortedStatement::VariableDeclaration(VariableDeclaration {
                            name: name.clone(),
                            ty: Type::Out(Box::new(Type::I64)),
                        }));
                        prefix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: name.clone(),
                                expr: Box::new(AnyExpression::I64(ExpressionI64::AsMut(
                                    id.clone(),
                                ))),
                            },
                        ));
                        suffix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: id,
                                expr: Box::new(AnyExpression::I64(ExpressionI64::Deref(
                                    name.clone(),
                                ))),
                            },
                        ));
                        AnyExpression::I64(ExpressionI64::Identifier(name))
                    }
                    AnyExpression::U128(ExpressionU128::AsMut(id)) => {
                        let name: String = self.allocate_variable(format!("{name}_{id}"));
                        prefix.push(PortedStatement::VariableDeclaration(VariableDeclaration {
                            name: name.clone(),
                            ty: Type::Out(Box::new(Type::U128)),
                        }));
                        prefix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: name.clone(),
                                expr: Box::new(AnyExpression::U128(ExpressionU128::AsMut(
                                    id.clone(),
                                ))),
                            },
                        ));
                        suffix.push(PortedStatement::VariableAssignment(
                            VariableAssignment::Normal {
                                name: id,
                                expr: Box::new(AnyExpression::U128(ExpressionU128::Deref(
                                    name.clone(),
                                ))),
                            },
                        ));
                        AnyExpression::U128(ExpressionU128::Identifier(name))
                    }
                    AnyExpression::F64(ExpressionF64::Identifier(_))
                    | AnyExpression::I32(ExpressionI32::Identifier(_))
                    | AnyExpression::U64(ExpressionU64::Identifier(_))
                    | AnyExpression::I64(ExpressionI64::Identifier(_))
                    | AnyExpression::U128(ExpressionU128::Identifier(_)) => arg,
                    #[expect(clippy::unimplemented)]
                    _ => unimplemented!("unsupported borrow expression"),
                }
            })
            .collect();

        (prefix, arguments, suffix)
    }
}

impl Mapper for ExplicitBorrowInReadWrite {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        for (name, function) in &functions {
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
                    self.functions.insert(name.clone(), parameters.clone());
                }
            }
        }

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_variable_assignment<T: TypedExpression>(
        &mut self,
        assignment: VariableAssignment,
    ) -> PortedStatement<T> {
        let (name, expr, out) = match assignment {
            VariableAssignment::Normal { name, expr } => (name, expr, false),
            VariableAssignment::Out { name, expr } => (name, expr, true),
        };

        let (name, expr) = self.map_any_assignment(name, *expr);

        let (mut prefix, expr, mut suffix) = match expr {
            AnyExpression::F16(ExpressionF16::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::F16(ExpressionF16::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::F32(ExpressionF32::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::F32(ExpressionF32::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::F64(ExpressionF64::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::F64(ExpressionF64::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::U16(ExpressionU16::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::U16(ExpressionU16::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::U32(ExpressionU32::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::U32(ExpressionU32::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::I32(ExpressionI32::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::I32(ExpressionI32::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::U64(ExpressionU64::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::U64(ExpressionU64::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::I64(ExpressionI64::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::I64(ExpressionI64::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::U128(ExpressionU128::FunctionCall { name, arguments }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::U128(ExpressionU128::FunctionCall { name, arguments }),
                    suffix,
                )
            }
            AnyExpression::FloatingException(ExpressionFloatingException::FunctionCall {
                name,
                arguments,
            }) => {
                let (prefix, arguments, suffix) =
                    self.make_function_call_borrows_explicit(name.as_str(), arguments);
                (
                    prefix,
                    AnyExpression::FloatingException(ExpressionFloatingException::FunctionCall {
                        name,
                        arguments,
                    }),
                    suffix,
                )
            }
            expr => (Vec::new(), expr, Vec::new()),
        };

        let assignment = PortedStatement::VariableAssignment(if out {
            VariableAssignment::Out {
                name,
                expr: Box::new(expr),
            }
        } else {
            VariableAssignment::Normal {
                name,
                expr: Box::new(expr),
            }
        });

        if prefix.is_empty() && suffix.is_empty() {
            return assignment;
        }

        let mut statements = Vec::with_capacity(prefix.len() + 1 + suffix.len());
        statements.append(&mut prefix);
        statements.push(assignment);
        statements.append(&mut suffix);

        PortedStatement::Scope(statements)
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    fn map_function_call_statement<T: TypedExpression>(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> PortedStatement<T> {
        let (name, arguments) = self.map_any_function_call(name, arguments);

        let (mut prefix, arguments, mut suffix) =
            self.make_function_call_borrows_explicit(name.as_str(), arguments);

        let function_call = PortedStatement::FunctionCall { name, arguments };

        if prefix.is_empty() && suffix.is_empty() {
            return function_call;
        }

        let mut statements = Vec::with_capacity(prefix.len() + 1 + suffix.len());
        statements.append(&mut prefix);
        statements.push(function_call);
        statements.append(&mut suffix);

        PortedStatement::Scope(statements)
    }
}

// replace `if c { ... } else { ... }` with `if c { ... } if !c { ... }`
pub struct ExplicitSeparateElse {
    frames: Vec<VecMap<String, String>>,
}

impl ExplicitSeparateElse {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self { frames: Vec::new() }.map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn allocate_variable(&mut self, name: String) -> String {
        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .last_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }
}

impl Mapper for ExplicitSeparateElse {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let condition = self.map_expression_bool(condition);
        let then = self.map_scoped_statements(then);

        let Some(r#else) = r#else else {
            return PortedStatement::If {
                condition: Box::new(condition),
                then,
                r#else: None,
            };
        };
        let r#else = self.map_scoped_statements(r#else);

        self.frames.push(VecMap::new());
        let name = self.allocate_variable(String::from("cond"));
        self.frames.pop();

        PortedStatement::Scope(vec![
            PortedStatement::VariableDeclaration(VariableDeclaration {
                name: name.clone(),
                ty: Type::Bool,
            }),
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name: name.clone(),
                expr: Box::new(AnyExpression::Bool(condition)),
            }),
            PortedStatement::If {
                condition: Box::new(ExpressionBool::Identifier(name.clone())),
                then,
                r#else: None,
            },
            PortedStatement::If {
                condition: Box::new(ExpressionBool::Not(Box::new(ExpressionBool::Identifier(
                    name,
                )))),
                then: r#else,
                r#else: None,
            },
        ])
    }
}

// replace `if a... { if b... { ... } }` with `c1=a...; if c1 { c2 = b...; if c2 { ... } }`
// track control flow from `break` and `return`
// does not support `else` branches
pub struct ExplicitControlFlowConditions {
    frames: Vec<VecMap<String, String>>,
    conditions: Vec<String>,
    in_loop_conditions: Vec<usize>,
    loop_breaks: Vec<String>,
    r#return: ReturnState,
}

enum ReturnState {
    Some(String),
    None(String),
}

impl ReturnState {
    pub fn move_into_some(&mut self) -> &String {
        if let Self::None(r#return) = self {
            *self = Self::Some(std::mem::take(r#return));
        }

        match self {
            Self::Some(r#return) => r#return,
            #[expect(clippy::unreachable)]
            Self::None(_) => unreachable!(),
        }
    }
}

impl ExplicitControlFlowConditions {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            conditions: Vec::new(),
            in_loop_conditions: Vec::new(),
            loop_breaks: Vec::new(),
            r#return: ReturnState::None(String::new()),
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn allocate_variable(&mut self, name: String) -> String {
        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .last_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }
}

impl Mapper for ExplicitControlFlowConditions {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.conditions.clear();
        self.loop_breaks.clear();

        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);

        self.frames.push(VecMap::new());
        self.r#return = ReturnState::None(self.allocate_variable(String::from("return")));
        let mut new_statements_pre_return = Vec::new();
        let mut cond_post_return = None;
        let mut new_statements_post_return = Vec::new();

        let mut statements = statements.into_iter().peekable();

        let mut final_return = None;

        while let Some(statement) = statements.next() {
            if statements.peek().is_none()
                && let PortedStatement::Return(expr) = statement
            {
                final_return = Some(expr);
                break;
            }

            let no_return = matches!(self.r#return, ReturnState::None(_));
            let new_statement = self.map_statement(statement.clone());
            if no_return && let ReturnState::Some(r#return) = &self.r#return {
                new_statements_pre_return.push(PortedStatement::VariableDeclaration(
                    VariableDeclaration {
                        name: r#return.clone(),
                        ty: Type::Bool,
                    },
                ));
                new_statements_pre_return.push(PortedStatement::VariableAssignment(
                    VariableAssignment::Normal {
                        name: r#return.clone(),
                        expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(false))),
                    },
                ));

                let cond = self.allocate_variable(String::from("cond"));

                new_statements_pre_return.push(PortedStatement::VariableDeclaration(
                    VariableDeclaration {
                        name: cond.clone(),
                        ty: Type::Bool,
                    },
                ));
                new_statements_pre_return.push(PortedStatement::VariableAssignment(
                    VariableAssignment::Normal {
                        name: cond.clone(),
                        expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(true))),
                    },
                ));

                self.conditions.push(cond.clone());
                cond_post_return = Some(cond);

                new_statements_post_return.push(self.map_statement(statement));
            } else if no_return {
                new_statements_pre_return.push(new_statement);
            } else {
                new_statements_post_return.push(new_statement);
            }
        }

        if let Some(cond) = cond_post_return {
            new_statements_pre_return.push(PortedStatement::If {
                condition: Box::new(ExpressionBool::Identifier(cond)),
                then: new_statements_post_return,
                r#else: None,
            });
        }
        if let Some(expr) = final_return {
            if let ReturnState::Some(r#return) = &self.r#return {
                let r#return = r#return.clone();
                let sanity = self.allocate_variable(String::from("sanity"));
                new_statements_pre_return.push(PortedStatement::VariableDeclaration(
                    VariableDeclaration {
                        name: sanity.clone(),
                        ty: Type::Bool,
                    },
                ));
                new_statements_pre_return.push(PortedStatement::VariableAssignment(
                    VariableAssignment::Normal {
                        name: sanity.clone(),
                        expr: Box::new(AnyExpression::Bool(ExpressionBool::Not(Box::new(
                            ExpressionBool::Identifier(r#return),
                        )))),
                    },
                ));
                new_statements_pre_return.push(PortedStatement::If {
                    condition: Box::new(ExpressionBool::Identifier(sanity)),
                    then: vec![
                        PortedStatement::Print {
                            format: vec![String::from("not all paths returned")],
                            arguments: vec![],
                        },
                        PortedStatement::Panic,
                    ],
                    r#else: None,
                });
            }
            new_statements_pre_return.push(PortedStatement::Return(expr));
        }
        let statements = new_statements_pre_return;

        self.frames.pop();

        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        assert!(r#else.is_none());

        let condition = self.map_expression_bool(condition);

        self.frames.push(VecMap::new());
        let name = self.allocate_variable(String::from("cond"));

        self.conditions.push(name.clone());

        let then = self.map_scoped_statements(then);

        self.conditions.pop();
        self.frames.pop();

        let mut scope = vec![
            PortedStatement::VariableDeclaration(VariableDeclaration {
                name: name.clone(),
                ty: Type::Bool,
            }),
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name: name.clone(),
                expr: Box::new(AnyExpression::Bool(condition)),
            }),
            PortedStatement::If {
                condition: Box::new(ExpressionBool::Identifier(name)),
                then,
                r#else: None,
            },
        ];

        if let Some(cond) = self.conditions.last() {
            if let Some(r#break) = self.loop_breaks.last() {
                scope.push(PortedStatement::VariableAssignment(
                    VariableAssignment::Normal {
                        name: cond.clone(),
                        expr: Box::new(AnyExpression::Bool(ExpressionBool::Not(Box::new(
                            ExpressionBool::Identifier(r#break.clone()),
                        )))),
                    },
                ));
            } else if let ReturnState::Some(r#return) = &self.r#return {
                scope.push(PortedStatement::VariableAssignment(
                    VariableAssignment::Normal {
                        name: cond.clone(),
                        expr: Box::new(AnyExpression::Bool(ExpressionBool::Not(Box::new(
                            ExpressionBool::Identifier(r#return.clone()),
                        )))),
                    },
                ));
            }
        }

        PortedStatement::Scope(scope)
    }

    fn map_loop<T: TypedExpression>(
        &mut self,
        body: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        self.frames.push(VecMap::new());
        let name = self.allocate_variable(String::from("break"));

        self.loop_breaks.push(name.clone());
        self.in_loop_conditions.push(self.conditions.len());

        let mut body = self.map_scoped_statements(body);
        body.push(PortedStatement::If {
            condition: Box::new(ExpressionBool::Identifier(name.clone())),
            then: vec![PortedStatement::Break],
            r#else: None,
        });

        self.in_loop_conditions.pop();
        self.loop_breaks.pop();
        self.frames.pop();

        let mut scope = vec![
            // TODO: this needs to be initialised to true
            PortedStatement::VariableDeclaration(VariableDeclaration {
                name: name.clone(),
                ty: Type::Bool,
            }),
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name,
                expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(false))),
            }),
            PortedStatement::Loop(body),
        ];

        if let Some(r#break) = self.loop_breaks.last()
            && let ReturnState::Some(r#return) = &self.r#return
        {
            scope.push(PortedStatement::VariableAssignment(
                VariableAssignment::Normal {
                    name: r#break.clone(),
                    expr: Box::new(AnyExpression::Bool(ExpressionBool::LogicalAnd {
                        lhs: Box::new(ExpressionBool::Identifier(r#break.clone())),
                        rhs: Box::new(ExpressionBool::Not(Box::new(ExpressionBool::Identifier(
                            r#return.clone(),
                        )))),
                    })),
                },
            ));
        }

        if let Some(cond) = self.conditions.last()
            && let ReturnState::Some(r#return) = &self.r#return
        {
            scope.push(PortedStatement::VariableAssignment(
                VariableAssignment::Normal {
                    name: cond.clone(),
                    expr: Box::new(AnyExpression::Bool(ExpressionBool::Not(Box::new(
                        ExpressionBool::Identifier(r#return.clone()),
                    )))),
                },
            ));
        }

        PortedStatement::Scope(scope)
    }

    fn map_break<T: TypedExpression>(&mut self) -> PortedStatement<T> {
        #[expect(clippy::unwrap_used)]
        let in_loop_conditions = *self.in_loop_conditions.last().unwrap();

        #[expect(clippy::indexing_slicing)]
        let Some(cond) = self.conditions[in_loop_conditions..].last() else {
            return PortedStatement::Break;
        };

        #[expect(clippy::unwrap_used)]
        let r#break = self.loop_breaks.last().unwrap();

        PortedStatement::Scope(vec![
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name: r#break.clone(),
                expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(true))),
            }),
            PortedStatement::If {
                condition: Box::new(ExpressionBool::Identifier(r#break.clone())),
                then: vec![PortedStatement::Break],
                r#else: None,
            },
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name: cond.clone(),
                expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(false))),
            }),
        ])
    }

    fn map_return<T: TypedExpression>(&mut self, expression: T) -> PortedStatement<T> {
        let expression = expression.map(self);

        let Some(cond) = self.conditions.last() else {
            return PortedStatement::Return(Box::new(expression));
        };

        let r#return = self.r#return.move_into_some();

        let mut scope = vec![
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name: r#return.clone(),
                expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(true))),
            }),
            PortedStatement::If {
                condition: Box::new(ExpressionBool::Identifier(r#return.clone())),
                then: vec![PortedStatement::Return(Box::new(expression))],
                r#else: None,
            },
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name: cond.clone(),
                expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(false))),
            }),
        ];

        if let Some(r#break) = self.loop_breaks.last() {
            scope.push(PortedStatement::VariableAssignment(
                VariableAssignment::Normal {
                    name: r#break.clone(),
                    expr: Box::new(AnyExpression::Bool(ExpressionBool::Constant(true))),
                },
            ));
        }

        PortedStatement::Scope(scope)
    }
}

// replace `return ...` with `out = ...; return out`
//  for a function-scope `out`
pub struct ExplicitReturnVariable {
    frames: Vec<VecMap<String, String>>,
    out: Option<String>,
}

impl ExplicitReturnVariable {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            out: None,
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn allocate_variable(&mut self, name: String) -> String {
        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .last_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }
}

impl Mapper for ExplicitReturnVariable {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);

        let out = self.allocate_variable(String::from("out"));
        let declaration = T::declare_variable(out.clone());
        if declaration.is_some() {
            self.out = Some(out);
        } else {
            #[expect(clippy::unwrap_used)]
            self.frames.last_mut().unwrap().remove(&out);
            self.out = None;
        }

        let mut statements = self.map_scoped_statements(statements);

        if let Some(declaration) = declaration {
            statements.insert(0, PortedStatement::VariableDeclaration(declaration));
        }

        if let Some(out) = self.out.take() {
            let out_identifier = T::identifier(out);
            statements.push(PortedStatement::Return(Box::new(out_identifier)));
        }

        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    fn map_return<T: TypedExpression>(&mut self, expression: T) -> PortedStatement<T> {
        let expression = expression.map(self);

        if let Some(out) = &self.out {
            let out_identifier = expression.identifier_like(out.clone());

            return PortedStatement::Scope(vec![
                PortedStatement::VariableAssignment(VariableAssignment::Normal {
                    name: out.clone(),
                    expr: Box::new(expression.into()),
                }),
                PortedStatement::Return(Box::new(out_identifier)),
            ]);
        }

        PortedStatement::Return(Box::new(expression))
    }
}

// lift impure expressions, e.g. function calls, to the top-level of variable
// assignments, so that nested expressions are always pure
pub struct LiftImpureExpressions {
    frames: Vec<VecMap<String, String>>,
    prefix: Vec<MiniPortedStatement>,
}

enum MiniPortedStatement {
    VariableDeclaration(VariableDeclaration),
    VariableAssignment(VariableAssignment),
    If {
        condition: Box<ExpressionBool>,
        then: Vec<Self>,
        r#else: Option<Vec<Self>>,
    },
    FunctionCall {
        name: String,
        arguments: Vec<AnyExpression>,
    },
}

impl<T: TypedExpression> From<MiniPortedStatement> for PortedStatement<T> {
    fn from(statement: MiniPortedStatement) -> Self {
        match statement {
            MiniPortedStatement::VariableDeclaration(declaration) => {
                Self::VariableDeclaration(declaration)
            }
            MiniPortedStatement::VariableAssignment(assignment) => {
                Self::VariableAssignment(assignment)
            }
            MiniPortedStatement::If {
                condition,
                then,
                r#else,
            } => Self::If {
                condition,
                then: then.into_iter().map(From::from).collect(),
                r#else: r#else.map(|r#else| r#else.into_iter().map(From::from).collect()),
            },
            MiniPortedStatement::FunctionCall { name, arguments } => {
                Self::FunctionCall { name, arguments }
            }
        }
    }
}

impl LiftImpureExpressions {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            prefix: Vec::new(),
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn allocate_variable(&mut self, name: String) -> String {
        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .last_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }

    fn add_to_prefix<T: TypedExpression>(&mut self, expr: T) -> T {
        let tmp = self.allocate_variable(String::from("tmp"));
        #[expect(clippy::expect_used)]
        self.prefix.push(MiniPortedStatement::VariableDeclaration(
            expr.declare_variable_like(tmp.clone())
                .expect("prefix only for declarable type"),
        ));
        let tmp_identifier = expr.identifier_like(tmp.clone());
        self.prefix.push(MiniPortedStatement::VariableAssignment(
            VariableAssignment::Normal {
                name: tmp,
                expr: Box::new(expr.into()),
            },
        ));
        tmp_identifier
    }

    fn prefix_subexpression_if_maybe_pure<T: TypedExpression>(
        purity: Purity,
        sub_purity: Purity,
        sub_expr: T,
        this: &mut Self,
    ) -> T {
        match (purity, sub_purity) {
            (Purity::Pure | Purity::MaybePure, _)
            | (Purity::Impure, Purity::Pure | Purity::Impure) => sub_expr,
            (Purity::Impure, Purity::MaybePure) => this.add_to_prefix(sub_expr),
        }
    }

    fn map_any_conditional<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: T,
        r#else: T,
        make: impl Fn(ExpressionBool, T, T) -> T,
    ) -> T {
        let purity = condition.purity().min(then.purity()).min(r#else.purity());

        if matches!(purity, Purity::Impure) {
            let pre_prefix = std::mem::take(&mut self.prefix);

            let tmp = self.allocate_variable(String::from("tmp"));

            let condition = self.map_expression_bool(condition);
            let mut condition_prefix = std::mem::take(&mut self.prefix);

            let then = then.map(self);

            #[expect(clippy::expect_used)]
            let tmp_declaration = then
                .declare_variable_like(tmp.clone())
                .expect("conditional only for declarable type");
            let tmp_identifier = then.identifier_like(tmp.clone());

            let mut then_prefix = std::mem::take(&mut self.prefix);
            then_prefix.push(MiniPortedStatement::VariableAssignment(
                VariableAssignment::Normal {
                    name: tmp.clone(),
                    expr: Box::new(then.into()),
                },
            ));

            let r#else = r#else.map(self);
            let mut else_prefix = std::mem::take(&mut self.prefix);
            else_prefix.push(MiniPortedStatement::VariableAssignment(
                VariableAssignment::Normal {
                    name: tmp,
                    expr: Box::new(r#else.into()),
                },
            ));

            self.prefix = pre_prefix;

            self.prefix
                .push(MiniPortedStatement::VariableDeclaration(tmp_declaration));
            self.prefix.append(&mut condition_prefix);
            self.prefix.push(MiniPortedStatement::If {
                condition: Box::new(condition),
                then: then_prefix,
                r#else: Some(else_prefix),
            });

            tmp_identifier
        } else {
            make(
                self.map_expression_bool(condition),
                then.map(self),
                r#else.map(self),
            )
        }
    }
}

impl Mapper for LiftImpureExpressions {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_variable_assignment<T: TypedExpression>(
        &mut self,
        assignment: VariableAssignment,
    ) -> PortedStatement<T> {
        let (name, expr, out) = match assignment {
            VariableAssignment::Normal { name, expr } => (name, expr, false),
            VariableAssignment::Out { name, expr } => (name, expr, true),
        };

        self.prefix.clear();
        let (name, expr) = self.map_any_assignment(name, *expr);
        let prefix = std::mem::take(&mut self.prefix);

        let assignment = if out {
            PortedStatement::VariableAssignment(VariableAssignment::Out {
                name,
                expr: Box::new(expr),
            })
        } else {
            PortedStatement::VariableAssignment(VariableAssignment::Normal {
                name,
                expr: Box::new(expr),
            })
        };

        if prefix.is_empty() {
            return assignment;
        }

        let mut statements: Vec<_> = prefix.into_iter().map(From::from).collect();
        statements.push(assignment);
        PortedStatement::Scope(statements)
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        self.prefix.clear();
        let condition = self.map_expression_bool(condition);
        let prefix = std::mem::take(&mut self.prefix);

        let r#if = PortedStatement::If {
            condition: Box::new(condition),
            then: self.map_scoped_statements(then),
            r#else: r#else.map(|r#else| self.map_scoped_statements(r#else)),
        };

        if prefix.is_empty() {
            return r#if;
        }

        let mut statements: Vec<_> = prefix.into_iter().map(From::from).collect();
        statements.push(r#if);
        PortedStatement::Scope(statements)
    }

    fn map_return<T: TypedExpression>(&mut self, expression: T) -> PortedStatement<T> {
        self.prefix.clear();
        let expression = expression.map(self);
        let prefix = std::mem::take(&mut self.prefix);

        let r#return = PortedStatement::Return(Box::new(expression));

        if prefix.is_empty() {
            return r#return;
        }

        let mut statements: Vec<_> = prefix.into_iter().map(From::from).collect();
        statements.push(r#return);
        PortedStatement::Scope(statements)
    }

    fn map_match_i32<T: TypedExpression>(
        &mut self,
        expression: ExpressionI32,
        cases: VecMap<Option<i32>, Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        self.prefix.clear();
        let expression = self.map_expression_i32(expression);
        let prefix = std::mem::take(&mut self.prefix);

        let r#match = PortedStatement::MatchI32 {
            expression: Box::new(expression),
            cases: cases
                .into_iter()
                .map(|(case, statements)| (case, self.map_scoped_statements(statements)))
                .collect(),
        };

        if prefix.is_empty() {
            return r#match;
        }

        let mut statements: Vec<_> = prefix.into_iter().map(From::from).collect();
        statements.push(r#match);
        PortedStatement::Scope(statements)
    }

    fn map_function_call_statement<T: TypedExpression>(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> PortedStatement<T> {
        self.prefix.clear();
        let (name, arguments) = self.map_any_function_call(name, arguments);
        let prefix = std::mem::take(&mut self.prefix);

        let call = PortedStatement::FunctionCall { name, arguments };

        if prefix.is_empty() {
            return call;
        }

        let mut statements: Vec<_> = prefix.into_iter().map(From::from).collect();
        statements.push(call);
        PortedStatement::Scope(statements)
    }

    fn map_print<T: TypedExpression>(
        &mut self,
        format: Vec<String>,
        arguments: Vec<AnyExpression>,
    ) -> PortedStatement<T> {
        self.prefix.clear();
        let arguments = arguments
            .into_iter()
            .map(|argument| self.map_any_expression(argument))
            .collect();
        let prefix = std::mem::take(&mut self.prefix);

        let print = PortedStatement::Print { format, arguments };

        if prefix.is_empty() {
            return print;
        }

        let mut statements: Vec<_> = prefix.into_iter().map(From::from).collect();
        statements.push(print);
        PortedStatement::Scope(statements)
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_expression_bool_greater(&mut self, comparison: Comparison) -> ExpressionBool {
        let purity = comparison.purity();

        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::Greater(Comparison::F16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f16(*right),
                    self,
                )),
            }),
            Comparison::F32 { left, right } => ExpressionBool::Greater(Comparison::F32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f32(*right),
                    self,
                )),
            }),
            Comparison::F64 { left, right } => ExpressionBool::Greater(Comparison::F64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f64(*right),
                    self,
                )),
            }),
            Comparison::U16 { left, right } => ExpressionBool::Greater(Comparison::U16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u16(*right),
                    self,
                )),
            }),
            Comparison::U32 { left, right } => ExpressionBool::Greater(Comparison::U32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u32(*right),
                    self,
                )),
            }),
            Comparison::I32 { left, right } => ExpressionBool::Greater(Comparison::I32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i32(*right),
                    self,
                )),
            }),
            Comparison::U64 { left, right } => ExpressionBool::Greater(Comparison::U64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u64(*right),
                    self,
                )),
            }),
            Comparison::I64 { left, right } => ExpressionBool::Greater(Comparison::I64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i64(*right),
                    self,
                )),
            }),
            Comparison::U128 { left, right } => ExpressionBool::Greater(Comparison::U128 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u128(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u128(*right),
                    self,
                )),
            }),
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_expression_bool_greater_or_equal(&mut self, comparison: Comparison) -> ExpressionBool {
        let purity = comparison.purity();

        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::F16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f16(*right),
                    self,
                )),
            }),
            Comparison::F32 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::F32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f32(*right),
                    self,
                )),
            }),
            Comparison::F64 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::F64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f64(*right),
                    self,
                )),
            }),
            Comparison::U16 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u16(*right),
                    self,
                )),
            }),
            Comparison::U32 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u32(*right),
                    self,
                )),
            }),
            Comparison::I32 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::I32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i32(*right),
                    self,
                )),
            }),
            Comparison::U64 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u64(*right),
                    self,
                )),
            }),
            Comparison::I64 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::I64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i64(*right),
                    self,
                )),
            }),
            Comparison::U128 { left, right } => ExpressionBool::GreaterOrEqual(Comparison::U128 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u128(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u128(*right),
                    self,
                )),
            }),
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_expression_bool_less(&mut self, comparison: Comparison) -> ExpressionBool {
        let purity = comparison.purity();

        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::Less(Comparison::F16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f16(*right),
                    self,
                )),
            }),
            Comparison::F32 { left, right } => ExpressionBool::Less(Comparison::F32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f32(*right),
                    self,
                )),
            }),
            Comparison::F64 { left, right } => ExpressionBool::Less(Comparison::F64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f64(*right),
                    self,
                )),
            }),
            Comparison::U16 { left, right } => ExpressionBool::Less(Comparison::U16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u16(*right),
                    self,
                )),
            }),
            Comparison::U32 { left, right } => ExpressionBool::Less(Comparison::U32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u32(*right),
                    self,
                )),
            }),
            Comparison::I32 { left, right } => ExpressionBool::Less(Comparison::I32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i32(*right),
                    self,
                )),
            }),
            Comparison::U64 { left, right } => ExpressionBool::Less(Comparison::U64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u64(*right),
                    self,
                )),
            }),
            Comparison::I64 { left, right } => ExpressionBool::Less(Comparison::I64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i64(*right),
                    self,
                )),
            }),
            Comparison::U128 { left, right } => ExpressionBool::Less(Comparison::U128 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u128(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u128(*right),
                    self,
                )),
            }),
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_expression_bool_less_or_equal(&mut self, comparison: Comparison) -> ExpressionBool {
        let purity = comparison.purity();

        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::LessOrEqual(Comparison::F16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f16(*right),
                    self,
                )),
            }),
            Comparison::F32 { left, right } => ExpressionBool::LessOrEqual(Comparison::F32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f32(*right),
                    self,
                )),
            }),
            Comparison::F64 { left, right } => ExpressionBool::LessOrEqual(Comparison::F64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f64(*right),
                    self,
                )),
            }),
            Comparison::U16 { left, right } => ExpressionBool::LessOrEqual(Comparison::U16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u16(*right),
                    self,
                )),
            }),
            Comparison::U32 { left, right } => ExpressionBool::LessOrEqual(Comparison::U32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u32(*right),
                    self,
                )),
            }),
            Comparison::I32 { left, right } => ExpressionBool::LessOrEqual(Comparison::I32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i32(*right),
                    self,
                )),
            }),
            Comparison::U64 { left, right } => ExpressionBool::LessOrEqual(Comparison::U64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u64(*right),
                    self,
                )),
            }),
            Comparison::I64 { left, right } => ExpressionBool::LessOrEqual(Comparison::I64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i64(*right),
                    self,
                )),
            }),
            Comparison::U128 { left, right } => ExpressionBool::LessOrEqual(Comparison::U128 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u128(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u128(*right),
                    self,
                )),
            }),
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_expression_bool_equals(&mut self, comparison: Comparison) -> ExpressionBool {
        let purity = comparison.purity();

        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::Equals(Comparison::F16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f16(*right),
                    self,
                )),
            }),
            Comparison::F32 { left, right } => ExpressionBool::Equals(Comparison::F32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f32(*right),
                    self,
                )),
            }),
            Comparison::F64 { left, right } => ExpressionBool::Equals(Comparison::F64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f64(*right),
                    self,
                )),
            }),
            Comparison::U16 { left, right } => ExpressionBool::Equals(Comparison::U16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u16(*right),
                    self,
                )),
            }),
            Comparison::U32 { left, right } => ExpressionBool::Equals(Comparison::U32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u32(*right),
                    self,
                )),
            }),
            Comparison::I32 { left, right } => ExpressionBool::Equals(Comparison::I32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i32(*right),
                    self,
                )),
            }),
            Comparison::U64 { left, right } => ExpressionBool::Equals(Comparison::U64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u64(*right),
                    self,
                )),
            }),
            Comparison::I64 { left, right } => ExpressionBool::Equals(Comparison::I64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i64(*right),
                    self,
                )),
            }),
            Comparison::U128 { left, right } => ExpressionBool::Equals(Comparison::U128 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u128(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u128(*right),
                    self,
                )),
            }),
        }
    }

    #[expect(clippy::too_many_lines)] // FIXME
    fn map_expression_bool_not_equal(&mut self, comparison: Comparison) -> ExpressionBool {
        let purity = comparison.purity();

        match comparison {
            Comparison::F16 { left, right } => ExpressionBool::NotEqual(Comparison::F16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f16(*right),
                    self,
                )),
            }),
            Comparison::F32 { left, right } => ExpressionBool::NotEqual(Comparison::F32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f32(*right),
                    self,
                )),
            }),
            Comparison::F64 { left, right } => ExpressionBool::NotEqual(Comparison::F64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_f64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_f64(*right),
                    self,
                )),
            }),
            Comparison::U16 { left, right } => ExpressionBool::NotEqual(Comparison::U16 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u16(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u16(*right),
                    self,
                )),
            }),
            Comparison::U32 { left, right } => ExpressionBool::NotEqual(Comparison::U32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u32(*right),
                    self,
                )),
            }),
            Comparison::I32 { left, right } => ExpressionBool::NotEqual(Comparison::I32 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i32(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i32(*right),
                    self,
                )),
            }),
            Comparison::U64 { left, right } => ExpressionBool::NotEqual(Comparison::U64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u64(*right),
                    self,
                )),
            }),
            Comparison::I64 { left, right } => ExpressionBool::NotEqual(Comparison::I64 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_i64(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_i64(*right),
                    self,
                )),
            }),
            Comparison::U128 { left, right } => ExpressionBool::NotEqual(Comparison::U128 {
                left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    left.purity(),
                    self.map_expression_u128(*left),
                    self,
                )),
                right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                    purity,
                    right.purity(),
                    self.map_expression_u128(*right),
                    self,
                )),
            }),
        }
    }

    fn map_expression_bool_logical_and(
        &mut self,
        lhs: ExpressionBool,
        rhs: ExpressionBool,
    ) -> ExpressionBool {
        let purity = lhs.purity().min(rhs.purity());

        ExpressionBool::LogicalAnd {
            lhs: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                lhs.purity(),
                self.map_expression_bool(lhs),
                self,
            )),
            rhs: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                rhs.purity(),
                self.map_expression_bool(rhs),
                self,
            )),
        }
    }

    fn map_expression_bool_logical_or(
        &mut self,
        lhs: ExpressionBool,
        rhs: ExpressionBool,
    ) -> ExpressionBool {
        let purity = lhs.purity().min(rhs.purity());

        ExpressionBool::LogicalOr {
            lhs: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                lhs.purity(),
                self.map_expression_bool(lhs),
                self,
            )),
            rhs: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                rhs.purity(),
                self.map_expression_bool(rhs),
                self,
            )),
        }
    }

    fn map_expression_bool_logical_xor(
        &mut self,
        lhs: ExpressionBool,
        rhs: ExpressionBool,
    ) -> ExpressionBool {
        let purity = lhs.purity().min(rhs.purity());

        ExpressionBool::LogicalXor {
            lhs: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                lhs.purity(),
                self.map_expression_bool(lhs),
                self,
            )),
            rhs: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                rhs.purity(),
                self.map_expression_bool(rhs),
                self,
            )),
        }
    }

    fn map_expression_f16_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF16,
        r#else: ExpressionF16,
    ) -> ExpressionF16 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionF16::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_f16_add(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        let purity = left.purity().min(right.purity());

        ExpressionF16::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f16(right),
                self,
            )),
        }
    }

    fn map_expression_f16_subtract(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        let purity = left.purity().min(right.purity());

        ExpressionF16::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f16(right),
                self,
            )),
        }
    }

    fn map_expression_f16_multiply(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        let purity = left.purity().min(right.purity());

        ExpressionF16::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f16(right),
                self,
            )),
        }
    }

    fn map_expression_f16_divide(
        &mut self,
        left: ExpressionF16,
        right: ExpressionF16,
    ) -> ExpressionF16 {
        let purity = left.purity().min(right.purity());

        ExpressionF16::Divide {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f16(right),
                self,
            )),
        }
    }

    fn map_expression_f16_index(
        &mut self,
        table: ExpressionTableF16,
        index: ExpressionUsize,
    ) -> ExpressionF16 {
        let purity = table.purity().min(index.purity());

        ExpressionF16::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f16(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_f16_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionF16 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionF16::FunctionCall { name, arguments })
    }

    fn map_any_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> (String, Vec<AnyExpression>) {
        let mut purity = Purity::Pure;
        for argument in &arguments {
            purity = purity.min(argument.purity());
        }

        (
            name,
            arguments
                .into_iter()
                .map(|argument| {
                    Self::prefix_subexpression_if_maybe_pure(
                        purity,
                        argument.purity(),
                        self.map_any_expression(argument),
                        self,
                    )
                })
                .collect(),
        )
    }

    fn map_expression_f32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF32,
        r#else: ExpressionF32,
    ) -> ExpressionF32 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionF32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_f32_add(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_subtract(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_multiply(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_divide(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::Divide {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_fused_multiply_add(
        &mut self,
        a: ExpressionF32,
        b: ExpressionF32,
        c: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = a.purity().min(b.purity()).min(c.purity());

        ExpressionF32::FusedMultiplyAdd {
            a: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                a.purity(),
                self.map_expression_f32(a),
                self,
            )),
            b: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                b.purity(),
                self.map_expression_f32(b),
                self,
            )),
            c: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                c.purity(),
                self.map_expression_f32(c),
                self,
            )),
        }
    }

    fn map_expression_f32_copysign(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::Copysign {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_fmin(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::FMin {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_fmax(
        &mut self,
        left: ExpressionF32,
        right: ExpressionF32,
    ) -> ExpressionF32 {
        let purity = left.purity().min(right.purity());

        ExpressionF32::FMax {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f32(right),
                self,
            )),
        }
    }

    fn map_expression_f32_index(
        &mut self,
        table: ExpressionTableF32,
        index: ExpressionUsize,
    ) -> ExpressionF32 {
        let purity = table.purity().min(index.purity());

        ExpressionF32::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f32(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_f32_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionF32 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionF32::FunctionCall { name, arguments })
    }

    fn map_expression_f64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF64,
        r#else: ExpressionF64,
    ) -> ExpressionF64 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionF64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_f64_add(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = left.purity().min(right.purity());

        ExpressionF64::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f64(right),
                self,
            )),
        }
    }

    fn map_expression_f64_subtract(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = left.purity().min(right.purity());

        ExpressionF64::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f64(right),
                self,
            )),
        }
    }

    fn map_expression_f64_multiply(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = left.purity().min(right.purity());

        ExpressionF64::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f64(right),
                self,
            )),
        }
    }

    fn map_expression_f64_divide(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = left.purity().min(right.purity());

        ExpressionF64::Divide {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f64(right),
                self,
            )),
        }
    }

    fn map_expression_f64_fused_multiply_add(
        &mut self,
        a: ExpressionF64,
        b: ExpressionF64,
        c: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = a.purity().min(b.purity()).min(c.purity());

        ExpressionF64::FusedMultiplyAdd {
            a: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                a.purity(),
                self.map_expression_f64(a),
                self,
            )),
            b: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                b.purity(),
                self.map_expression_f64(b),
                self,
            )),
            c: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                c.purity(),
                self.map_expression_f64(c),
                self,
            )),
        }
    }

    fn map_expression_f64_copysign(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = left.purity().min(right.purity());

        ExpressionF64::Copysign {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f64(right),
                self,
            )),
        }
    }

    fn map_expression_f64_fmax(
        &mut self,
        left: ExpressionF64,
        right: ExpressionF64,
    ) -> ExpressionF64 {
        let purity = left.purity().min(right.purity());

        ExpressionF64::FMax {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_f64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_f64(right),
                self,
            )),
        }
    }

    fn map_expression_f64_load_exponent(
        &mut self,
        x: ExpressionF64,
        exp: ExpressionI32,
    ) -> ExpressionF64 {
        let purity = x.purity().min(exp.purity());

        ExpressionF64::LoadExponent {
            x: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                x.purity(),
                self.map_expression_f64(x),
                self,
            )),
            exp: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                exp.purity(),
                self.map_expression_i32(exp),
                self,
            )),
        }
    }

    fn map_expression_f64_index(
        &mut self,
        table: ExpressionTableF64,
        index: ExpressionUsize,
    ) -> ExpressionF64 {
        let purity = table.purity().min(index.purity());

        ExpressionF64::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f64(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_f64_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionF64 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionF64::FunctionCall { name, arguments })
    }

    fn map_expression_u16_binary_and(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        let purity = left.purity().min(right.purity());

        ExpressionU16::BinaryAnd {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u16(right),
                self,
            )),
        }
    }

    fn map_expression_u16_binary_or(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        let purity = left.purity().min(right.purity());

        ExpressionU16::BinaryOr {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u16(right),
                self,
            )),
        }
    }

    fn map_expression_u16_binary_xor(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        let purity = left.purity().min(right.purity());

        ExpressionU16::BinaryXor {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u16(right),
                self,
            )),
        }
    }

    fn map_expression_u16_shift_left(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        let purity = left.purity().min(right.purity());

        ExpressionU16::ShiftLeft {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u16(right),
                self,
            )),
        }
    }

    fn map_expression_u16_shift_right(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        let purity = left.purity().min(right.purity());

        ExpressionU16::ShiftRight {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u16(right),
                self,
            )),
        }
    }

    fn map_expression_u16_modulo(
        &mut self,
        left: ExpressionU16,
        right: ExpressionU16,
    ) -> ExpressionU16 {
        let purity = left.purity().min(right.purity());

        ExpressionU16::Modulo {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u16(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u16(right),
                self,
            )),
        }
    }

    fn map_expression_u16_index(
        &mut self,
        table: ExpressionTableU16,
        index: ExpressionUsize,
    ) -> ExpressionU16 {
        let purity = table.purity().min(index.purity());

        ExpressionU16::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u16(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_u16_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU16 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionU16::FunctionCall { name, arguments })
    }

    fn map_expression_u32_binary_and(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::BinaryAnd {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_binary_or(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::BinaryOr {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_binary_xor(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::BinaryXor {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_shift_left(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::ShiftLeft {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_shift_right(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::ShiftRight {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_add(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_subtract(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_post_decrement(&mut self, name: String) -> ExpressionU32 {
        let name = self.map_any_identifier(name);
        self.add_to_prefix(ExpressionU32::PostDecrement(name))
    }

    fn map_expression_u32_multiply(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_divide(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::Divide {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_modulo(
        &mut self,
        left: ExpressionU32,
        right: ExpressionU32,
    ) -> ExpressionU32 {
        let purity = left.purity().min(right.purity());

        ExpressionU32::Modulo {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u32(right),
                self,
            )),
        }
    }

    fn map_expression_u32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU32,
        r#else: ExpressionU32,
    ) -> ExpressionU32 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionU32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_u32_index(
        &mut self,
        table: ExpressionTableU32,
        index: ExpressionUsize,
    ) -> ExpressionU32 {
        let purity = table.purity().min(index.purity());

        ExpressionU32::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u32(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_u32_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU32 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionU32::FunctionCall { name, arguments })
    }

    fn map_expression_i32_binary_and(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::BinaryAnd {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_binary_or(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::BinaryOr {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_binary_xor(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::BinaryXor {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_shift_left(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::ShiftLeft {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_shift_right(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::ShiftRight {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_add(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_subtract(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_pre_decrement(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        self.add_to_prefix(ExpressionI32::PreDecrement(name))
    }

    fn map_expression_i32_post_increment(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        self.add_to_prefix(ExpressionI32::PostIncrement(name))
    }

    fn map_expression_i32_post_decrement(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        self.add_to_prefix(ExpressionI32::PostDecrement(name))
    }

    fn map_expression_i32_multiply(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_divide(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::Divide {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_modulo(
        &mut self,
        left: ExpressionI32,
        right: ExpressionI32,
    ) -> ExpressionI32 {
        let purity = left.purity().min(right.purity());

        ExpressionI32::Modulo {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i32(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i32(right),
                self,
            )),
        }
    }

    fn map_expression_i32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionI32,
        r#else: ExpressionI32,
    ) -> ExpressionI32 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionI32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_i32_index(
        &mut self,
        table: ExpressionTableI32,
        index: ExpressionUsize,
    ) -> ExpressionI32 {
        let purity = table.purity().min(index.purity());

        ExpressionI32::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_i32(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_i32_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionI32 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionI32::FunctionCall { name, arguments })
    }

    fn map_expression_u64_binary_and(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::BinaryAnd {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_binary_or(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::BinaryOr {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_binary_xor(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::BinaryXor {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_shift_left(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::ShiftLeft {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_shift_right(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::ShiftRight {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_add(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_subtract(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_multiply(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_divide(
        &mut self,
        left: ExpressionU64,
        right: ExpressionU64,
    ) -> ExpressionU64 {
        let purity = left.purity().min(right.purity());

        ExpressionU64::Divide {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u64(right),
                self,
            )),
        }
    }

    fn map_expression_u64_index(
        &mut self,
        table: ExpressionTableU64,
        index: ExpressionUsize,
    ) -> ExpressionU64 {
        let purity = table.purity().min(index.purity());

        ExpressionU64::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u64(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_u64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU64,
        r#else: ExpressionU64,
    ) -> ExpressionU64 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionU64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_u64_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU64 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionU64::FunctionCall { name, arguments })
    }

    fn map_expression_i64_binary_and(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::BinaryAnd {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_binary_or(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::BinaryOr {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_binary_xor(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::BinaryXor {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_shift_left(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::ShiftLeft {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_shift_right(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::ShiftRight {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_add(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_subtract(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_multiply(
        &mut self,
        left: ExpressionI64,
        right: ExpressionI64,
    ) -> ExpressionI64 {
        let purity = left.purity().min(right.purity());

        ExpressionI64::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_i64(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_i64(right),
                self,
            )),
        }
    }

    fn map_expression_i64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionI64,
        r#else: ExpressionI64,
    ) -> ExpressionI64 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionI64::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_i64_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionI64 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionI64::FunctionCall { name, arguments })
    }

    fn map_expression_u128_binary_and(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::BinaryAnd {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_binary_or(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::BinaryOr {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_binary_xor(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::BinaryXor {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_shift_left(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::ShiftLeft {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_shift_right(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::ShiftRight {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_add(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::Add {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_subtract(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::Subtract {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_multiply(
        &mut self,
        left: ExpressionU128,
        right: ExpressionU128,
    ) -> ExpressionU128 {
        let purity = left.purity().min(right.purity());

        ExpressionU128::Multiply {
            left: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                left.purity(),
                self.map_expression_u128(left),
                self,
            )),
            right: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                right.purity(),
                self.map_expression_u128(right),
                self,
            )),
        }
    }

    fn map_expression_u128_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU128,
        r#else: ExpressionU128,
    ) -> ExpressionU128 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionU128::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_u128_index(
        &mut self,
        table: ExpressionTableU128,
        index: ExpressionUsize,
    ) -> ExpressionU128 {
        let purity = table.purity().min(index.purity());

        ExpressionU128::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u128(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_u128_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionU128 {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionU128::FunctionCall { name, arguments })
    }

    fn map_expression_table_f16_index(
        &mut self,
        table: ExpressionTableF16,
        index: ExpressionUsize,
    ) -> ExpressionTableF16 {
        let purity = table.purity().min(index.purity());

        ExpressionTableF16::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f16(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_f16_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionTableF16,
        r#else: ExpressionTableF16,
    ) -> ExpressionTableF16 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionTableF16::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_table_f32_index(
        &mut self,
        table: ExpressionTableF32,
        index: ExpressionUsize,
    ) -> ExpressionTableF32 {
        let purity = table.purity().min(index.purity());

        ExpressionTableF32::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f32(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_f32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionTableF32,
        r#else: ExpressionTableF32,
    ) -> ExpressionTableF32 {
        self.map_any_conditional(condition, then, r#else, |condition, then, r#else| {
            ExpressionTableF32::Conditional {
                condition: Box::new(condition),
                then: Box::new(then),
                r#else: Box::new(r#else),
            }
        })
    }

    fn map_expression_table_f64_dynamic(
        &mut self,
        mut value: ndarray::Array<ExpressionF64, IxDyn>,
    ) -> ExpressionTableF64 {
        let mut purity = Purity::Pure;
        value.for_each(|expr| {
            purity = purity.min(expr.purity());
        });

        value.mapv_inplace(|expr| {
            Self::prefix_subexpression_if_maybe_pure(
                purity,
                expr.purity(),
                self.map_expression_f64(expr),
                self,
            )
        });

        ExpressionTableF64::Dynamic(value)
    }

    fn map_expression_table_f64_index(
        &mut self,
        table: ExpressionTableF64,
        index: ExpressionUsize,
    ) -> ExpressionTableF64 {
        let purity = table.purity().min(index.purity());

        ExpressionTableF64::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f64(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_f64_slice_from(
        &mut self,
        table: ExpressionTableF64,
        start: ExpressionUsize,
    ) -> ExpressionTableF64 {
        let purity = table.purity().min(start.purity());

        ExpressionTableF64::SliceFrom {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_f64(table),
                self,
            )),
            start: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                start.purity(),
                self.map_expression_usize(start),
                self,
            )),
        }
    }

    fn map_expression_table_u16_index(
        &mut self,
        table: ExpressionTableU16,
        index: ExpressionUsize,
    ) -> ExpressionTableU16 {
        let purity = table.purity().min(index.purity());

        ExpressionTableU16::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u16(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_u32_index(
        &mut self,
        table: ExpressionTableU32,
        index: ExpressionUsize,
    ) -> ExpressionTableU32 {
        let purity = table.purity().min(index.purity());

        ExpressionTableU32::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u32(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_i32_index(
        &mut self,
        table: ExpressionTableI32,
        index: ExpressionUsize,
    ) -> ExpressionTableI32 {
        let purity = table.purity().min(index.purity());

        ExpressionTableI32::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_i32(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_u64_index(
        &mut self,
        table: ExpressionTableU64,
        index: ExpressionUsize,
    ) -> ExpressionTableU64 {
        let purity = table.purity().min(index.purity());

        ExpressionTableU64::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u64(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_table_u128_index(
        &mut self,
        table: ExpressionTableU128,
        index: ExpressionUsize,
    ) -> ExpressionTableU128 {
        let purity = table.purity().min(index.purity());

        ExpressionTableU128::Index {
            table: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                table.purity(),
                self.map_expression_table_u128(table),
                self,
            )),
            index: Box::new(Self::prefix_subexpression_if_maybe_pure(
                purity,
                index.purity(),
                self.map_expression_usize(index),
                self,
            )),
        }
    }

    fn map_expression_unit_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionUnit {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.prefix
            .push(MiniPortedStatement::FunctionCall { name, arguments });
        ExpressionUnit::Unit
    }

    fn map_expression_floating_exception_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> ExpressionFloatingException {
        let (name, arguments) = self.map_any_function_call(name, arguments);
        self.add_to_prefix(ExpressionFloatingException::FunctionCall { name, arguments })
    }
}

pub struct MatchIntoIfs {
    frames: Vec<VecMap<String, String>>,
}

impl MatchIntoIfs {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self { frames: Vec::new() }.map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn allocate_variable(&mut self, name: String) -> String {
        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .last_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }
}

impl Mapper for MatchIntoIfs {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    fn map_match_i32<T: TypedExpression>(
        &mut self,
        expression: ExpressionI32,
        cases: VecMap<Option<i32>, Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let expr = self.allocate_variable(String::from("expr"));

        let mut statements = Vec::with_capacity(2 + cases.len());
        statements.push(PortedStatement::VariableDeclaration(VariableDeclaration {
            name: expr.clone(),
            ty: Type::I32,
        }));
        statements.push(PortedStatement::VariableAssignment(
            VariableAssignment::Normal {
                name: expr.clone(),
                expr: Box::new(AnyExpression::I32(expression)),
            },
        ));

        let mut all_cases = Vec::with_capacity(cases.len());
        let mut only_one_final_else = true;
        for (case, body) in cases {
            assert!(only_one_final_else);
            if let Some(case) = case {
                statements.push(PortedStatement::If {
                    condition: Box::new(ExpressionBool::Equals(Comparison::I32 {
                        left: Box::new(ExpressionI32::Identifier(expr.clone())),
                        right: Box::new(ExpressionI32::Constant(case)),
                    })),
                    then: body,
                    r#else: None,
                });
                all_cases.push(case);
            } else {
                only_one_final_else = false;
                statements.push(PortedStatement::If {
                    condition: Box::new(
                        all_cases
                            .iter()
                            .map(|case| {
                                ExpressionBool::NotEqual(Comparison::I32 {
                                    left: Box::new(ExpressionI32::Identifier(expr.clone())),
                                    right: Box::new(ExpressionI32::Constant(*case)),
                                })
                            })
                            .reduce(|lhs, rhs| ExpressionBool::LogicalAnd {
                                lhs: Box::new(lhs),
                                rhs: Box::new(rhs),
                            })
                            .unwrap_or(ExpressionBool::Constant(true)),
                    ),
                    then: body,
                    r#else: None,
                });
            }
        }

        PortedStatement::Scope(statements)
    }
}

pub struct ConstantFolder {
    constants: VecMap<String, ConstantExpression>,
    frames: Vec<VecMap<String, (bool, Option<ConstantExpression>)>>,
    tainted: Vec<VecSet<String>>,
}

impl ConstantFolder {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            constants: VecMap::new(),
            frames: Vec::new(),
            tainted: Vec::new(),
        }
        .map_port(port)
    }

    fn define_variable(&mut self, name: String, ty: &Type) {
        #[expect(clippy::unwrap_used)]
        self.frames
            .last_mut()
            .unwrap()
            .insert(name, (matches!(ty, Type::Out(_)), None));
    }

    fn assign_variable(&mut self, name: String, value: Option<ConstantExpression>) {
        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()).rev() {
            if let Some((_out, x)) = frame.get_mut(&name) {
                *x = value;
                tainted.insert(name);
                return;
            }
        }
        #[expect(clippy::panic)]
        {
            panic!("assignment variable {name} not found")
        }
    }

    fn resolve_variable(&self, name: &str) -> Option<&ConstantExpression> {
        for frame in self.frames.iter().rev() {
            if let Some((out, x)) = frame.get(name) {
                if *out {
                    return None;
                }
                return x.as_ref();
            }
        }
        if let Some(x) = self.constants.get(name) {
            return Some(x);
        }
        #[expect(clippy::panic)]
        {
            panic!("normal variable {name} not found")
        }
    }

    fn resolve_variable_deref(&self, name: &str) -> Option<&ConstantExpression> {
        for frame in self.frames.iter().rev() {
            if let Some((out, x)) = frame.get(name) {
                assert!(*out);
                return x.as_ref();
            }
        }
        if let Some(x) = self.constants.get(name) {
            return Some(x);
        }
        #[expect(clippy::panic)]
        {
            panic!("variable deref {name} not found")
        }
    }

    fn taint_variable(&mut self, name: String) {
        for (frame, tainted) in self.frames.iter().zip(self.tainted.iter_mut()).rev() {
            if frame.contains_key(&name) {
                tainted.insert(name);
                return;
            }
        }
        #[expect(clippy::panic)]
        {
            panic!("tainted variable {name} not found")
        }
    }
}

impl Mapper for ConstantFolder {
    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        let constants: VecMap<String, ConstantExpression> = constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect();
        self.constants = constants.clone();
        constants
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.clear();
        self.tainted.clear();
        self.frames.push(VecMap::new());
        self.tainted.push(VecSet::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.tainted.pop();
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| {
                let r#type = self.map_type(r#type);
                self.define_variable(name.clone(), &r#type);
                (name, r#type)
            })
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        self.tainted.push(VecSet::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.tainted.pop();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        self.define_variable(name.clone(), &ty);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_assignment(
        &mut self,
        name: String,
        expression: AnyExpression,
    ) -> (String, AnyExpression) {
        let name = self.map_any_identifier(name);
        let expression = self.map_any_expression(expression).constant_fold();

        let value = match expression {
            AnyExpression::F16(ExpressionF16::Constant(x)) => Some(ConstantExpression::F16(x)),
            AnyExpression::F32(ExpressionF32::Constant(x)) => Some(ConstantExpression::F32(x)),
            AnyExpression::F64(ExpressionF64::Constant(x)) => Some(ConstantExpression::F64(x)),
            AnyExpression::U16(ExpressionU16::Constant(x)) => Some(ConstantExpression::U16(x)),
            AnyExpression::U32(ExpressionU32::Constant(x)) => Some(ConstantExpression::U32(x)),
            AnyExpression::I32(ExpressionI32::Constant(x)) => Some(ConstantExpression::I32(x)),
            AnyExpression::U64(ExpressionU64::Constant(x)) => Some(ConstantExpression::U64(x)),
            AnyExpression::I64(ExpressionI64::Constant(x)) => Some(ConstantExpression::I64(x)),
            AnyExpression::U128(ExpressionU128::Constant(x)) => Some(ConstantExpression::U128(x)),
            AnyExpression::TableF16(ExpressionTableF16::Constant(ref x)) => {
                Some(ConstantExpression::TableF16(x.clone()))
            }
            AnyExpression::TableF32(ExpressionTableF32::Constant(ref x)) => {
                Some(ConstantExpression::TableF32(x.clone()))
            }
            AnyExpression::TableF64(ExpressionTableF64::Constant(ref x)) => {
                Some(ConstantExpression::TableF64(x.clone()))
            }
            AnyExpression::TableU16(ExpressionTableU16::Constant(ref x)) => {
                Some(ConstantExpression::TableU16(x.clone()))
            }
            AnyExpression::TableU32(ExpressionTableU32::Constant(ref x)) => {
                Some(ConstantExpression::TableU32(x.clone()))
            }
            AnyExpression::TableI32(ExpressionTableI32::Constant(ref x)) => {
                Some(ConstantExpression::TableI32(x.clone()))
            }
            AnyExpression::TableU64(ExpressionTableU64::Constant(ref x)) => {
                Some(ConstantExpression::TableU64(x.clone()))
            }
            AnyExpression::TableU128(ExpressionTableU128::Constant(ref x)) => {
                Some(ConstantExpression::TableU128(x.clone()))
            }
            _ => None,
        };

        self.assign_variable(name.clone(), value);

        (name, expression)
    }

    fn map_loop<T: TypedExpression>(
        &mut self,
        body: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_body = self.map_scoped_statements(body.clone());

        if self.tainted.iter().all(VecSet::is_empty) {
            self.tainted = old_tainted;
            return PortedStatement::Loop(new_body);
        }

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        self.tainted = old_tainted;

        let new_body = self.map_scoped_statements(body);

        PortedStatement::Loop(new_body)
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_scoped_statements(then);
        self.frames.clone_from(&old_frames);

        let new_else = r#else.map(|r#else| self.map_scoped_statements(r#else));
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        match new_condition.constant_fold() {
            ExpressionBool::Constant(true) => PortedStatement::Scope(new_then),
            ExpressionBool::Constant(false) => new_else.map_or(PortedStatement::Noop, |new_else| {
                PortedStatement::Scope(new_else)
            }),
            new_condition => PortedStatement::If {
                condition: Box::new(new_condition),
                then: new_then,
                r#else: new_else,
            },
        }
    }

    fn map_match_i32<T: TypedExpression>(
        &mut self,
        expression: ExpressionI32,
        cases: VecMap<Option<i32>, Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_expression = self.map_expression_i32(expression);

        let old_frames = self.frames.clone();

        let mut new_cases: VecMap<Option<i32>, Vec<PortedStatement<T>>> = cases
            .into_iter()
            .map(|(case, statements)| {
                let statements = self.map_scoped_statements(statements);
                self.frames.clone_from(&old_frames);
                (case, statements)
            })
            .collect();

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        match new_expression.constant_fold() {
            #[expect(clippy::option_if_let_else)]
            ExpressionI32::Constant(x) => match new_cases.remove(&Some(x)) {
                Some(case) => PortedStatement::Scope(case),
                None => match new_cases.remove(&None) {
                    Some(case) => PortedStatement::Scope(case),
                    None => PortedStatement::Noop,
                },
            },
            new_expression => PortedStatement::MatchI32 {
                expression: Box::new(new_expression),
                cases: new_cases,
            },
        }
    }

    fn map_expression_f16_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF16,
        r#else: ExpressionF16,
    ) -> ExpressionF16 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_f16(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_f16(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionF16::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_f32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF32,
        r#else: ExpressionF32,
    ) -> ExpressionF32 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_f32(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_f32(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionF32::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_f64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionF64,
        r#else: ExpressionF64,
    ) -> ExpressionF64 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_f64(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_f64(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionF64::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_u32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU32,
        r#else: ExpressionU32,
    ) -> ExpressionU32 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_u32(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_u32(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionU32::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_i32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionI32,
        r#else: ExpressionI32,
    ) -> ExpressionI32 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_i32(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_i32(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionI32::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_u64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU64,
        r#else: ExpressionU64,
    ) -> ExpressionU64 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_u64(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_u64(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionU64::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_i64_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionI64,
        r#else: ExpressionI64,
    ) -> ExpressionI64 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_i64(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_i64(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionI64::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_u128_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionU128,
        r#else: ExpressionU128,
    ) -> ExpressionU128 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_u128(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_u128(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionU128::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_table_f16_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionTableF16,
        r#else: ExpressionTableF16,
    ) -> ExpressionTableF16 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_table_f16(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_table_f16(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionTableF16::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_expression_table_f32_conditional(
        &mut self,
        condition: ExpressionBool,
        then: ExpressionTableF32,
        r#else: ExpressionTableF32,
    ) -> ExpressionTableF32 {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let new_condition = self.map_expression_bool(condition);

        let old_frames = self.frames.clone();

        let new_then = self.map_expression_table_f32(then);
        self.frames.clone_from(&old_frames);

        let new_else = self.map_expression_table_f32(r#else);
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        ExpressionTableF32::Conditional {
            condition: Box::new(new_condition),
            then: Box::new(new_then),
            r#else: Box::new(new_else),
        }
    }

    fn map_any_function_call(
        &mut self,
        name: String,
        arguments: Vec<AnyExpression>,
    ) -> (String, Vec<AnyExpression>) {
        let new_tainted = vec![VecSet::new(); self.tainted.len()];
        let old_tainted = std::mem::replace(&mut self.tainted, new_tainted);

        let old_frames = self.frames.clone();

        let new_arguments = arguments
            .into_iter()
            .map(|argument| self.map_any_expression(argument).constant_fold())
            .collect();
        self.frames = old_frames;

        for (frame, tainted) in self.frames.iter_mut().zip(self.tainted.iter_mut()) {
            #[expect(clippy::unwrap_used)]
            for tainted in tainted.iter() {
                frame.get_mut(tainted).unwrap().1 = None;
            }
        }

        for (tainted, mut old_tainted) in self.tainted.iter_mut().zip(old_tainted) {
            tainted.append(&mut old_tainted);
        }

        (name, new_arguments)
    }

    fn map_expression_f16_identifier(&mut self, name: String) -> ExpressionF16 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionF16::Identifier(name),
            Some(ConstantExpression::F16(x)) => ExpressionF16::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_f32_identifier(&mut self, name: String) -> ExpressionF32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionF32::Identifier(name),
            Some(ConstantExpression::F32(x)) => ExpressionF32::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_f64_identifier(&mut self, name: String) -> ExpressionF64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionF64::Identifier(name),
            Some(ConstantExpression::F64(x)) => ExpressionF64::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_u16_identifier(&mut self, name: String) -> ExpressionU16 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionU16::Identifier(name),
            Some(ConstantExpression::U16(x)) => ExpressionU16::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_u32_identifier(&mut self, name: String) -> ExpressionU32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionU32::Identifier(name),
            Some(ConstantExpression::U32(x)) => ExpressionU32::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i32_identifier(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionI32::Identifier(name),
            Some(ConstantExpression::I32(x)) => ExpressionI32::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_u64_identifier(&mut self, name: String) -> ExpressionU64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionU64::Identifier(name),
            Some(ConstantExpression::U64(x)) => ExpressionU64::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i64_identifier(&mut self, name: String) -> ExpressionI64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionI64::Identifier(name),
            Some(ConstantExpression::I64(x)) => ExpressionI64::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_u128_identifier(&mut self, name: String) -> ExpressionU128 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionU128::Identifier(name),
            Some(ConstantExpression::U128(x)) => ExpressionU128::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_f16_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableF16 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableF16::Identifier { name, shape },
            Some(ConstantExpression::TableF16(x)) => ExpressionTableF16::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_f32_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableF32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableF32::Identifier { name, shape },
            Some(ConstantExpression::TableF32(x)) => ExpressionTableF32::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_f64_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableF64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableF64::Identifier { name, shape },
            Some(ConstantExpression::TableF64(x)) => ExpressionTableF64::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_u16_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU16 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableU16::Identifier { name, shape },
            Some(ConstantExpression::TableU16(x)) => ExpressionTableU16::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_u32_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableU32::Identifier { name, shape },
            Some(ConstantExpression::TableU32(x)) => ExpressionTableU32::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_i32_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableI32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableI32::Identifier { name, shape },
            Some(ConstantExpression::TableI32(x)) => ExpressionTableI32::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_u64_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableU64::Identifier { name, shape },
            Some(ConstantExpression::TableU64(x)) => ExpressionTableU64::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_table_u128_identifier(
        &mut self,
        name: String,
        shape: TableShapeVec,
    ) -> ExpressionTableU128 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => ExpressionTableU128::Identifier { name, shape },
            Some(ConstantExpression::TableU128(x)) => ExpressionTableU128::Constant(x.clone()),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_f64_deref(&mut self, name: String) -> ExpressionF64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable_deref(&name) {
            None => ExpressionF64::Deref(name),
            Some(ConstantExpression::F64(x)) => ExpressionF64::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i32_deref(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable_deref(&name) {
            None => ExpressionI32::Deref(name),
            Some(ConstantExpression::I32(x)) => ExpressionI32::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i64_deref(&mut self, name: String) -> ExpressionI64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable_deref(&name) {
            None => ExpressionI64::Deref(name),
            Some(ConstantExpression::I64(x)) => ExpressionI64::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_u64_deref(&mut self, name: String) -> ExpressionU64 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable_deref(&name) {
            None => ExpressionU64::Deref(name),
            Some(ConstantExpression::U64(x)) => ExpressionU64::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_u128_deref(&mut self, name: String) -> ExpressionU128 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable_deref(&name) {
            None => ExpressionU128::Deref(name),
            Some(ConstantExpression::U128(x)) => ExpressionU128::Constant(*x),
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    // pre/post in/de-crement have side-effects that need to be preserved
    fn map_expression_u32_post_decrement(&mut self, name: String) -> ExpressionU32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => {
                self.assign_variable(name.clone(), None);
                ExpressionU32::PostDecrement(name)
            }
            Some(ConstantExpression::U32(x)) => {
                let x = *x;
                self.assign_variable(name.clone(), Some(ConstantExpression::U32(x - 1)));
                ExpressionU32::PostDecrement(name)
            }
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i32_pre_decrement(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => {
                self.assign_variable(name.clone(), None);
                ExpressionI32::PreDecrement(name)
            }
            Some(ConstantExpression::I32(x)) => {
                let x = *x;
                self.assign_variable(name.clone(), Some(ConstantExpression::I32(x - 1)));
                ExpressionI32::PreDecrement(name)
            }
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i32_post_decrement(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => {
                self.assign_variable(name.clone(), None);
                ExpressionI32::PostDecrement(name)
            }
            Some(ConstantExpression::I32(x)) => {
                let x = *x;
                self.assign_variable(name.clone(), Some(ConstantExpression::I32(x - 1)));
                ExpressionI32::PostDecrement(name)
            }
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_i32_post_increment(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        match self.resolve_variable(&name) {
            None => {
                self.assign_variable(name.clone(), None);
                ExpressionI32::PostIncrement(name)
            }
            Some(ConstantExpression::I32(x)) => {
                let x = *x;
                self.assign_variable(name.clone(), Some(ConstantExpression::I32(x + 1)));
                ExpressionI32::PostIncrement(name)
            }
            #[expect(clippy::unreachable)]
            Some(_) => unreachable!(),
        }
    }

    fn map_expression_f64_as_mut(&mut self, name: String) -> ExpressionF64 {
        let name = self.map_any_identifier(name);
        self.taint_variable(name.clone());
        ExpressionF64::AsMut(name)
    }

    fn map_expression_i32_as_mut(&mut self, name: String) -> ExpressionI32 {
        let name = self.map_any_identifier(name);
        self.taint_variable(name.clone());
        ExpressionI32::AsMut(name)
    }

    fn map_expression_u64_as_mut(&mut self, name: String) -> ExpressionU64 {
        let name = self.map_any_identifier(name);
        self.taint_variable(name.clone());
        ExpressionU64::AsMut(name)
    }

    fn map_expression_i64_as_mut(&mut self, name: String) -> ExpressionI64 {
        let name = self.map_any_identifier(name);
        self.taint_variable(name.clone());
        ExpressionI64::AsMut(name)
    }

    fn map_expression_u128_as_mut(&mut self, name: String) -> ExpressionU128 {
        let name = self.map_any_identifier(name);
        self.taint_variable(name.clone());
        ExpressionU128::AsMut(name)
    }

    fn map_return<T: TypedExpression>(&mut self, expression: T) -> PortedStatement<T> {
        // explicitly do not fold constants through variables here
        //  so that vectorised out variables stay intact
        PortedStatement::Return(Box::new(expression.constant_fold()))
    }

    fn map_print<T: TypedExpression>(
        &mut self,
        format: Vec<String>,
        arguments: Vec<AnyExpression>,
    ) -> PortedStatement<T> {
        PortedStatement::Print {
            format,
            arguments: arguments
                .into_iter()
                .map(|argument| self.map_any_expression(argument).constant_fold())
                .collect(),
        }
    }
}

pub struct LiftConstantTables {
    frames: Vec<VecMap<String, String>>,
    new_constants: VecMap<String, ConstantExpression>,
}

impl LiftConstantTables {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            new_constants: VecMap::new(),
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unwrap_used)]
    fn define_constant(&mut self, name: String, value: ConstantExpression) -> String {
        for (name, constant) in &self.new_constants {
            if &value == constant {
                return name.clone();
            }
        }

        let mut new = name;

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames
                    .first_mut()
                    .unwrap()
                    .insert(new.clone(), new.clone());
                self.new_constants.insert(new.clone(), value);
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&self, name: &str) -> String {
        for frame in self.frames.iter().rev() {
            if let Some(new) = frame.get(name) {
                return String::from(new);
            }
        }
        unreachable!("unresolved variable")
    }
}

impl Mapper for LiftConstantTables {
    fn map_port(&mut self, port: Port) -> Port {
        let Port {
            constants,
            functions,
        } = port;

        let mut constants = self.map_constants(constants);
        let functions = self.map_functions(functions);
        constants.append(&mut self.new_constants);

        Port {
            constants,
            functions,
        }
    }

    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(VecMap::new());

        let constants: VecMap<String, ConstantExpression> = constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect();

        for (name, value) in constants {
            self.define_constant(name, value);
        }

        VecMap::new()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );

        functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect()
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| (self.define_variable(name), self.map_type(r#type)))
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        let statements = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();
        self.frames.pop();
        statements
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name)
    }

    fn map_expression_table_f16_constant(
        &mut self,
        value: ndarray::Array<f16, IxDyn>,
    ) -> ExpressionTableF16 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableF16(value));
        ExpressionTableF16::Identifier { name, shape }
    }

    fn map_expression_table_f32_constant(
        &mut self,
        value: ndarray::Array<f32, IxDyn>,
    ) -> ExpressionTableF32 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableF32(value));
        ExpressionTableF32::Identifier { name, shape }
    }

    fn map_expression_table_f64_constant(
        &mut self,
        value: ndarray::Array<f64, IxDyn>,
    ) -> ExpressionTableF64 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableF64(value));
        ExpressionTableF64::Identifier { name, shape }
    }

    fn map_expression_table_u16_constant(
        &mut self,
        value: ndarray::Array<u16, IxDyn>,
    ) -> ExpressionTableU16 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableU16(value));
        ExpressionTableU16::Identifier { name, shape }
    }

    fn map_expression_table_u32_constant(
        &mut self,
        value: ndarray::Array<u32, IxDyn>,
    ) -> ExpressionTableU32 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableU32(value));
        ExpressionTableU32::Identifier { name, shape }
    }

    fn map_expression_table_i32_constant(
        &mut self,
        value: ndarray::Array<i32, IxDyn>,
    ) -> ExpressionTableI32 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableI32(value));
        ExpressionTableI32::Identifier { name, shape }
    }

    fn map_expression_table_u64_constant(
        &mut self,
        value: ndarray::Array<u64, IxDyn>,
    ) -> ExpressionTableU64 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableU64(value));
        ExpressionTableU64::Identifier { name, shape }
    }

    fn map_expression_table_u128_constant(
        &mut self,
        value: ndarray::Array<u128, IxDyn>,
    ) -> ExpressionTableU128 {
        let shape = TableShapeVec::Array(Vec::from(value.shape()));
        let name = self.define_constant(String::from("lut"), ConstantExpression::TableU128(value));
        ExpressionTableU128::Identifier { name, shape }
    }
}

pub struct DeadCodeElimination {
    frames: Vec<VecMap<String, String>>,
    found: Vec<VecSet<String>>,
    find: bool,
}

impl DeadCodeElimination {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            found: Vec::new(),
            find: false,
        }
        .map_port(port)
    }

    #[expect(clippy::unwrap_used)]
    fn define_variable(&mut self, name: String) -> String {
        let mut new = name.clone();

        let mut idx = 0_usize;

        loop {
            let mut clash = false;
            for frame in self.frames.iter().rev() {
                if frame.values().any(|v| v == &new) {
                    clash = true;
                    break;
                }
            }
            if !clash {
                self.frames.last_mut().unwrap().insert(name, new.clone());
                return new;
            }
            new = format!("{new}_{idx}");
            idx += 1;
        }
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable(&mut self, name: &str, r#use: bool) -> String {
        for (frame, found) in self.frames.iter_mut().zip(self.found.iter_mut()).rev() {
            if let Some(new) = frame.get_mut(name) {
                if r#use {
                    found.insert(new.clone());
                }
                return new.clone();
            }
        }
        unreachable!("unresolved variable {name:?}")
    }

    #[expect(clippy::unreachable)]
    fn resolve_variable_used(&self, name: &str) -> bool {
        for (frame, found) in self.frames.iter().zip(self.found.iter()).rev() {
            for frame in frame.values() {
                if frame == name {
                    return found.contains(name);
                }
            }
        }
        unreachable!("unresolved variable")
    }
}

impl Mapper for DeadCodeElimination {
    fn map_port(&mut self, port: Port) -> Port {
        let Port {
            constants,
            functions,
        } = port;

        let mut constants = self.map_constants(constants);
        let functions = self.map_functions(functions);

        #[expect(clippy::unreachable)]
        let [found] = self.found.as_slice() else {
            unreachable!()
        };

        let mut new_constants = VecMap::new();
        #[expect(clippy::unwrap_used)]
        for name in found {
            new_constants.insert(name.clone(), constants.remove(name).unwrap());
        }

        Port {
            constants: new_constants,
            functions,
        }
    }

    fn map_constants(
        &mut self,
        constants: VecMap<String, ConstantExpression>,
    ) -> VecMap<String, ConstantExpression> {
        self.frames.push(
            constants
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );
        self.found.push(VecSet::new());

        constants
            .into_iter()
            .map(|(name, constant)| (name, self.map_constant_expression(constant)))
            .collect()
    }

    fn map_functions(&mut self, functions: VecMap<String, Function>) -> VecMap<String, Function> {
        self.frames.push(
            functions
                .keys()
                .map(|name| (name.clone(), name.clone()))
                .collect(),
        );
        self.found.push(VecSet::new());

        let functions = functions
            .into_iter()
            .map(|(name, function)| {
                let function = self.map_function(name.as_str(), function);
                (name, function)
            })
            .collect();

        self.found.pop();
        self.frames.pop();

        functions
    }

    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(VecMap::new());
        self.found.push(VecSet::new());
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.found.pop();
        self.frames.pop();
        (parameters, statements)
    }

    fn map_parameters(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
    ) -> VecMap<String, Type> {
        let _ = name;
        parameters
            .into_iter()
            .map(|(name, r#type)| {
                let name = self.define_variable(name);
                let r#type = self.map_type(r#type);
                #[expect(clippy::unwrap_used)]
                if matches!(r#type, Type::Out(_)) {
                    self.found.last_mut().unwrap().insert(name.clone());
                }
                (name, r#type)
            })
            .collect()
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        self.frames.push(VecMap::new());
        self.found.push(VecSet::new());

        let old_find = self.find;
        self.find = true;

        let mut new_statements = statements
            .iter()
            .filter_map(|statement| match self.map_statement(statement.clone()) {
                PortedStatement::Noop => None,
                statement => Some(statement),
            })
            .collect();

        self.find = false;

        if !old_find
            || !{
                #[expect(clippy::unwrap_used)]
                let frame = self.frames.last().unwrap();
                #[expect(clippy::unwrap_used)]
                let found = self.found.last().unwrap();

                frame.values().all(|name| found.contains(name))
            }
        {
            self.frames.pop();
            self.frames.push(VecMap::new());

            new_statements = statements
                .into_iter()
                .filter_map(|statement| match self.map_statement(statement) {
                    PortedStatement::Noop => None,
                    statement => Some(statement),
                })
                .collect();
        }

        self.found.pop();
        self.frames.pop();

        new_statements
    }

    fn map_scope<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        let statements = self.map_scoped_statements(statements);

        if statements.is_empty() {
            PortedStatement::Noop
        } else {
            PortedStatement::Scope(statements)
        }
    }

    fn map_loop<T: TypedExpression>(
        &mut self,
        body: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        let body = self.map_scoped_statements(body);

        if body.is_empty() {
            PortedStatement::Loop(vec![
                PortedStatement::Print {
                    format: vec![String::from("endless loop")],
                    arguments: vec![],
                },
                PortedStatement::Panic,
            ])
        } else {
            PortedStatement::Loop(body)
        }
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let condition = self.map_expression_bool(condition).constant_fold();
        let then = self.map_scoped_statements(then);
        let r#else = r#else.map(|r#else| self.map_scoped_statements(r#else));

        match condition {
            ExpressionBool::Constant(true) => {
                if then.is_empty() {
                    PortedStatement::Noop
                } else {
                    PortedStatement::Scope(then)
                }
            }
            #[expect(clippy::option_if_let_else)]
            ExpressionBool::Constant(false) => {
                if let Some(r#else) = r#else {
                    if r#else.is_empty() {
                        PortedStatement::Noop
                    } else {
                        PortedStatement::Scope(r#else)
                    }
                } else {
                    PortedStatement::Noop
                }
            }
            #[expect(clippy::option_if_let_else)]
            condition => {
                if then.is_empty() {
                    if let Some(r#else) = r#else {
                        if r#else.is_empty() {
                            PortedStatement::Noop
                        } else {
                            PortedStatement::If {
                                condition: Box::new(ExpressionBool::Not(Box::new(condition))),
                                then: r#else,
                                r#else: None,
                            }
                        }
                    } else {
                        PortedStatement::Noop
                    }
                } else {
                    PortedStatement::If {
                        condition: Box::new(condition),
                        then,
                        r#else: r#else.filter(|r#else| !r#else.is_empty()),
                    }
                }
            }
        }
    }

    fn map_match_i32<T: TypedExpression>(
        &mut self,
        expression: ExpressionI32,
        cases: VecMap<Option<i32>, Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let expression = self.map_expression_i32(expression).constant_fold();
        let mut cases: VecMap<Option<i32>, Vec<PortedStatement<T>>> = cases
            .into_iter()
            .map(|(case, statements)| (case, self.map_scoped_statements(statements)))
            .collect();

        match expression {
            #[expect(clippy::option_if_let_else)]
            ExpressionI32::Constant(x) => match cases.remove(&Some(x)) {
                Some(case) => {
                    if case.is_empty() {
                        PortedStatement::Noop
                    } else {
                        PortedStatement::Scope(case)
                    }
                }
                None => match cases.remove(&None) {
                    Some(case) => {
                        if case.is_empty() {
                            PortedStatement::Noop
                        } else {
                            PortedStatement::Scope(case)
                        }
                    }
                    None => PortedStatement::Noop,
                },
            },
            expression => {
                if let Occupied(entry) = cases.entry(None)
                    && entry.get().is_empty()
                {
                    entry.remove();
                }

                let has_fallback = cases.contains_key(&None);

                let cases = cases
                    .into_iter()
                    .filter(|(_case, statements)| !statements.is_empty() || has_fallback)
                    .collect();

                PortedStatement::MatchI32 {
                    expression: Box::new(expression),
                    cases,
                }
            }
        }
    }

    fn map_variable_declaration<T: TypedExpression>(
        &mut self,
        declaration: VariableDeclaration,
    ) -> PortedStatement<T> {
        let VariableDeclaration { name, ty } = declaration;
        let name = self.define_variable(name);
        #[expect(clippy::unwrap_used)]
        if self.find || self.found.last().unwrap().contains(&name) {
            PortedStatement::VariableDeclaration(VariableDeclaration { name, ty })
        } else {
            PortedStatement::Noop
        }
    }

    fn map_any_identifier(&mut self, name: String) -> String {
        self.resolve_variable(&name, true)
    }

    fn map_variable_assignment<T: TypedExpression>(
        &mut self,
        assignment: VariableAssignment,
    ) -> PortedStatement<T> {
        let assignment = match assignment {
            VariableAssignment::Normal { name, expr } => {
                let (name, expr) = self.map_any_assignment(name, *expr);
                VariableAssignment::Normal {
                    name,
                    expr: Box::new(expr),
                }
            }
            VariableAssignment::Out { name, expr } => {
                let (name, expr) = self.map_any_assignment(name, *expr);
                VariableAssignment::Out {
                    name,
                    expr: Box::new(expr),
                }
            }
        };

        let (VariableAssignment::Normal { name, .. } | VariableAssignment::Out { name, .. }) =
            &assignment;

        if self.find || self.resolve_variable_used(name) {
            PortedStatement::VariableAssignment(assignment)
        } else {
            PortedStatement::Noop
        }
    }

    fn map_any_assignment(
        &mut self,
        name: String,
        expression: AnyExpression,
    ) -> (String, AnyExpression) {
        (
            self.resolve_variable(&name, false),
            self.map_any_expression(expression),
        )
    }
}

pub struct DebugTrace {
    frames: Vec<String>,
    loops: usize,
    ifs: usize,
    matches: usize,
}

impl DebugTrace {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self {
            frames: Vec::new(),
            loops: 0,
            ifs: 0,
            matches: 0,
        }
        .map_port(port)
    }
}

impl Mapper for DebugTrace {
    fn map_typed_function<T: TypedExpression>(
        &mut self,
        name: &str,
        parameters: VecMap<String, Type>,
        statements: Vec<PortedStatement<T>>,
    ) -> (VecMap<String, Type>, Vec<PortedStatement<T>>) {
        self.frames.push(format!("fn-{name}"));
        self.loops = 0;
        self.ifs = 0;
        self.matches = 0;
        let parameters = self.map_parameters(name, parameters);
        let statements = self.map_scoped_statements(statements);
        self.frames.pop();
        (parameters, statements)
    }

    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        let mut statements: Vec<PortedStatement<T>> = statements
            .into_iter()
            .map(|statement| self.map_statement(statement))
            .collect();

        statements.insert(
            0,
            PortedStatement::Print {
                format: vec![format!("{} >>>\\n", self.frames.join(","))],
                arguments: vec![],
            },
        );
        statements.push(PortedStatement::Print {
            format: vec![format!("<<< {}\\n", self.frames.join(","))],
            arguments: vec![],
        });

        statements
    }

    fn map_loop<T: TypedExpression>(
        &mut self,
        body: Vec<PortedStatement<T>>,
    ) -> PortedStatement<T> {
        self.frames.push(format!("loop-{}", self.loops));
        self.loops += 1;
        let body = self.map_scoped_statements(body);
        self.frames.pop();
        PortedStatement::Loop(body)
    }

    fn map_if_statement<T: TypedExpression>(
        &mut self,
        condition: ExpressionBool,
        then: Vec<PortedStatement<T>>,
        r#else: Option<Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let condition = self.map_expression_bool(condition);

        self.frames.push(format!("if-{}", self.ifs));
        let then = self.map_scoped_statements(then);
        self.frames.pop();

        let r#else = match r#else {
            Some(r#else) => {
                self.frames.push(format!("else-{}", self.ifs));
                let r#else = self.map_scoped_statements(r#else);
                self.frames.pop();
                Some(r#else)
            }
            None => None,
        };

        self.ifs += 1;

        PortedStatement::If {
            condition: Box::new(condition),
            then,
            r#else,
        }
    }

    fn map_match_i32<T: TypedExpression>(
        &mut self,
        expression: ExpressionI32,
        cases: VecMap<Option<i32>, Vec<PortedStatement<T>>>,
    ) -> PortedStatement<T> {
        let expression = self.map_expression_i32(expression);

        let cases = cases
            .into_iter()
            .map(|(case, statements)| {
                (case, {
                    self.frames.push(format!("match-{}-{case:?}", self.matches));
                    let statements = self.map_scoped_statements(statements);
                    self.frames.pop();
                    statements
                })
            })
            .collect();

        self.matches += 1;

        PortedStatement::MatchI32 {
            expression: Box::new(expression),
            cases,
        }
    }
}

pub struct FoldScopes {
    _private: (),
}

impl FoldScopes {
    #[must_use]
    pub fn apply(port: Port) -> Port {
        Self { _private: () }.map_port(port)
    }
}

impl Mapper for FoldScopes {
    fn map_scoped_statements<T: TypedExpression>(
        &mut self,
        statements: Vec<PortedStatement<T>>,
    ) -> Vec<PortedStatement<T>> {
        let mut new_statements = Vec::with_capacity(statements.len());

        for statement in statements {
            let statement = self.map_statement(statement);

            if let PortedStatement::Scope(mut scope) = statement {
                new_statements.append(&mut scope);
            } else {
                new_statements.push(statement);
            }
        }

        new_statements
    }
}
