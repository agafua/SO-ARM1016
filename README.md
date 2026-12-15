# SO-ARM1016

## 6-DoF arm (+ gripper) based on SO-101

<img src="./assets/images/so-arm1016-readme.jpg" alt="Side-by-side views of the SO-ARM1016 CAD model and assembled robotic arm" width="100%">

SO-1016 is an open-source modification of the [SO-101](https://github.com/TheRobotStudio/SO-ARM100) robotic arm by The Robot Studio.
It adds a **wrist roll** joint to the arm, giving the arm itself **6 degrees of freedom**.
That means the end effector can reach any position and any orientation in its workspace.

The project includes modifications for **both the follower arm and the leader arm**, so teleoperation stays one-to-one across all joints.

## Why "6 DoF" is confusing, and what changed

| | SO-101 | SO-1016 |
|---|---|---|
| Motors total | 6 | 7 |
| Arm joints (DoF of the arm itself) | 5 | **6** |
| Gripper motor | 1 | 1 |
| Commonly quoted as | "6 DoF" | "6 DoF + gripper" |
| Full pose control (position + orientation) | ❌ (one orientation is constrained) | ✅ |

SO-101 is often described as a "6-DoF arm", but one of those six motors drives the gripper.
The gripper opens and closes; it doesn't move the end effector in space.
So the arm itself has **5 DoF**, which isn't enough to set an arbitrary 3D position *and* 3D orientation (that takes 6).

SO-1016 adds a wrist roll joint. It has **6 arm DoF + 1 gripper DoF (7 motors)**,
which makes it a fully 6-DoF manipulator in the usual robotics sense.

## Features
- Full 6-DoF end-effector pose control
- Additional wrist roll joint
- Independent gripper actuation
- Modified follower arm **and** matching leader arm
- The new joint uses the same motor as joint 4, so no new motor type is needed
- Keeps SO-101 parts where possible

## Credits and license

SO-1016 is an independent derivative of [SO-ARM100/SO-101](https://github.com/TheRobotStudio/SO-ARM100) by The Robot Studio, licensed under the Apache License 2.0.
It is not affiliated with or endorsed by The Robot Studio.

Original design © The Robot Studio. Modifications © 2026 AGAFUA, LLC, released under the Apache License 2.0 (see [LICENSE](LICENSE)).
