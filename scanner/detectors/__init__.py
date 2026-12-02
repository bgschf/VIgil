"""Registry of detectors. Each exposes detect(ctx: ScanContext) -> list[Finding]."""

from scanner.detectors import assets, circumvention, dmca, keywords, license, vendor

DETECTORS = [license.detect, dmca.detect, assets.detect, circumvention.detect, vendor.detect, keywords.detect]

# Detectors that still run when the repository cannot be cloned (it was deleted, made private, ...).
UNAVAILABLE_DETECTORS = [dmca.detect]
