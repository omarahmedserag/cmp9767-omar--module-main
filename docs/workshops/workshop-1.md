Teleoperation. Leave the RVIZ running. In a new terminal start the keyboard teleoperation node

ros2 run teleop_twist_keyboard teleop_twist_keyboard
and drive the robot around using the keyboard. Have fun, but pay attention to other robots and your human fellows, though!


ros2 run teleop_twist_keyboard teleop_twist_keyboard

Inspect the robot's nodes and topics by using the ros2 node and ros2 topic commands (in a new terminal). When you type the command without any additional arguments, you should see all available options. Display and compare the format of the following topics /odom, /scan, /tf and /camera/color/image_raw. You might want to also refer to the official node and topic tutorials.

Now, let us use the graphical visualiser RVIZ to look at the robot and its sensor topics. Start by typing
rviz2 -d /opt/ros/lcas/install/limo_description/share/limo_description/rviz/model_sensors_real.rviz
rviz2 -d /opt/ros/lcas/install/limo_description/share/limo_description/rviz/model_sensors_real.rviz

rSimulator
To start the simulator, open a new terminal in VSCode (look for the +button in the terminal tab or from the Menu bar at the top) and execute the following commands:
ros2 launch limo_gazebosim limo_gazebo_diff.launch.py
ros2 launch limo_gazebosim limo_gazebo_diff.launch.pyos2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.5}}"