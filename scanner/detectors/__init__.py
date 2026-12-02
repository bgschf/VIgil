"""Registry of detectors. Each exposes detect(ctx: ScanContext) -> list[Finding]."""

from scanner.detectors import assets, circumvention, license

DETECTORS = [license.detect, assets.detect, circumvention.detect]
UNAVAILABLE_DETECTORS: list = []
