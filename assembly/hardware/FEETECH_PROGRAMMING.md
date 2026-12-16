# Feetech Motor Programming

This guide explains how to configure and control Feetech motors. The steps have been tested on the STS3215, STS3235, and STS3250 series.

## Feetech Servo Tool

Use [Feetech Servo Tool](https://github.com/dgmz/feetech-servo-tool) to set a motor’s position or change its ID.

## Connect to a motor

### Start Feetech Servo Tool

```bash
./dist/Servo-Tool
```

### Select the serial port

Under **Com Settings**, select the port connected to your motors from the **Com** list. For example, select `/dev/ttyACM0`.

<img src="../../assets/images/feetech-programming-1.png" alt="The Com drop-down list under Com Settings is underlined in red">

*Fig. 1. Serial port selection*

### Open the port

Click **Open** to start communicating through the selected port.

<img src="../../assets/images/feetech-programming-2.png" alt="The Open button below the serial port settings is underlined in red">

*Fig. 2. Opening the selected port*

### Search for connected motors

Under **Servo List**, click **Search** to find the motors connected to the port.

<img src="../../assets/images/feetech-programming-3.png" alt="The Search button above the list of motors is underlined in red">

*Fig. 3. Searching for connected motors*

## Select a motor

In **Servo List**, click the row for the motor you want to configure or control. Figure 4 shows the row for motor #4.

<img src="../../assets/images/feetech-programming-4.png" alt="The STS3215 entry for motor #4 is outlined in red in the servo list">

*Fig. 4. Selecting motor #4*

The selected motor is ready to configure or control.

## Set the motor position

[Connect to the motor chain](#connect-to-a-motor) and [select the motor](#select-a-motor) you want to move.

### Enter the target position

On the **Debug** tab, enter the target position in the **Goal** field under **Servo Control**.

<img src="../../assets/images/feetech-programming-5.png" alt="The Goal field in Servo Control shows 2047 and is outlined in red">

*Fig. 5. Target position in the Goal field*

### Move the motor

Click **Set** under **Servo Control**. The motor will move toward the target position.

<img src="../../assets/images/feetech-programming-6.png" alt="The Set button in Servo Control is outlined in red next to a target position of 3000">

*Fig. 6. Sending the target position to the motor*

## Change the motor ID

[Connect to the motor chain](#connect-to-a-motor) and [select the motor](#select-a-motor) whose ID you want to change.

### Select the ID field

Open the **Programming** tab. In the table, select the **ID** row at address **5**.

<img src="../../assets/images/feetech-programming-7.png" alt="The Programming tab is underlined and the ID row at address 5 is outlined in red">

*Fig. 7. ID field at address 5 on the Programming tab*

### Set the new motor ID

Enter the new motor ID in the **ID** field at the bottom right, then click **Set**.

<img src="../../assets/images/feetech-programming-8.png" alt="The ID row is selected and the Set button beside the ID field is underlined in red">

*Fig. 8. Setting the new motor ID*
