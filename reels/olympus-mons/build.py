#!/usr/bin/env python3
"""Olympus Mons reel: spec.json -> scene.html rendered to <out> (silent, 1080x1920, SPEC.duration seconds).

    python3 build.py spec.json [--snap 1.5,8.6,35]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import anim  # noqa: E402

DEFAULTS = {'starts': [], 'durs': [], 'caps': [], 'tags': [], 'cta_offsets': [0.0, 0.4, 0.96, 1.76], 'duration': 60.0}

if __name__ == '__main__':
    anim.build(HERE / 'scene.html', DEFAULTS, duration=lambda s: float(s['duration']))
