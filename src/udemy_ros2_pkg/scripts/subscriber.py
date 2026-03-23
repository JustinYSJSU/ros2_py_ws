#!/usr/bin/python3

import rclpy # needed to use ros2 in python
from rclpy.node import Node
from std_msgs.msg import String # string message type to be used in publisher

class HelloWorldSubscriber(Node):
    def __init__(self):
        super().__init__("hello_world_sub_node")
        # msg type, topic name, callback function
        self.sub = self.create_subscription(String, "hello_world", self.subscriber_callback, 10)

    def subscriber_callback(self, msg):
        print("Received message: " + msg.data)

def main():
    rclpy.init() # initialize ros2 communication
    my_sub = HelloWorldSubscriber()
    print("Waiting for data to be published")

    try:
        rclpy.spin(my_sub) # run until interrupt via keyboard
    except KeyboardInterrupt:
        print("Terminating node...")
        my_sub.destroy_node()

if __name__ == '__main__':
    main()
