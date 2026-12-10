//! Source files for [CORE-MATH], which provides correctly-rounded math functions.
//!
//! [CORE-MATH]: https://core-math.gitlabpages.inria.fr/

use std::path::Path;

include!(concat!(env!("OUT_DIR"), "/src.rs"));

#[must_use]
/// Path to the source files, as a [`Path`].
pub fn src() -> &'static Path {
    Path::new(SRC!())
}
