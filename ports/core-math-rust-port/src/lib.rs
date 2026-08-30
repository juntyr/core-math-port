#![cfg_attr(feature = "f16", feature(f16))]
#![cfg_attr(feature = "f16", feature(f32_from_f16))]
#![cfg_attr(feature = "f16", feature(likely_unlikely))]
// FIXME: clippy --fix cannot fix these lints automatically
#![allow(clippy::approx_constant)]
// x + x is sometimes required for correct NaN propagation
#![allow(clippy::eq_op)]
// FIXME: some renames would clash with existing variables
#![allow(non_snake_case)]

#[cfg(feature = "f16")]
pub mod f16;
