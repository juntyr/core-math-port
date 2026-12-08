use std::path::Path;

#[expect(clippy::expect_used)]
fn main() {
    let src = Path::new("core-math");

    println!("cargo::rerun-if-changed=build.rs");
    println!("cargo::rerun-if-changed={}", src.display());

    let src = src.canonicalize().expect("missing core-math src");

    println!("cargo::metadata=root={}", src.display());
    println!("cargo::rustc-env=CORE_MATH_SRC={}", src.display());
}
