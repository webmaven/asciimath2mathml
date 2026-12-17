"""Tests for the asciimath2mathml command-line interface."""

from __future__ import annotations

import importlib
import importlib.metadata
import io
import re
import subprocess
import sys
from pathlib import Path

import pytest

import asciimath2mathml
import asciimath2mathml.cli
from asciimath2mathml import __version__
from asciimath2mathml.cli import main


def test_cli_positional_formula(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["x^2"])
    assert code == 0
    out, err = capsys.readouterr()
    assert '<math xmlns="http://www.w3.org/1998/Math/MathML">' in out
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in out


def test_cli_stdin_pipe(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "stdin", io.StringIO("x^2"))
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    code = main([])
    assert code == 0
    out, err = capsys.readouterr()
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in out


def test_cli_file_option(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    formula_file = tmp_path / "formula.txt"
    formula_file.write_text("a/b", encoding="utf-8")

    code = main(["-f", str(formula_file)])
    assert code == 0
    out, err = capsys.readouterr()
    assert "<mfrac><mi>a</mi><mi>b</mi></mfrac>" in out

    code_long = main(["--file", str(formula_file)])
    assert code_long == 0
    out_long, _ = capsys.readouterr()
    assert "<mfrac><mi>a</mi><mi>b</mi></mfrac>" in out_long


def test_cli_block_flag(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["-b", "x"])
    assert code == 0
    out, _ = capsys.readouterr()
    assert '<mstyle displaystyle="true">' in out

    code_long = main(["--block", "x"])
    assert code_long == 0
    out_long, _ = capsys.readouterr()
    assert '<mstyle displaystyle="true">' in out_long


def test_cli_pretty_flag(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["-p", "x^2"])
    assert code == 0
    out, _ = capsys.readouterr()
    assert "\n" in out
    assert "  <msup>" in out

    code_long = main(["--pretty", "x^2"])
    assert code_long == 0
    out_long, _ = capsys.readouterr()
    assert "\n" in out_long
    assert "  <msup>" in out_long


def test_cli_strict_valid(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["-s", "x^2"])
    assert code == 0
    out, err = capsys.readouterr()
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in out
    assert err == ""


def test_cli_strict_invalid_exits_nonzero(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["-s", "("])
    assert code != 0
    out, err = capsys.readouterr()
    assert "Error" in err or "syntax" in err.lower() or "(" in err


def test_cli_non_strict_invalid_fallback(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["("])
    assert code == 0
    out, err = capsys.readouterr()
    assert "<mtext>(</mtext>" in out


def test_cli_no_xmlns(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["--no-xmlns", "x^2"])
    assert code == 0
    out, _ = capsys.readouterr()
    assert "<math>" in out
    assert 'xmlns="http://www.w3.org/1998/Math/MathML"' not in out
    assert "xmlns" not in out


def test_cli_output_file(tmp_path: Path) -> None:
    out_file = tmp_path / "result.xml"
    code = main(["-o", str(out_file), "x^2"])
    assert code == 0
    assert out_file.exists()
    content = out_file.read_text(encoding="utf-8")
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in content

    out_file_long = tmp_path / "result_long.xml"
    code_long = main(["--output", str(out_file_long), "x^2"])
    assert code_long == 0
    assert out_file_long.exists()
    content_long = out_file_long.read_text(encoding="utf-8")
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in content_long


def test_cli_missing_input(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    code = main([])
    assert code != 0
    out, err = capsys.readouterr()
    assert (
        "usage:" in err.lower()
        or "usage:" in out.lower()
        or "help" in err.lower()
        or "help" in out.lower()
    )


def test_cli_file_not_found(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["-f", "non_existent_file_xyz_123.txt"])
    assert code != 0
    out, err = capsys.readouterr()
    assert "Error" in err or "non_existent_file" in err


def test_cli_input_priority(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    file_path = tmp_path / "file.txt"
    file_path.write_text("y^3", encoding="utf-8")

    # Positional formula takes priority over --file
    code = main(["-f", str(file_path), "x^2"])
    assert code == 0
    out, _ = capsys.readouterr()
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in out
    assert "y" not in out


def test_cli_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    out, _ = capsys.readouterr()
    assert __version__ in out


def test_package_version_is_non_empty_string() -> None:
    assert isinstance(asciimath2mathml.__version__, str)
    assert len(asciimath2mathml.__version__) > 0
    version_pattern = r"^\d+(\.\d+)*(\.?(a|b|rc)\d+)?(\.dev\d+)?$"
    assert re.match(version_pattern, asciimath2mathml.__version__) is not None


@pytest.mark.parametrize("flag", ["-v", "--version"])
def test_cli_version_output_format(flag: str, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main([flag])
    assert excinfo.value.code == 0
    out, _ = capsys.readouterr()
    assert out.startswith("asciimath2mathml ")
    version_part = out.strip().split(" ", 1)[1]
    assert len(version_part) > 0
    version_pattern = r"^\d+(\.\d+)*(\.?(a|b|rc)\d+)?(\.dev\d+)?$"
    assert re.match(version_pattern, version_part) is not None
    assert version_part == asciimath2mathml.__version__


def test_package_version_dynamic_resolution(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(importlib.metadata, "version", lambda pkg: "1.2.3")
    reloaded = importlib.reload(asciimath2mathml)
    try:
        assert reloaded.__version__ == "1.2.3"
    finally:
        monkeypatch.undo()
        importlib.reload(asciimath2mathml)


def test_package_version_fallback_on_package_not_found(monkeypatch: pytest.MonkeyPatch) -> None:
    def mock_version(pkg: str) -> str:
        raise importlib.metadata.PackageNotFoundError(pkg)

    monkeypatch.setattr(importlib.metadata, "version", mock_version)
    reloaded = importlib.reload(asciimath2mathml)
    try:
        assert reloaded.__version__ == "0.3.0b2.dev0"
    finally:
        monkeypatch.undo()
        importlib.reload(asciimath2mathml)


def test_cli_version_reflects_dynamic_package_version(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(importlib.metadata, "version", lambda pkg: "9.9.9")
    importlib.reload(asciimath2mathml)
    importlib.reload(asciimath2mathml.cli)
    try:
        with pytest.raises(SystemExit) as excinfo:
            asciimath2mathml.cli.main(["--version"])
        assert excinfo.value.code == 0
        out, _ = capsys.readouterr()
        assert out.strip() == "asciimath2mathml 9.9.9"
    finally:
        monkeypatch.undo()
        importlib.reload(asciimath2mathml)
        importlib.reload(asciimath2mathml.cli)


def test_main_module_invocation() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "asciimath2mathml", "x^2"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in result.stdout


def test_main_module_strict_failure() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "asciimath2mathml", "-s", "("],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "Error" in result.stderr or "(" in result.stderr


def test_cli_output_write_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def mock_write_text(self: Path, *args: object, **kwargs: object) -> int:
        raise OSError("Disk full")

    monkeypatch.setattr(Path, "write_text", mock_write_text)
    code = main(["-o", "dummy.xml", "x^2"])
    assert code != 0
    _, err = capsys.readouterr()
    assert "Error writing output file" in err


def test_cli_main_no_args_provided(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "argv", ["asciimath2mathml", "x^2"])
    code = main(None)
    assert code == 0
    out, _ = capsys.readouterr()
    assert "<msup><mi>x</mi><mn>2</mn></msup>" in out


def test_cli_main_no_args_provided_failure_returns_one(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "argv", ["asciimath2mathml", "-s", "("])
    code = main(None)
    assert code == 1
    _, err = capsys.readouterr()
    assert "Error" in err


def test_cli_stdin_unsupported_operation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    class DummyStdin:
        def isatty(self) -> bool:
            raise io.UnsupportedOperation("not supported")

        def read(self) -> str:
            return "x^2"

    monkeypatch.setattr(sys, "stdin", DummyStdin())
    code = main([])
    assert code != 0
    _, err = capsys.readouterr()
    assert "usage:" in err.lower()

    # Also verify sys.stdin is None is safely handled
    monkeypatch.setattr(sys, "stdin", None)
    code_none = main([])
    assert code_none != 0
    _, err_none = capsys.readouterr()
    assert "usage:" in err_none.lower()
