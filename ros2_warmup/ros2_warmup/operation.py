import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64
from std_msgs.msg import String

class Operation(Node):
    def __init__(self):
        super().__init__('operation_node')

        # subscription to the operand1
        self.sub1 = self.create_subscription(Int64, 'operand1', self.operand1_callback, 10)

        # TODO: create subscription to operand2
        # TODO: create subscription to operator

        # creating a timer callback to compute and display the result
        self.create_timer(0.01, self.compute_and_display)

        self.operand1 = None
        self.operand2 = None
        self.operator = None

    def operand1_callback(self, msg):
        '''
        Callback function for operand1 subscription.
        
        :param self: Class instance
        :param msg: The received Int64 message will be passed to "msg" during callback
        '''

        # Int64 has the following structure 
        #
        # Int64
        # - data : int64

        self.operand1 = msg.data

    # TODO: Similarly create Callback functions for operand2 and operator subscriptions


    def compute_and_display(self):
        '''
        Perform the operation on the operands and display the result.
        
        :param self: Class Instance
        '''
        # Do nothing until all operands and operator are received
        if self.operand1 is None or self.operand2 is None or self.operator is None:
            return
        
        result = None

        # TODO: Add code to perform operation on operands based on the operator and print the result.

        

        # print(f'Result of {self.operand1} {self.operator} {self.operand2} = {result}')


def main(args=None):
    rclpy.init(args=args)
    operation_node = Operation()
    rclpy.spin(operation_node)
    operation_node.destroy_node()
    rclpy.shutdown()
