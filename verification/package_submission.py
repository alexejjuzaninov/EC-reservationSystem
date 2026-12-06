"""Package the project without caches, local secrets or assignment handouts."""

import argparse
import pathlib
import subprocess
import zipfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
FORBIDDEN = (".git/", "target/", ".idea/", "__pycache__/", "preview/artifacts/", "preview/secrets/")
HANDOUT_PREFIXES = ("zadani/C09_", "zadani/C10_", "zadani/C11 ", "zadani/C12 ")


def files_to_package():
    raw = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    names = {path.decode("utf-8") for path in raw.split(b"\0") if path}
    names.update(("SUBMISSION.md", "zadani/09_release.md", "verification/package_submission.py"))
    result = []
    for name in sorted(names):
        normalized = name.replace("\\", "/")
        if normalized.startswith(FORBIDDEN) or normalized.startswith(HANDOUT_PREFIXES):
            continue
        if pathlib.Path(normalized).name == ".env" or normalized.endswith((".log", ".pyc")):
            continue
        path = (ROOT / normalized).resolve()
        if not path.is_relative_to(ROOT.resolve()) or not path.is_file():
            raise RuntimeError(f"Missing or unsafe submission path: {normalized}")
        result.append((normalized, path))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--final", action="store_true", help="require completed validation and student IDs")
    args = parser.parse_args()
    submission = (ROOT / "SUBMISSION.md").read_text(encoding="utf-8")
    validation = (ROOT / "zadani" / "12_validace.md").read_text(encoding="utf-8")
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    changed = subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"],
                                      cwd=ROOT, text=True).strip()
    if args.final and ("NOT RUN" in validation or "doplní tým" in submission):
        raise SystemExit("Final ZIP is blocked: finish C12 validation and student IDs first")
    if args.final and changed:
        raise SystemExit("Final ZIP is blocked: commit project changes before packaging")
    name = "SWI_SW-DEV-AJVZMPIA.zip" if args.final else "SWI_SW-DEV-AJVZMPIA_DRAFT.zip"
    output = ROOT / "target" / name
    output.parent.mkdir(exist_ok=True)
    files = files_to_package()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8) as archive:
        for name, path in files:
            archive.write(path, name)
        archive.writestr("ARCHIVE_VERSION.txt",
                         f"Repository commit: {commit}\nTracked changes: {changed or 'none'}\n"
                         "Verified application commit: 0eceb7d (tag c09-rc1)\n")
    with zipfile.ZipFile(output) as archive:
        bad = archive.testzip()
        assert bad is None, f"Corrupt member: {bad}"
        assert "SUBMISSION.md" in archive.namelist()
        assert "ARCHIVE_VERSION.txt" in archive.namelist()
        assert "src/main/java/com/ec/reservation/booking/BookingService.java" in archive.namelist()
        assert "zadani/12_validace.md" in archive.namelist()
    print(f"{output} · {len(files)} files · {output.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
