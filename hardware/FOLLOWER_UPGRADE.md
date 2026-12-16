# Upgrade the SO-101 follower to a 6-DoF arm with a gripper

Choose the same motor model used in the other joints of your follower. For example, a 12 V follower can use a Feetech ST-3215-C018.

## Preparation

### Gather the upgrade parts

- [SO-1016 roll stopper for the follower](../STL/follower/Roll_Stopper_SO1016_Follower.STL)
- [SO-1016 wrist pitch](../STL/common/Wrist_Pitch_SO1016.STL)
- [SO-1016 motor holder for wrist yaw](../STL/common/Motor_holder_SO1016_Wrist_Yaw.STL)
- [SO-1016 wrist yaw](../STL/common/Wrist_Yaw_SO1016.STL)
- Feetech ST-3215 motor

<img src="../assets/images/follower-assembly-1.jpg" alt="Four printed SO-1016 parts and a Feetech motor kit" width="100%">

*Fig. 1. Parts for the upgrade*

### Prepare the original SO-101 follower

Have your original SO-101 follower ready for disassembly.

<img src="../assets/images/follower-assembly-2.jpg" alt="Assembled SO-101 follower with the gripper and camera mount in place" width="100%">

*Fig. 2. Original SO-101 follower*

### Install Feetech Servo Tool

Install Feetech Servo Tool on your computer. See [Programming a Feetech Motor](../assembly/hardware/FEETECH_PROGRAMMING.md) for details.

## Disassemble the SO-101

### Remove the moving jaw and its motor

If necessary, remove the camera mount first. Remove the four M2 screws that secure motor #6 to the fixed jaw (`Wrist_Roll_Follower_SO101`). Remove motor #6 with the moving jaw still attached.

<img src="../assets/images/follower-assembly-3.jpg" alt="Moving jaw and motor #6 removed together from the fixed jaw" width="100%">

*Fig. 3. Moving jaw and motor #6 removed as a unit*

### Straighten joint #4

Straighten joint #4 as shown in Fig. 4 to preserve its range of motion.

<img src="../assets/images/follower-assembly-4.jpg" alt="Blue line showing the alignment of joint #4 when straight" width="100%">

*Fig. 4. Joint #4 in the straight position*

### Disconnect the SO-101 wrist roll–pitch link from motor #4

Remove the eight M3 screws and detach the wrist roll–pitch link from motor #4.

Do not turn the servo horn on motor #4 after removing the link. If the horn turns about 90° or you are unsure of its position, set motor #4 to position 2047 before reassembly. See [Programming a Feetech Motor](../assembly/hardware/FEETECH_PROGRAMMING.md).

Unplug the serial bus cable for motor #5 from motor #4.

<img src="../assets/images/follower-assembly-5.jpg" alt="Wrist roll–pitch link detached from the exposed servo horn on motor #4" width="100%">

*Fig. 5. SO-101 wrist roll–pitch link disconnected from motor #4*

### Disconnect the serial bus cable for motor #6

Unplug the serial bus cable for motor #6 from the port on motor #5.

<img src="../assets/images/follower-assembly-6.jpg" alt="Moving jaw motor and wrist assembly separated with the bus cable unplugged" width="100%">

*Fig. 6. Serial bus cable for motor #6 disconnected from motor #5*

### Center motor #5

Move motor #5 (the wrist roll motor) to the midrange position shown in Fig. 7. Do not turn the servo horn afterward.

If the horn turns about 90° or you are unsure of its position, set motor #5 to position 2047 before reassembly. See [Programming a Feetech Motor](../assembly/hardware/FEETECH_PROGRAMMING.md).

<img src="../assets/images/follower-assembly-7.jpg" alt="Fixed jaw aligned with the wrist roll–pitch link at the midpoint of travel" width="100%">

*Fig. 7. Motor #5 in the midrange position*

### Detach the follower wrist roll from the servo horn

Unscrew the SO-101 follower wrist roll from the servo horn on motor #5.

<img src="../assets/images/follower-assembly-8.jpg" alt="Fixed jaw separated from the servo horn on the wrist roll–pitch link" width="100%">

*Fig. 8. SO-101 follower wrist roll removed from the servo horn on motor #5*

### Remove motor #5 from the wrist roll–pitch link

1. Remove the four M2 screws that hold the motor in place.
2. Remove the M3 screw that secures the servo horn. Gently lift the horn off the motor a little at a time, as shown in Fig. 9.
3. Unplug the serial bus cable from the motor.
4. Remove the motor from the wrist roll–pitch link.

> [!TIP]
> If the M3 screw is difficult to loosen, connect motor #5 to the controller board and set it to position 2047 (see [Programming a Feetech Motor](../assembly/hardware/FEETECH_PROGRAMMING.md)). Leave the motor powered while you loosen the screw. The motor will try to hold its position, making the screw easier to loosen.

<img src="../assets/images/follower-assembly-9.jpg" alt="Servo horn partially lifted off the motor shaft" width="100%">

*Fig. 9. Removing the servo horn from motor #5*

<img src="../assets/images/follower-assembly-10.jpg" alt="Motor, servo horn, and wrist roll–pitch link separated" width="100%">

