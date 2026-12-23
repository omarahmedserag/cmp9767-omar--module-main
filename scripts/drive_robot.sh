#!/bin/bash

echo "Starting circular motion (radius = 0.5m)..."
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
"{linear: {x: 0.2}, angular: {z: 0.4}}" -r 5 &
PID=$!
sleep 8
kill $PID

echo "Circle done. Starting square path..."

for i in {1..4}
do
  echo "Moving forward 1 meter..."
  ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.2}, angular: {z: 0.0}}" -r 5 &
  PID=$!
  sleep 5
  kill $PID

  echo "Turning 90 degrees..."
  ros2 topic pub /cmd_vel geometry_msgs/msg/Twist \
  "{linear: {x: 0.0}, angular: {z: 0.5}}" -r 5 &
  PID=$!
  sleep 3
  kill $PID
done

echo "Stopping robot..."
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist \
"{linear: {x: 0.0}, angular: {z: 0.0}}"

echo "Mission complete!"
