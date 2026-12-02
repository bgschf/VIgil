"""Registry of detectors. Each exposes detect(ctx: ScanContext) -> list[Finding]."""

from scanner.detectors import assets, license

DETECTORS = [license.detect, assets.detect]
UNAVAILABLE_DETECTORS: list = []
