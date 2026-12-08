//! Human-written automatic Rust ports of [CORE-MATH],
//! providing correctly-rounded math functions.
//!
//! [CORE-MATH]: https://core-math.gitlabpages.inria.fr/

#![cfg_attr(feature = "f16", feature(f16))]
#![cfg_attr(feature = "f16", feature(f32_from_f16))]
#![cfg_attr(feature = "likely", feature(likely_unlikely))]
// FIXME: clippy --fix cannot fix these lints automatically
#![allow(clippy::approx_constant)]
// x + x is sometimes required for correct NaN propagation
#![allow(clippy::eq_op)]
// FIXME: some renames would clash with existing variables
#![allow(non_snake_case)]
// FIXME: clippy fails to otherwise apply other fixes
#![allow(dead_code, unused_variables, unused_assignments)]
// FIXME: clippy fails to otherwise apply other fixes
#![allow(clippy::needless_return)]
// FIXME: constant propagation could see through that
#![allow(clippy::if_same_then_else, clippy::no_effect, unused_must_use)]

#[cfg(feature = "f16")]
pub mod f16;
pub mod f32;
pub mod f64;

mod utils;
