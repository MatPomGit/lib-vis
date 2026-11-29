from dataclasses import dataclass
from math import isfinite
from ..formats import Frame

@dataclass(frozen=True, slots=True)
class FrameQuality:
    valid_fraction: float
    minimum: float | None
    maximum: float | None
    mean: float | None

def measure_quality(frame: Frame) -> FrameQuality:
    """Descriptive sample metrics, not calibrated image or sensor accuracy."""
    valid = [v for v in frame.values if isfinite(v) and
             (frame.modality != "depth" or v > 0) and
             (frame.modality != "lwir" or (v > 0 if frame.unit == "K" else v >= 0))]
    if not valid:
        return FrameQuality(0.0, None, None, None)
    return FrameQuality(len(valid) / len(frame.values), min(valid), max(valid),
                        sum(v / len(valid) for v in valid))
