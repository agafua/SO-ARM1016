# SO-ARM1016 Simulation Templates (URDF & MuJoCo)

Standalone **URDF** and **MuJoCo (MJCF)** robot models and interactive Python demonstrators for the **SO-ARM1016** robotic arm (**6-DOF arm + 1-DOF moving-jaw gripper**, 7 Feetech STS3215 servos, wrist camera mount, and rear ArUco ID 7 marker).

## Folder Structure

```text
simulation/
├── SIMULATION_TEMPLATES.md  # This guide
├── pyproject.toml           # Python dependencies for uv
├── uv.lock                  # Reproducible dependency lockfile
├── .gitignore               # Ignores .venv/, caches, and compiled binaries
├── so1016.urdf              # 7-DOF URDF robot description (visual + collision + inertials)
├── so1016.xml               # 7-DOF MuJoCo MJCF model matching so1016.urdf
├── scene.xml                # MuJoCo scene (lighting, skybox, floor) including so1016.xml
├── demo_mujoco.py           # Interactive MuJoCo physics & viewer demonstrator
├── demo_urdf.py             # Interactive Pinocchio + MeshCat URDF demonstrator
└── meshes/                  # 18 binary STL meshes in meters (visual + collision)
```

---

## Prerequisites & Installation (`uv`)

