# CMP9767 Robot Movement Exercises

This repository contains my ROS 2 exercises for controlling a LIMO robot. The Python examples and shell script publish velocity commands to `/cmd_vel`. The repository also includes workshop notes and saved TF frame diagrams.

## Repository contents

| Path | Description |
| --- | --- |
| `src/move_circle.py` | Publishes a constant forward and turning velocity, making the robot drive in a circle. |
| `src/move_square.py` | Repeats a four-sided path by moving forward and turning for set amounts of time. |
| `scripts/drive_robot.sh` | Runs a short circle followed by a four-sided movement sequence, then publishes a stop command. |
| `docs/workshops/workshop-1.md` | Workshop notes on robot teleoperation, ROS 2 topics, RViz, and the simulator. |
| `docs/workshops/workshop-2.md` | Notes and command examples for circular and straight-line movement. |
| `docs/frames/` | Saved ROS 2 TF frame reports (`.gv` and `.pdf`) from the LIMO robot. |

## Set up the environment

The included VS Code Dev Container uses the L-CAS teaching image with ROS 2 Humble and the LIMO software environment. To use it:

1. Install Docker and the Visual Studio Code **Dev Containers** extension.
2. Open this repository in Visual Studio Code.
3. Run **Dev Containers: Reopen in Container** from the Command Palette and wait for the container to start.

The container configures the ROS environment when a terminal starts. The simulator and movement examples should be run from terminals inside the container.

## Run the examples

Start the LIMO simulator in one terminal:

```bash
ros2 launch limo_gazebosim limo_gazebo_diff.launch.py
```

In another terminal, run one of the movement examples:

```bash
python3 src/move_circle.py
```

```bash
python3 src/move_square.py
```

Both Python nodes keep running and publishing velocity commands until stopped with `Ctrl+C`. The circle uses a forward speed of `0.2 m/s` and a turn rate of `0.4 rad/s`. The square controller uses `0.2 m/s` for five seconds per side and turns at `0.5 rad/s` for approximately 3.14 seconds. These are timed commands, so the path and distances are approximate.

To run the combined shell-script demonstration:

```bash
bash scripts/drive_robot.sh
```

It publishes circular motion for eight seconds, then repeats four timed forward-and-turn steps and sends a zero-velocity command. It uses the same `/cmd_vel` topic, so do not run it at the same time as either Python example.

To stop the robot by publishing a zero-velocity command from another terminal:

```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist \
"{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
```

## Notes

- Start the simulator before running a movement example.
- The examples use timed, open-loop movement; they do not measure the robot's actual distance or correct its position.
- Check that the robot's area is clear before sending movement commands.
