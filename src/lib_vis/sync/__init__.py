from typing import Sequence
from ..formats import Frame

def pair_frames(left: Sequence[Frame], right: Sequence[Frame], max_delta_ns: int) -> list[tuple[Frame, Frame]]:
    """Greedy chronological one-to-one pairing on one explicit clock.

    Nearest eligible right frame, ties prefer the earlier timestamp.
    No clock conversion, spatial registration or optimal global assignment.
    """
    if type(max_delta_ns) is not int or max_delta_ns < 0:
        raise ValueError("nonnegative integer tolerance required")
    if len({f.clock_id for f in (*left, *right)}) > 1:
        raise ValueError("clock domains differ; synchronize first")
    if any(len({f.sensor_id for f in stream}) > 1 for stream in (left, right)):
        raise ValueError("each stream must have one sensor")
    available = sorted(right, key=lambda f: f.timestamp_ns)
    result = []
    for frame in sorted(left, key=lambda f: f.timestamp_ns):
        if not available:
            break
        index = min(range(len(available)), key=lambda i: (abs(frame.timestamp_ns - available[i].timestamp_ns), available[i].timestamp_ns))
        if abs(frame.timestamp_ns - available[index].timestamp_ns) <= max_delta_ns:
            result.append((frame, available.pop(index)))
    return result
