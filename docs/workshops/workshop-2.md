Drive in a Circle of Radius 0.5 m
Key formula:
radius = linear_velocity / angular_velocity

ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist \"{linear: {x: 0.2, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.4}}"
To keep moving in a circle for ~8 seconds:ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \"{linear: {x: 0.2, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.4}}" -r 4
Side 1: Move forward 1 meter

Assume:speed = 0.2 m/s
distance = 1m
time = 1 / 0.2 = 5 sec

ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
"{linear: {x: 0.2, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" -r 2




https://chatgpt.com/c/691a0e21-12a8-8333-a18c-16d9846ae899
https://chatgpt.com/share/691a1813-729c-800a-8d47-4f7d4439c3a6






