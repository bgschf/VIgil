"""Registry of detectors. Each exposes detect(ctx: ScanContext) -> list[Finding]."""

from scanner.detectors import assets, circumvention, keywords, license, vendor

DETECTORS = [license.detect, assets.detect, circumvention.detect, vendor.detect, keywords.detect]
UNAVAILABLE_DETECTORS: list = []
