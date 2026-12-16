# SO-ARM1016

## 6-DoF arm (+ gripper) based on SO-101

<img src="./assets/images/so-arm1016-readme.jpg" alt="Side-by-side views of the SO-ARM1016 CAD model and assembled robotic arm" width="100%">

SO-1016 is an open-source modification of the [SO-101](https://github.com/TheRobotStudio/SO-ARM100) robotic arm by The Robot Studio.
It adds a **wrist yaw** joint to the arm, giving the arm itself **6 degrees of freedom**.
That means the end effector can reach any position and any orientation in its workspace.

For about **US$30**, you can upgrade your SO-101 to a 6-DoF arm and keep the gripper. The upgrade is reversible, so you can return your arm to its original configuration at any time.

The included URDF model describes the arm’s links and joints so you can use it with ROS 2 tools.

- [Run the simulation demos](./simulation/SIMULATION_TEMPLATES.md)
- Buy a Feetech ST-3215 motor that matches the motors in your arm
- [3D print the parts](./hardware/3DPRINT.md)
- [Upgrade the follower arm](./hardware/FOLLOWER_UPGRADE.md)

## Credits and license

SO-1016 is an independent derivative of [SO-ARM100/SO-101](https://github.com/TheRobotStudio/SO-ARM100) by The Robot Studio, licensed under the Apache License 2.0.
It is not affiliated with or endorsed by The Robot Studio.

Original design © The Robot Studio. Modifications © 2026 AGAFUA, LLC, released under the Apache License 2.0 (see [LICENSE](LICENSE)).
