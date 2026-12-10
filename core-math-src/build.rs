use std::path::{Path, PathBuf};

#[expect(clippy::expect_used)]
fn main() {
    let out_dir = std::env::var("OUT_DIR")
        .map(PathBuf::from)
        .expect("env variable `OUT_DIR` should be set in build script");

    let src = Path::new("core-math");

    println!("cargo::rerun-if-changed=build.rs");
    println!("cargo::rerun-if-changed={}", src.display());

    let src = src
        .canonicalize()
        .expect("core-math submodule should be initialised");

    #[expect(clippy::unnecessary_debug_formatting)]
    std::fs::write(
        out_dir.join("src.rs"),
        format!(
            "\
#[macro_export]
/// Path to the source files, as a [`str`] literal.
macro_rules! SRC {{
    () => {{
        {src:?}
    }};
}}
"
        ),
    )
    .expect("write to OUT_DIR should succeed");

    println!("cargo::metadata=root={}", src.display());
}
