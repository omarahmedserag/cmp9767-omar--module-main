import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rclpy.executors import SingleThreadedExecutor
import time

class SquareController(Node):

    def __init__(self):
        super().__init__('square_controller')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        
        # Create a timer to run the square pattern
        self.timer = self.create_timer(0.1, self.run_square)  # Check every 100ms
        self.state = 'start'
        self.side_count = 0
        self.action_start_time = 0
        self.move_duration = 5.0  # seconds to move forward
        self.rotate_duration = 6.28 / 4 / 0.5  # ~3.14 seconds for 90 degrees at 0.5 rad/s

    def move_forward(self):
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.0
        self.publisher_.publish(msg)

    def rotate_90(self):
        msg = Twist()
        msg.linear.x = 0.0
        msg.angular.z = 0.5  # 0.5 rad/s
        self.publisher_.publish(msg)

    def stop_robot(self):
        msg = Twist()
        self.publisher_.publish(msg)
        self.get_logger().info("Robot stopped.")

    def run_square(self):
        current_time = self.get_clock().now().nanoseconds / 1e9
        
        if self.state == 'start':
            self.get_logger().info("Starting infinite square motion...")
            self.state = 'moving'
            self.side_count = 0
            self.action_start_time = current_time
            
        elif self.state == 'moving':
            self.move_forward()
            self.get_logger().info("Moving forward...")
            
            if current_time - self.action_start_time >= self.move_duration:
                self.state = 'rotating'
                self.action_start_time = current_time
                self.get_logger().info("Finished moving, starting rotation...")
                
        elif self.state == 'rotating':
            self.rotate_90()
            self.get_logger().info("Rotating 90 degrees...")
            
            if current_time - self.action_start_time >= self.rotate_duration:
                self.side_count += 1
                if self.side_count < 4:
                    self.state = 'moving'
                    self.action_start_time = current_time
                    self.get_logger().info(f"Side {self.side_count+1} of 4")
                else:
                    # Completed one square, start over infinitely
                    self.get_logger().info("Completed square path. Starting next square...")
                    self.side_count = 0
                    self.state = 'moving'
                    self.action_start_time = current_time


def main(args=None):
    rclpy.init(args=args)
    node = SquareController()
    
    # Use executor to properly handle the node
    executor = SingleThreadedExecutor()
    executor.add_node(node)
    
    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
