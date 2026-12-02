"""Registry of detectors. Each exposes detect(ctx: ScanContext) -> list[Finding]."""

from scanner.detectors import assets, circumvention, license, vendor

DETECTORS = [license.detect, assets.detect, circumvention.detect, vendor.detect]
UNAVAILABLE_DETECTORS: list = []