This folder uses [`uv`](https://docs.astral.sh/uv/) to manage Python and all simulation dependencies (`mujoco`, `pin` / Pinocchio, `meshcat`, and `numpy`) reproducibly via `pyproject.toml` and `uv.lock`.

### 1. Install `uv` (if not already installed)

- **Linux / macOS:**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **Homebrew (macOS / Linux):**
  ```bash
  brew install uv
  ```

### 2. Install Python Dependencies

From the repository root, enter the `simulation` directory and sync the virtual environment:

```bash
cd simulation
uv sync
```

> **Note:** `uv` automatically downloads a compatible Python (`>=3.12`) if one is not already installed on your system and creates an isolated `.venv/` inside `simulation/` (ignored by git). Running `uv run ...` directly will also sync the environment automatically on first launch.

---

## Launching the Demonstrators

Run all commands from inside `simulation/`.

### 1. MuJoCo Demonstrator (`demo_mujoco.py`)

Loads `scene.xml` (which includes `so1016.xml`) and opens the interactive MuJoCo viewer with a smooth 7-joint sinusoidal animation:

```bash
# Linux / Windows
uv run demo_mujoco.py

# macOS (MuJoCo's passive viewer requires mjpython on macOS)
uv run mjpython demo_mujoco.py
```

#### Useful CLI Options

```bash
# Start in manual control mode (use the right-hand Control sliders to drive joint_1..joint_7)
uv run demo_mujoco.py --no-animate

# Hold the gripper at a fixed normalized position: 0.0 = closed (1900 ticks), 1.0 = open (3100 ticks)
uv run demo_mujoco.py --no-animate --gripper 1.0
uv run demo_mujoco.py --no-animate --gripper 0.0

# Run a headless physics check without opening a GUI window (useful on servers / CI)
uv run demo_mujoco.py --headless --duration 3.0
```

#### Viewer Keyboard Shortcuts

| Key / Menu | Action |
| --- | --- |
| `A` | Toggle demo animation ON / OFF (manual Control sliders) |
| `O` / `G` | Open (`1.0`) / close (`0.0`) the gripper |
| `2` | Toggle **visual** meshes (Geom Group 2) |
| `3` | Toggle **collision** meshes (Geom Group 3, translucent blue) |
| `C` / `F` | Toggle live contact points / contact force arrows |
| `T` / `W` | Toggle transparent rendering / wireframe |
| **Rendering → Convex Hull** | Overlay the exact convex hulls MuJoCo uses for mesh collision checking |

---

### 2. URDF Demonstrator (`demo_urdf.py` — Pinocchio + MeshCat)

Loads `so1016.urdf` with Pinocchio (`pin`), prints the joint limits and link transforms at `q = 0`, and launches an interactive 3D MeshCat viewer in your web browser (`http://127.0.0.1:7000/static/`):

```bash
# Animated 7-DOF demo (opens browser automatically)
uv run demo_urdf.py

# Show link coordinate frames (blue +Z axis = joint rotation axis) and collision meshes
uv run demo_urdf.py --show-frames --show-collisions

# Display a static joint configuration [joint_1 .. joint_7] in radians
uv run demo_urdf.py --static --q 0 0.9 -1.1 0.5 0 0 -1.2

# Start server without auto-opening a browser window (open printed URL manually)
uv run demo_urdf.py --no-browser
```

---

## Robot Kinematics & Coordinate Frame Convention

- All structural STL meshes in `meshes/` are exported in **meters** in the common CAD `base_link` frame at `q = 0`.
  - `simplified_motor.stl` is shared across all 7 servos with per-servo local transforms.
  - `simplified_camera.stl` sits at the origin of `camera_board_link`; `aruco_marker_id_7.stl` (visual-only) sits at the origin of `cv_marker_link`.
- Every moving link (`link_1`..`link_7`) is oriented so that its **local `+Z` axis (`[0, 0, 1]`)** is its positive revolute rotation axis (matching increasing Feetech STS3215 encoder tick counts).
- Both `so1016.urdf` and `so1016.xml` share identical link origins, rotations, joint limits, rigid-body masses, and full inertia tensors.

| Link | Parent | Joint | Limit (rad) | World Axis (`+Z`) | World Origin (`q = 0`, m) | Meshes |
| --- | --- | --- | --- | --- | --- | --- |
| `base_link` | world | fixed | — | — | `[0, 0, 0]` | `base_so101.stl`, `base_motor_holder_so101.stl`, `simplified_motor.stl` (M1) |
| `link_1` | `base_link` | `joint_1` | `[-1.9199, +1.9199]` | `[0, 0, -1]` | `[0, 0, 0.0466]` | `rotation_pitch_so101.stl`, `motor_holder_so101_base.stl`, `simplified_motor.stl` (M2) |
| `link_2` | `link_1` | `joint_2` | `[-0.3500, +2.7925]` | `[1, 0, 0]` | `[0, -0.0306, 0.119]` | `upper_arm_so101.stl`, `simplified_motor.stl` (M3) |
| `link_3` | `link_2` | `joint_3` | `[-2.7925, +0.0500]` | `[1, 0, 0]` | `[0, 0.082, 0.147]` | `under_arm_so101.stl`, `motor_holder_so101_wrist.stl`, `simplified_motor.stl` (M4) |
| `link_4` | `link_3` | `joint_4` | `[-1.7453, +1.7453]` | `[1, 0, 0]` | `[0, -0.053, 0.152]` | `wrist_pitch_SO1016.stl`, `simplified_motor.stl` (M5) |
| `link_5` | `link_4` | `joint_5` | `[-2.6180, +2.6180]` | `[0, 0, 1]` | `[0, -0.093, 0.195]` | `motor_holder_so1016_wrist_yaw.stl`, `wrist_yaw_so1016.stl`, `stopper_so1016_follower.stl`, `simplified_motor.stl` (M6) |
| `link_6` | `link_5` | `joint_6` | `[-2.7925, +2.7925]` | `[0, 1, 0]` | `[0, -0.095, 0.152]` | `wrist_roll_follower_so101.stl`, `camera_mount_so1016.stl`, `camera_cover_so1016.stl`, `simplified_motor.stl` (M7) |
| `camera_board_link` | `link_6` | fixed | — | — | `[0, -0.14923, 0.21592]` | `simplified_camera.stl` |
| `cv_marker_link` | `link_6` | fixed | — | — | `[0, -0.1435, 0.2192]` | `aruco_marker_id_7.stl` (visual-only) |
| `grasp_frame` | `link_6` | fixed | — | `[0, -1, 0]` (`+Z` outward) | `[0.004, -0.215, 0.152]` | — (gripper TCP: `xyz=[0.004, 0, -0.12]`, `rpy=[π, 0, 0]` in `link_6`) |
| `link_7` | `link_6` | `joint_7` | `[-1.8500, +0.2500]` | `[0, 0, -1]` | `[-0.02, -0.137, 0.153]` | `moving_jaw_so101.stl` |

---

## Using the Templates in Your Own Project

- **MuJoCo:** Include `so1016.xml` in your own scene XML (as `scene.xml` does via `<include file="so1016.xml"/>`) and keep the `meshes/` directory alongside it (or update `<compiler meshdir="..."/>`). Two keyframes (`zero` and `ready`) and 7 STS3215 position actuators (`joint_1`..`joint_7`) are pre-configured.
- **URDF (Pinocchio, ROS 2, PyBullet, Isaac, etc.):** Load `so1016.urdf` directly with relative `meshes/*.stl` paths, or wrap it in xacro / replace `meshes/` with `package://<your_pkg>/meshes/` for ROS 2.

---

## Troubleshooting

- **macOS `RuntimeError` when launching MuJoCo viewer:** Use `uv run mjpython demo_mujoco.py` instead of `uv run demo_mujoco.py`.
- **Headless Linux / SSH without a display:** Use `uv run demo_mujoco.py --headless` for MuJoCo physics checks, or `uv run demo_urdf.py --no-browser` and forward port `7000` (`ssh -L 7000:127.0.0.1:7000 ...`) to inspect the URDF in your local browser.
- **Linux Wayland / OpenGL viewer issues:** If MuJoCo fails to create a window under Wayland, try `SDL_VIDEODRIVER=x11 uv run demo_mujoco.py` or `GLFW_PLATFORM=x11 uv run demo_mujoco.py`.
