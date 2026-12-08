use std::path::PathBuf;

#[expect(clippy::expect_used)]
fn main() {
    let core_math_src = std::env::var("DEP_CORE_MATH_SRC_ROOT")
        .map(PathBuf::from)
        .expect("missing core-math-src dependency");

    println!("cargo::rustc-env=CORE_MATH_SRC={}", core_math_src.display());
}
