#!/usr/bin/env python3
"""MuJoCo demonstrator for the 7-DOF SO-ARM1016 robot.

Loads scene.xml (which includes so1016.xml) and launches the interactive MuJoCo
viewer. By default, runs a smooth demo motion on all 7 joints (joint_1..joint_7)
that can be toggled on/off with the 'A' key (or disabled with --no-animate to
control the actuators manually from the MuJoCo Control panel).

Usage:
    uv run demo_mujoco.py
    uv run demo_mujoco.py --no-animate
"""

from __future__ import annotations

import argparse
import math
import threading
import time
from pathlib import Path

import mujoco
import mujoco.viewer

SIM_DIR = Path(__file__).resolve().parent
DEFAULT_SCENE = SIM_DIR / "scene.xml"

# Normalized gripper mapping for the Feetech STS3215 servo (4096 ticks/rev):
#   position = 0.0 -> 1900 ticks (closed, -1.8408 rad)
#   position = 1.0 -> 3100 ticks (open,    0.0000 rad)
GRIPPER_CLOSED_TICKS = 1900
GRIPPER_OPEN_TICKS = 3100
GRIPPER_ZERO_TICK = 3100
RAD_PER_TICK = (2.0 * math.pi) / 4096.0


def gripper_position_to_rad(position: float) -> float:
    """Map normalized gripper position in [0.0, 1.0] (1900..3100 ticks) to joint_7 radians."""
    p = max(0.0, min(1.0, float(position)))
    ticks = GRIPPER_CLOSED_TICKS + p * (GRIPPER_OPEN_TICKS - GRIPPER_CLOSED_TICKS)
    return (ticks - GRIPPER_ZERO_TICK) * RAD_PER_TICK


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="MuJoCo demonstrator for 7-DOF SO-ARM1016")
    parser.add_argument(
        "--scene",
        type=Path,
        default=DEFAULT_SCENE,
        help=f"Path to MuJoCo scene XML (default: {DEFAULT_SCENE.name})",
    )
    parser.add_argument(
        "--no-animate",
        action="store_true",
        help="Start in manual interactive mode (use MuJoCo Control sliders to move joints)",
    )
    parser.add_argument(
        "--gripper",
        type=float,
        default=None,
        help="Optional fixed normalized gripper position in [0.0, 1.0] (0.0=closed 1900 ticks, 1.0=open 3100 ticks)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run physics simulation without opening a GUI window (useful for testing)",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help="Optional duration in seconds before exiting automatically",
    )
    return parser.parse_args()


def demo_targets(t: float) -> list[float]:
    """Compute smooth collision-free sinusoidal targets [joint_1..joint_7] in radians."""
    # Ramp smoothly from zero pose into an extended ready posture, then wave all 7 joints
    ramp = min(1.0, t / 1.5)
    s = 0.5 - 0.5 * math.cos(math.pi * ramp)
    q1 = s * (0.9 * math.sin(0.45 * t))
    q2 = s * (0.95 + 0.35 * math.sin(0.60 * t - math.pi / 2.0))
    q3 = s * (-1.15 - 0.35 * math.sin(0.60 * t - math.pi / 2.0))
    q4 = s * (0.45 + 0.35 * math.sin(0.85 * t))
    q5 = s * (0.65 * math.sin(0.75 * t))
    q6 = s * (0.90 * math.sin(0.95 * t))
    q7 = s * (-0.90 + 0.65 * math.sin(1.40 * t))
    return [q1, q2, q3, q4, q5, q6, q7]


def print_model_summary(model: mujoco.MjModel) -> None:
    model_name = model.names.split(b"\x00", 1)[0].decode(errors="replace")
    print(f"Loaded MuJoCo model: {model_name}")
    print(f"  nq={model.nq}, nv={model.nv}, nu={model.nu}, nbody={model.nbody}, ngeom={model.ngeom}")
    data = mujoco.MjData(model)
    mujoco.mj_forward(model, data)
    for j in range(model.njnt):
        jname = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, j)
        lo, hi = model.jnt_range[j]
        local_axis = model.jnt_axis[j].round(4).tolist()
        world_axis = data.xaxis[j].round(4).tolist()
        print(
            f"  joint[{j}] {jname}: local_axis={local_axis}, "
            f"world_axis@q0={world_axis}, range=[{lo:.4f}, {hi:.4f}] rad"
        )


def main() -> None:
    args = parse_args()
    scene_path = args.scene.resolve()
    if not scene_path.is_file():
        raise FileNotFoundError(f"Scene file not found: {scene_path}")

    model = mujoco.MjModel.from_xml_path(str(scene_path))
    data = mujoco.MjData(model)
    print_model_summary(model)

    animate = not args.no_animate

    if args.headless:
        duration = args.duration if args.duration is not None else 3.0
        steps = int(duration / model.opt.timestep)
        max_ncon = 0
        for _ in range(steps):
            if animate:
                targets = demo_targets(data.time)
                data.ctrl[: len(targets)] = targets[: model.nu]
            if args.gripper is not None and model.nu >= 7:
                data.ctrl[6] = gripper_position_to_rad(args.gripper)
            mujoco.mj_step(model, data)
            max_ncon = max(max_ncon, int(data.ncon))
        print(
            f"Headless run complete ({duration:.2f}s, {steps} steps): "
            f"qpos={data.qpos.round(4).tolist()}, max_ncon={max_ncon}"
        )
        return

    state = {"animate": animate, "gripper_override": args.gripper}

    def key_callback(keycode: int) -> None:
        if keycode in (ord("A"), ord("a")):
            state["animate"] = not state["animate"]
            mode = "ON" if state["animate"] else "OFF (manual control)"
            print(f"Demo animation: {mode}")
        elif keycode in (ord("O"), ord("o")):
            state["gripper_override"] = 1.0
            print(f"Gripper OPEN (pos=1.0 -> 3100 ticks, {gripper_position_to_rad(1.0):+.4f} rad)")
        elif keycode in (ord("G"), ord("g")):
            state["gripper_override"] = 0.0
            print(f"Gripper CLOSED (pos=0.0 -> 1900 ticks, {gripper_position_to_rad(0.0):+.4f} rad)")

    print("Starting MuJoCo viewer...")
    print("  Press 'A' to toggle demo animation, 'O' to open gripper (1.0), 'G' to close gripper (0.0).")
    print("  Close the window to exit.")

    start_wall = time.perf_counter()
    with mujoco.viewer.launch_passive(model, data, key_callback=key_callback) as viewer:
        try:
            while viewer.is_running():
                step_start = time.perf_counter()

                if state["animate"]:
                    targets = demo_targets(data.time)
                    data.ctrl[: len(targets)] = targets[: model.nu]
                if state["gripper_override"] is not None and model.nu >= 7:
                    data.ctrl[6] = gripper_position_to_rad(state["gripper_override"])

                mujoco.mj_step(model, data)
                viewer.sync()

                if (
                    args.duration is not None
                    and (time.perf_counter() - start_wall) >= args.duration
                ):
                    break

                remaining = model.opt.timestep - (time.perf_counter() - step_start)
                if remaining > 0:
                    time.sleep(remaining)
        except KeyboardInterrupt:
            print("\nStopped MuJoCo demonstrator.")
        finally:
            viewer.close()
            while viewer.is_running():
                time.sleep(0.01)

    for thread in threading.enumerate():
        if thread is not threading.main_thread() and thread.is_alive():
            thread.join(timeout=2.0)


if __name__ == "__main__":
    main()
