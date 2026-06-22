"""
Utility functions for Zone Intrusion Detection project.
Includes helpers for zone geometry, visualization, and intrusion logic.
"""

import cv2
import numpy as np


def is_inside_zone(cx: int, cy: int, zone_polygon: np.ndarray) -> bool:
    """
    Check if a point (cx, cy) is inside a polygon using OpenCV.

    Args:
        cx: x coordinate of the point (bounding box center).
        cy: y coordinate of the point (bounding box center).
        zone_polygon: numpy array of shape (N, 2) with polygon vertices.

    Returns:
        True if the point is inside or on the edge of the polygon.
    """
    point = (float(cx), float(cy))
    result = cv2.pointPolygonTest(
        zone_polygon.astype(np.float32), point, False
    )
    return result >= 0


def draw_zone(frame: np.ndarray, zone_polygon: np.ndarray,
              color=(0, 255, 0), alpha=0.25, label="EXCLUSION ZONE") -> np.ndarray:
    """
    Draw a semi-transparent filled polygon on a frame.

    Args:
        frame: BGR image as numpy array.
        zone_polygon: numpy array of shape (N, 2) with polygon vertices.
        color: BGR color tuple for the zone.
        alpha: transparency of the fill (0=transparent, 1=opaque).
        label: text label displayed above the zone.

    Returns:
        Annotated frame.
    """
    annotated = frame.copy()
    overlay = annotated.copy()

    cv2.fillPoly(overlay, [zone_polygon], color=color)
    cv2.addWeighted(overlay, alpha, annotated, 1 - alpha, 0, annotated)
    cv2.polylines(annotated, [zone_polygon], isClosed=True, color=color, thickness=2)

    label_x = int(zone_polygon[:, 0].min())
    label_y = int(zone_polygon[:, 1].min()) - 8
    cv2.putText(annotated, label, (label_x, max(label_y, 10)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)

    return annotated


def draw_tracked_person(frame: np.ndarray, box: tuple, track_id: int,
                        conf: float, intruding: bool,
                        trail: list) -> np.ndarray:
    """
    Draw bounding box, label, center point and movement trail for a tracked person.

    Args:
        frame: BGR image as numpy array.
        box: (x1, y1, x2, y2) bounding box coordinates.
        track_id: unique tracking ID assigned by ByteTrack.
        conf: detection confidence score.
        intruding: True if person is inside the exclusion zone.
        trail: list of (cx, cy) tuples representing movement history.

    Returns:
        Annotated frame.
    """
    x1, y1, x2, y2 = box
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

    color = (0, 0, 255) if intruding else (255, 100, 0)
    label = f"ID:{track_id} {'ALERT' if intruding else ''} {conf:.2f}"

    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    cv2.putText(frame, label, (x1, max(y1 - 6, 0)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)
    cv2.circle(frame, (cx, cy), 4, color, -1)

    for i in range(1, len(trail)):
        cv2.line(frame, trail[i - 1], trail[i], color, 1)

    return frame


def build_intrusion_summary(intrusion_log: dict, total_frames: int, fps: float) -> dict:
    """
    Build a summary dict from the intrusion log.

    Args:
        intrusion_log: dict mapping track_id -> list of frame indices.
        total_frames: total number of processed frames.
        fps: frames per second of the video.

    Returns:
        dict with summary statistics.
    """
    total_intrusion_frames = sum(len(v) for v in intrusion_log.values())
    return {
        "total_frames": total_frames,
        "total_intrusion_frames": total_intrusion_frames,
        "intrusion_rate": total_intrusion_frames / total_frames if total_frames > 0 else 0,
        "unique_intruders": len(intrusion_log),
        "per_person": {
            track_id: {
                "frames": len(frames),
                "duration_sec": len(frames) / fps
            }
            for track_id, frames in intrusion_log.items()
        }
    }