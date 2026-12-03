import pytest

import hashlib

from scanner.detectors.assets import detect
from tests.conftest import write


def by_path(findings):
    return {f.path: f for f in findings}


def test_rom_by_extension(tmp_path, make_ctx):
    write(tmp_path, "roms/game.NES", b"whatever")
    f = by_path(detect(make_ctx(tmp_path)))["roms/game.NES"]
    assert f.rule_id == "ASSET-ROM"
    assert f.category == "assets"
    assert f.line is None
    assert f.description.endswith("(matched by extension)")


def test_rom_by_magic_without_extension(tmp_path, make_ctx):
    write(tmp_path, "data.bin", b"NES\x1a" + b"\x00" * 12)
    f = by_path(detect(make_ctx(tmp_path)))["data.bin"]
    assert f.rule_id == "ASSET-ROM"
    assert f.description.endswith("(matched by file signature)")


def test_firmware_by_name(tmp_path, make_ctx):
    write(tmp_path, "SCPH1001.BIN", b"\x01\x02")
    f = by_path(detect(make_ctx(tmp_path)))["SCPH1001.BIN"]
    assert f.rule_id == "ASSET-FIRMWARE"
    assert f.description.endswith("(matched by name)")


def test_elf_binary_by_magic(tmp_path, make_ctx):
    write(tmp_path, "tool", b"\x7fELF\x02\x01")
    assert by_path(detect(make_ctx(tmp_path)))["tool"].rule_id == "ASSET-BINARY"


def test_font_with_ofl_annotated(tmp_path, make_ctx):
    write(tmp_path, "fonts/a.ttf", b"\x00\x01\x00\x00")
    write(tmp_path, "fonts/LICENSE.txt", "This Font Software is licensed under the SIL Open Font License, Version 1.1.")
    write(tmp_path, "other/b.otf", b"OTTO")
    found = by_path(detect(make_ctx(tmp_path)))
    assert "open font license file is present" in found["fonts/a.ttf"].description
    assert "open font license" not in found["other/b.otf"].description


def test_plain_text_no_finding(tmp_path, make_ctx):
    write(tmp_path, "src/main.py", "print('hi')\n")
    assert detect(make_ctx(tmp_path)) == []


def test_sha256_set(tmp_path, make_ctx):
    write(tmp_path, "song.mp3", b"abc")
    f = by_path(detect(make_ctx(tmp_path)))["song.mp3"]
    assert f.file_sha256 == hashlib.sha256(b"abc").hexdigest()


@pytest.mark.parametrize("path", ["docs/screenshots/01.png", "img/Screenshot_2026.JPG", "media/in-game.webp",
                                  "gameplay/menu.jpeg", "ScreenShot 1.png", "assets/ingame_capture.bmp"])
def test_screenshot_by_path(tmp_path, make_ctx, path):
    write(tmp_path, path, "img")
    assert [(f.rule_id, f.path) for f in detect(make_ctx(tmp_path))] == [("ASSET-SCREENSHOT", path)]


@pytest.mark.parametrize("path", ["docs/logo.png", "screenshots/notes.txt", "gameplayer/icon.png"])
def test_other_images_not_screenshots(tmp_path, make_ctx, path):
    write(tmp_path, path, "img")
    assert detect(make_ctx(tmp_path)) == []
