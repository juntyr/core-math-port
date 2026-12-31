//! Correctly-rounded math functions for Rust with a human-written automatic
//! port of [CORE-MATH].
//!
//! [CORE-MATH]: https://core-math.gitlabpages.inria.fr/

#![cfg_attr(docsrs, feature(doc_cfg))]
#![cfg_attr(feature = "f16", feature(f16))]
#![cfg_attr(feature = "f16", feature(f32_from_f16))]
#![cfg_attr(feature = "likely", feature(likely_unlikely))]
// FIXME: some renames would clash with existing variables
#![allow(non_snake_case)]
// FIXME: clippy fails to otherwise apply other fixes
#![allow(dead_code, unused_variables, unused_assignments)]
// FIXME: constant propagation could see through that
#![allow(clippy::if_same_then_else, clippy::no_effect, unused_must_use)]
// Follow the CORE-MATH source exactly
#![allow(
    clippy::suboptimal_flops,
    clippy::indexing_slicing,
    clippy::cast_possible_truncation,
    clippy::cast_sign_loss,
    clippy::cast_precision_loss,
    clippy::float_cmp,
    clippy::similar_names,
    clippy::manual_midpoint,
    clippy::too_many_lines,
    clippy::while_float,
    clippy::suspicious_operation_groupings,
    clippy::eq_op
)]
// FIXME: clippy fails to otherwise apply other fixes
// FIXME: clippy --fix cannot fix these lints automatically
#![allow(
    clippy::redundant_else,
    clippy::useless_let_if_seq,
    clippy::many_single_char_names,
    clippy::collapsible_else_if,
    clippy::verbose_bit_mask,
    clippy::used_underscore_items,
    clippy::decimal_bitwise_operands,
    clippy::used_underscore_binding,
    clippy::branches_sharing_code,
    clippy::cast_lossless,
    clippy::needless_return,
    clippy::approx_constant,
    clippy::unreadable_literal
)]

#[cfg(feature = "f16")]
pub mod f16;
pub mod f32;
pub mod f64;

mod utils;
