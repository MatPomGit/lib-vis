from dataclasses import dataclass
from math import isfinite
from typing import Literal

Modality = Literal["rgb", "depth", "lwir"]

@dataclass(frozen=True, slots=True)
class Frame:
    sensor_id: str
    clock_id: str
    timestamp_ns: int
    modality: Modality
    width: int
    height: int
    unit: str
    values: tuple[float, ...]

    def __post_init__(self):
        if not isinstance(self.sensor_id, str) or not self.sensor_id.strip() or not isinstance(self.clock_id, str) or not self.clock_id.strip():
            raise ValueError("sensor and clock identifiers required")
        if type(self.timestamp_ns) is not int or self.timestamp_ns < 0:
            raise ValueError("timestamp must be nonnegative integer ns")
        if type(self.width) is not int or type(self.height) is not int or min(self.width, self.height) < 1:
            raise ValueError("positive integer dimensions required")
        units = {"rgb": {"uint8"}, "depth": {"m"}, "lwir": {"K", "raw_count"}}
        if self.modality not in units or self.unit not in units[self.modality]:
            raise ValueError("unsupported modality/unit")
        values = tuple(self.values)
        if len(values) != self.width * self.height * (3 if self.modality == "rgb" else 1):
            raise ValueError("invalid row-major frame length")
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
            raise ValueError("numeric samples required")
        if self.modality == "rgb" and any(not isfinite(v) or not 0 <= v <= 255 or int(v) != v for v in values):
            raise ValueError("RGB requires finite uint8 samples")
        object.__setattr__(self, "values", values)
