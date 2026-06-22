"""
Unit tests for zone intrusion detection utility functions.
Tests run without GPU or video files — fast and CI-friendly.
"""

import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from utils import is_inside_zone, build_intrusion_summary


ZONE = np.array([
    [350, 80],
    [560, 80],
    [560, 320],
    [350, 320]
], dtype=np.int32)


def test_point_inside_zone():
    """Center point clearly inside the rectangle zone."""
    assert is_inside_zone(450, 200, ZONE) is True


def test_point_outside_zone():
    """Point clearly outside the zone."""
    assert is_inside_zone(100, 100, ZONE) is False


def test_point_on_zone_border():
    """Point exactly on the zone border counts as inside."""
    assert is_inside_zone(350, 200, ZONE) is True


def test_point_at_zone_corner():
    """Corner point of the zone counts as inside."""
    assert is_inside_zone(350, 80, ZONE) is True


def test_intrusion_summary_counts():
    """Summary should correctly count unique intruders and total frames."""
    log = {1: [0, 1, 2], 2: [5, 6]}
    summary = build_intrusion_summary(log, total_frames=100, fps=30.0)

    assert summary["unique_intruders"] == 2
    assert summary["total_intrusion_frames"] == 5
    assert summary["total_frames"] == 100


def test_intrusion_summary_rate():
    """Intrusion rate should be total_intrusion_frames / total_frames."""
    log = {1: list(range(10))}
    summary = build_intrusion_summary(log, total_frames=100, fps=30.0)

    assert abs(summary["intrusion_rate"] - 0.10) < 1e-6


def test_intrusion_summary_duration():
    """Duration in seconds should be frames / fps."""
    log = {1: list(range(30))}
    summary = build_intrusion_summary(log, total_frames=100, fps=30.0)

    assert abs(summary["per_person"][1]["duration_sec"] - 1.0) < 1e-6


def test_empty_intrusion_log():
    """Empty log should return zero intruders and zero intrusion frames."""
    summary = build_intrusion_summary({}, total_frames=100, fps=30.0)

    assert summary["unique_intruders"] == 0
    assert summary["total_intrusion_frames"] == 0
    assert summary["intrusion_rate"] == 0.0