*Fig. 10. Motor #5 removed from the wrist roll–pitch link*

Disassembly of the SO-101 is complete.

## Assemble the SO-1016

### Prepare the motors for assembly

For instructions on changing motor IDs and setting positions, see [Programming a Feetech Motor](../assembly/hardware/FEETECH_PROGRAMMING.md).

1. Change the ID of the original moving jaw motor from #6 to #7.
2. Change the ID of the original wrist roll motor from #5 to #6. Set it to position 2047 and attach the servo horn in the orientation shown in Fig. 11.
3. Set the new motor’s ID to #5 and its position to 2047. Check the servo horn against Fig. 11 and adjust its orientation if necessary.

<img src="../assets/images/follower-assembly-11.jpg" alt="From left to right, motor #7 with the moving jaw and motors #6 and #5 with their servo horns at position 2047" width="100%">

*Fig. 11. Servo horn orientations and new motor IDs (#7, #6, and #5 from left to right)*

The printed sheet in Fig. 11 lists the original ID as 6 twice. Use the steps above to change the IDs. The labels on the motors show their new IDs.

**The remaining steps use the new motor IDs.**

### Attach the roll stopper to the SO-1016 wrist yaw

Use two M2 screws from the motor kit to secure the roll stopper to the SO-1016 wrist yaw.

<img src="../assets/images/follower-assembly-12.jpg" alt="Roll stopper secured to the wrist yaw with two screws" width="100%">

*Fig. 12. Roll stopper on the SO-1016 wrist yaw*

### Attach motor #5 to the SO-1016 wrist pitch

Secure motor #5 to the SO-1016 wrist pitch with four M2 screws.

<img src="../assets/images/follower-assembly-13.jpg" alt="Motor #5 fitted into the printed wrist pitch" width="100%">

*Fig. 13. Motor #5 on the SO-1016 wrist pitch*

### Attach the SO-1016 wrist yaw

Secure the SO-1016 wrist yaw to the assembly with eight M3 screws. Pass the screwdriver through the access holes to reach the screws on the inside.

<img src="../assets/images/follower-assembly-14a.jpg" alt="Screwdriver passing through an access hole to reach an inner screw" width="100%">

*Fig. 14a. Tightening the screws from the inside*

<img src="../assets/images/follower-assembly-14b.jpg" alt="Wrist yaw attached to the wrist pitch assembly" width="100%">

*Fig. 14b. SO-1016 wrist yaw in place*

### Attach motor #6 to the SO-1016 wrist yaw

1. Insert motor #6 into the wrist yaw.
2. Fit the SO-1016 motor holder for wrist yaw over the motor from above.
3. Secure the motor with four M2 screws.

<img src="../assets/images/follower-assembly-15.jpg" alt="Motor #6 in the wrist yaw with the motor holder in place" width="100%">

*Fig. 15. Motor #6 on the SO-1016 wrist yaw*

### Attach the original SO-101 follower wrist roll

Use four M3 screws to attach the wrist roll from the original SO-101 follower.

<img src="../assets/images/follower-assembly-16.jpg" alt="Original orange wrist roll attached to the white wrist yaw assembly" width="100%">

*Fig. 16. Original SO-101 follower wrist roll on the new assembly*

### Attach motor #7

If your SO-101 uses M3 nuts for the camera mount, insert two of them into the follower wrist roll.

<img src="../assets/images/follower-assembly-17a.jpg" alt="Two M3 nuts seated in the follower wrist roll" width="100%">

*Fig. 17a. M3 nuts for the camera mount*

Secure motor #7 to the follower wrist roll with four M2 screws.

<img src="../assets/images/follower-assembly-17b.jpg" alt="Motor #7 and the moving jaw attached to the follower wrist roll" width="100%">

*Fig. 17b. Motor #7 in place*

### Attach the assembly to motor #4

Attach the wrist and gripper assembly to motor #4 as shown in Fig. 18.

<img src="../assets/images/follower-assembly-18.jpg" alt="Wrist and gripper assembly connected to motor #4 on the arm" width="100%">

*Fig. 18. Wrist assembly attached to motor #4*

### Attach the camera mount

If you have a camera mount, attach it now.

### Connect the serial bus cables

1. Connect the motors in a daisy chain using the serial bus cables.
2. Make sure the serial bus cable from motor #1 is connected to the USB board.
3. Connect to the USB board and verify that Feetech Servo Tool detects all seven motors. See [Programming a Feetech Motor](../assembly/hardware/FEETECH_PROGRAMMING.md).
4. Position the arm as shown in Fig. 19. Compare each motor’s **[56] Current Position** reading with the approximate values in the table below.

<img src="../assets/images/follower-assembly-19.jpg" alt="Side view of the assembled follower with the arm folded, the forearm horizontal, and the gripper pointing left" width="100%">

*Fig. 19. Arm position for checking motor readings*

**Approximate motor positions**

| Motor | [56] Current Position |
| --- | ---: |
| 1 | 2047 |
| 2 | 900 |
| 3 | 3100 |
| 4 | 2100 |
| 5 | 2047 |
| 6 | 2047 |
| 7 | 3200 |

Route the cables through the cable holders. Assembly is complete.
