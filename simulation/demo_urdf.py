#!/usr/bin/env python3
"""Pinocchio + MeshCat URDF demonstrator for the 7-DOF SO-ARM1016 robot.

Loads so1016.urdf using Pinocchio (`pin`) and visualizes the robot in MeshCat.
By default, opens the MeshCat viewer in a browser and runs a smooth sinusoidal
joint animation across all 7 revolute joints (joint_1..joint_7).

Usage:
    uv run demo_urdf.py
    uv run demo_urdf.py --show-frames
    uv run demo_urdf.py --static --q 0 0.9 -1.1 0.5 0 0 -1.2
    uv run demo_urdf.py --show-frames --show-collisions
"""

from __future__ import annotations

import argparse
import math
import time
from pathlib import Path

import numpy as np
import pinocchio as pin
from pinocchio.visualize import MeshcatVisualizer

SIM_DIR = Path(__file__).resolve().parent
DEFAULT_URDF = SIM_DIR / "so1016.urdf"
LINK_NAMES = (
    "base_link",
    "link_1",
    "link_2",
    "link_3",
    "link_4",
    "link_5",
    "link_6",
    "camera_board_link",
    "cv_marker_link",
    "grasp_frame",
    "link_7",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Pinocchio + MeshCat URDF demonstrator for 7-DOF SO-ARM1016"
    )
    parser.add_argument(
        "--urdf",
        type=Path,
        default=DEFAULT_URDF,
        help=f"Path to URDF file (default: {DEFAULT_URDF.name})",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not automatically open a web browser window",
    )
    parser.add_argument(
        "--static",
        action="store_true",
        help="Display a fixed joint configuration instead of animating",
    )
    parser.add_argument(
        "--q",
        type=float,
        nargs="+",
        default=None,
        metavar="Q",
        help="Static joint angles [joint_1 .. joint_7] in radians (implies --static)",
    )
    parser.add_argument(
        "--show-collisions",
        action="store_true",
        help="Also display collision meshes in MeshCat",
    )
    parser.add_argument(
        "--show-frames",
        action="store_true",
        help="Display link coordinate frames in MeshCat (blue +Z axis = joint rotation axis)",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help="Optional duration in seconds before exiting automatically",
    )
    return parser.parse_args()


def demo_configuration(t: float, nq: int) -> np.ndarray:
    """Compute smooth sinusoidal joint angles [joint_1..joint_7] in radians."""
    ramp = min(1.0, t / 1.5)
    s = 0.5 - 0.5 * math.cos(math.pi * ramp)
    vals = [
        s * (0.9 * math.sin(0.45 * t)),
        s * (0.95 + 0.35 * math.sin(0.60 * t - math.pi / 2.0)),
        s * (-1.15 - 0.35 * math.sin(0.60 * t - math.pi / 2.0)),
        s * (0.45 + 0.35 * math.sin(0.85 * t)),
        s * (0.65 * math.sin(0.75 * t)),
        s * (0.90 * math.sin(0.95 * t)),
        s * (-0.90 + 0.65 * math.sin(1.40 * t)),
    ]
    return np.array(vals[:nq], dtype=float)


def print_model_summary(
    model: pin.Model,
    collision_model: pin.GeometryModel,
    visual_model: pin.GeometryModel,
) -> None:
    print(f"Loaded URDF model: {model.name}")
    print(
        f"  nq={model.nq}, nv={model.nv}, "
        f"visual_geoms={len(visual_model.geometryObjects)}, "
        f"collision_geoms={len(collision_model.geometryObjects)}"
    )
    for jid in range(1, model.njoints):
        idx_q = model.joints[jid].idx_q
        lo = model.lowerPositionLimit[idx_q]
        hi = model.upperPositionLimit[idx_q]
        print(f"  joint[{jid}] {model.names[jid]}: range=[{lo:.4f}, {hi:.4f}] rad")

    data = model.createData()
    q0 = pin.neutral(model)
    pin.forwardKinematics(model, data, q0)
    pin.updateFramePlacements(model, data)
    for fname in LINK_NAMES:
        if model.existFrame(fname):
            fid = model.getFrameId(fname)
            pos = np.round(data.oMf[fid].translation, 6).tolist()
            z_axis = np.round(data.oMf[fid].rotation[:, 2], 4).tolist()
            print(f"  frame {fname:9s} @ q=0: xyz={pos}, local_+Z_in_world={z_axis}")


def main() -> None:
    args = parse_args()
    urdf_path = args.urdf.resolve()
    if not urdf_path.is_file():
        raise FileNotFoundError(f"URDF file not found: {urdf_path}")

    model, collision_model, visual_model = pin.buildModelsFromUrdf(
        str(urdf_path),
        package_dirs=[str(urdf_path.parent)],
    )
    print_model_summary(model, collision_model, visual_model)

    viz = MeshcatVisualizer(model, collision_model, visual_model)
    viz.initViewer(open=not args.no_browser)
    viz.loadViewerModel(rootNodeName="so1016")
    viz.displayVisuals(True)
    viz.displayCollisions(args.show_collisions)

    if args.show_frames:
        viz.displayFrames(
            True,
            frame_ids=[model.getFrameId(name) for name in LINK_NAMES if model.existFrame(name)],
            axis_length=0.045,
            axis_width=3,
        )

    print(f"MeshCat visualizer URL: {viz.viewer.url()}")

    static_mode = args.static or (args.q is not None)
    if args.q is not None:
        if len(args.q) != model.nq:
            raise ValueError(f"--q expects {model.nq} joint values, got {len(args.q)}")
        q_init = np.array(args.q, dtype=float)
    else:
        q_init = pin.neutral(model)
    viz.display(q_init)

    if static_mode:
        print(f"Displaying static configuration q = {q_init.tolist()}")
    else:
        print(f"Animating joints 1..{model.nq} (press Ctrl+C to stop)...")

    start_time = time.perf_counter()
    dt = 1.0 / 60.0
    try:
        while True:
            elapsed = time.perf_counter() - start_time
            if args.duration is not None and elapsed >= args.duration:
                break
            if not static_mode:
                q = demo_configuration(elapsed, model.nq)
                viz.display(q)
            time.sleep(dt)
    except KeyboardInterrupt:
        print("\nStopped URDF demonstrator.")


if __name__ == "__main__":
    main()
