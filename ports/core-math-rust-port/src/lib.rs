#![cfg_attr(feature = "f16", feature(f16))]
#![cfg_attr(feature = "f16", feature(f32_from_f16))]
#![cfg_attr(feature = "f16", feature(likely_unlikely))]

#[cfg(feature = "f16")]
pub mod f16;
