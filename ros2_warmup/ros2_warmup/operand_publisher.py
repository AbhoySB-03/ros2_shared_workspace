'''
operand_publisher
===
This script publishes two random operands and a random operator to respective topics.

Package: ros2_warmup
Author: Abhoy Sagar Bhowmik
Email: eez258580@iitd.ac.in
'''
# import ROS2 Python libraries
import rclpy
from rclpy.node import Node

# Import message types Data Structures
from std_msgs.msg import Int64
from std_msgs.msg import String

# Other libraries
import random


class OperandPublisher(Node):
    def __init__(self):
        '''
        OperandPublisher Node class. This will generate two random operands and a random operator,
        and publish them to the topics 'operand1', 'operand2', and 'operator'
        
        '''
        super().__init__('operand_publisher')  # initialize the node with a name

        # create publishers for operands and operator
        # 'operand1' and 'operand2' will publish Int64 messages
        self.pub1=self.create_publisher(Int64, 'operand1', 10)
        self.pub2=self.create_publisher(Int64, 'operand2', 10)
        # 'operator' will publish String messages
        self.op_pub=self.create_publisher(String, 'operator', 10)

        # generate two random operands between 1 and 100     
        self.operand1 = random.randint(1, 100)
        self.operand2 = random.randint(1, 100)

        # and a random operator from the list ['+', '-', '*', '/']
        self.operator = random.choice(['+', '-', '*', '/'])

        # creating a timer callback.
        self.timer = self.create_timer(0.01, self.publish)   # This will call self.publish() every 0.01 second

    def publish(self):
        '''
        Publish two random operands and a random operator to their respective topics.    
        '''
        # Create message objects
        msg1 = Int64()
        msg1.data = self.operand1    # assign the random operand to the message data
        self.pub1.publish(msg1)     # publish the message

        # Do the same for operand2 and operator
        msg2 = Int64()
        msg2.data = self.operand2
        self.pub2.publish(msg2)

        msg_op = String()
        msg_op.data = self.operator
        self.op_pub.publish(msg_op)

def main(args=None):
    rclpy.init(args=args)   # initialize the ROS2 Python client library. This is necessary for any ROS2 Python program.
    node = OperandPublisher()   # create an instance of the OperandPublisher node
    rclpy.spin(node)  # spin will execute callbacks (like in this case the timer callback) until the given node is shut down
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()