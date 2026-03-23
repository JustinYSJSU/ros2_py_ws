#!/usr/bin/python3

import rclpy # needed to use ros2 in python
from rclpy.node import Node
from std_msgs.msg import String # string message type to be used in publisher

class HelloWorldPublisher(Node): # inherit built-in Node functionality
    def __init__(self):
        super().__init__("hello_world_pub_node")
        self.pub = self.create_publisher(String, "hello_world", 10) # required args: type of message, topic name, queue size
        self.time = self.create_timer(0.5, self.publish_hello_world) # every 0.5 seconds, call publish_hello_world()
        self.counter = 0
    def publish_hello_world(self):
        msg = String() # initialize message
        msg.data = "Hello World " + str(self.counter)
        self.pub.publish(msg) # publish message
        self.counter += 1

def main():
    rclpy.init() # initialize ros2 communication
    my_pub = HelloWorldPublisher()
    print("Publisher running...")

    try:
        rclpy.spin(my_pub) # run until interrupt via keyboard
    except KeyboardInterrupt:
        print("Terminating node...")
        my_pub.destroy_node()

if __name__ == '__main__':
    main()