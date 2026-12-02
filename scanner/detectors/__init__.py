"""Registry of detectors. Each exposes detect(ctx: ScanContext) -> list[Finding]."""

from scanner.detectors import license

DETECTORS = [license.detect]
UNAVAILABLE_DETECTORS: list = []
