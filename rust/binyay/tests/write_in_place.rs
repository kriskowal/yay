//! `-w` on a `.yay` file rewrites that file in place, as `gofmt -w` does:
//! by a temporary file and a rename, so that a reader sees either the old
//! file or the new one, and a file that fails to parse is left alone.

use std::fs;
use std::path::{Path, PathBuf};
use std::process::{Command, Output};

fn yay(args: &[&str], dir: &Path) -> Output {
    Command::new(env!("CARGO_BIN_EXE_yay"))
        .args(args)
        .current_dir(dir)
        .output()
        .expect("yay runs")
}

fn scratch(name: &str) -> PathBuf {
    let dir = std::env::temp_dir().join(format!("binyay-{}-{}", name, std::process::id()));
    let _ = fs::remove_dir_all(&dir);
    fs::create_dir_all(&dir).unwrap();
    dir
}

fn names(dir: &Path) -> Vec<String> {
    let mut names: Vec<String> = fs::read_dir(dir)
        .unwrap()
        .map(|e| e.unwrap().file_name().to_string_lossy().to_string())
        .collect();
    names.sort();
    names
}

#[test]
fn write_formats_the_same_file() {
    let dir = scratch("same-file");
    fs::write(dir.join("loose.yay"), "a:   1\nb:  \"x\"\n").unwrap();
    let output = yay(&["-w", "loose.yay"], &dir);
    assert!(output.status.success());
    assert!(output.stdout.is_empty());
    assert_eq!(
        fs::read_to_string(dir.join("loose.yay")).unwrap(),
        "a: 1\nb: \"x\"\n"
    );
    assert_eq!(names(&dir), ["loose.yay"], "no temporary file is left");
    fs::remove_dir_all(&dir).unwrap();
}

#[test]
fn write_leaves_a_file_that_fails_to_parse() {
    let dir = scratch("fails");
    fs::write(dir.join("bad.yay"), "a: {\n").unwrap();
    let output = yay(&["-f", "yay", "-w", "bad.yay"], &dir);
    assert_eq!(output.status.code(), Some(1));
    assert_eq!(fs::read_to_string(dir.join("bad.yay")).unwrap(), "a: {\n");
    assert_eq!(names(&dir), ["bad.yay"]);
    fs::remove_dir_all(&dir).unwrap();
}

#[cfg(unix)]
#[test]
fn write_replaces_the_file_by_rename() {
    use std::os::unix::fs::{MetadataExt, PermissionsExt};
    let dir = scratch("rename");
    let path = dir.join("loose.yay");
    fs::write(&path, "a:   1\n").unwrap();
    fs::set_permissions(&path, fs::Permissions::from_mode(0o640)).unwrap();
    // A hard link keeps the old file: the new one is a new inode, renamed in.
    fs::hard_link(&path, dir.join("old")).unwrap();
    let before = fs::metadata(&path).unwrap().ino();
    let output = yay(&["-w", "loose.yay"], &dir);
    assert!(output.status.success());
    let meta = fs::metadata(&path).unwrap();
    assert_ne!(meta.ino(), before, "rewritten by rename, not in place");
    assert_eq!(meta.permissions().mode() & 0o777, 0o640, "keeps its mode");
    assert_eq!(fs::read_to_string(&path).unwrap(), "a: 1\n");
    assert_eq!(fs::read_to_string(dir.join("old")).unwrap(), "a:   1\n");
    fs::remove_dir_all(&dir).unwrap();
}

#[cfg(unix)]
#[test]
fn write_through_a_symbolic_link_keeps_the_link() {
    let dir = scratch("symlink");
    fs::write(dir.join("real.yay"), "a:   1\n").unwrap();
    std::os::unix::fs::symlink("real.yay", dir.join("link.yay")).unwrap();
    let output = yay(&["-w", "link.yay"], &dir);
    assert!(output.status.success());
    assert!(fs::symlink_metadata(dir.join("link.yay"))
        .unwrap()
        .file_type()
        .is_symlink());
    assert_eq!(fs::read_to_string(dir.join("real.yay")).unwrap(), "a: 1\n");
    fs::remove_dir_all(&dir).unwrap();
}

#[test]
fn write_formats_each_yay_file_in_a_directory() {
    let dir = scratch("directory");
    fs::write(dir.join("one.yay"), "a:   1\n").unwrap();
    fs::write(dir.join("two.yay"), "b:  [1,2]\n").unwrap();
    fs::write(dir.join("note.txt"), "a:   1\n").unwrap();
    let output = yay(&["-w", "."], &dir);
    assert!(output.status.success());
    assert_eq!(fs::read_to_string(dir.join("one.yay")).unwrap(), "a: 1\n");
    assert_eq!(
        fs::read_to_string(dir.join("two.yay")).unwrap(),
        "b: [1, 2]\n"
    );
    assert_eq!(
        fs::read_to_string(dir.join("note.txt")).unwrap(),
        "a:   1\n"
    );
    assert_eq!(names(&dir), ["note.txt", "one.yay", "two.yay"]);
    fs::remove_dir_all(&dir).unwrap();
}

#[cfg(unix)]
#[test]
fn output_to_a_device_writes_to_it() {
    let dir = scratch("device");
    fs::write(dir.join("loose.yay"), "a:   1\n").unwrap();
    let output = yay(&["-o", "/dev/stdout", "loose.yay"], &dir);
    assert!(
        output.status.success(),
        "{}",
        String::from_utf8_lossy(&output.stderr)
    );
    assert_eq!(String::from_utf8(output.stdout).unwrap(), "a: 1\n");
    fs::remove_dir_all(&dir).unwrap();
}
