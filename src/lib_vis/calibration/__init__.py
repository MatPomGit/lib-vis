from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True, slots=True)
class CameraIntrinsics:
    """Rectified pinhole camera; focal lengths/principal point in pixels."""
    fx: float
    fy: float
    cx: float
    cy: float

    def __post_init__(self):
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v)
                   for v in (self.fx, self.fy, self.cx, self.cy)) or min(self.fx, self.fy) <= 0:
            raise ValueError("finite intrinsics and positive focal lengths required")

    def deproject(self, u: float, v: float, depth_m: float) -> tuple[float, float, float]:
        """Pixel and axial Z in metres to camera XYZ (right, down, forward)."""
        if not all(isfinite(x) for x in (u, v, depth_m)) or depth_m <= 0:
            raise ValueError("finite pixel and positive axial depth required")
        return ((u - self.cx) * depth_m / self.fx,
                (v - self.cy) * depth_m / self.fy, depth_m)

    def project(self, x: float, y: float, z: float) -> tuple[float, float]:
        """Camera XYZ in metres to rectified pixel; Z must be positive."""
        if not all(isfinite(value) for value in (x, y, z)) or z <= 0:
            raise ValueError("finite point in front of camera required")
        return (self.fx * x / z + self.cx, self.fy * y / z + self.cy)
