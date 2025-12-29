import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64
from std_msgs.msg import String

class Operation(Node):
    def __init__(self):
        super().__init__('operation_node')
        self.sub1 = self.create_subscription(Int64, 'operand1', self.operand1_callback, 10)
        self.sub2 = self.create_subscription(Int64, 'operand2', self.operand2_callback, 10)
        self.op_sub = self.create_subscription(String, 'operator', self.operator_callback, 10)

        self.create_timer(0.01, self.compute)
        self.operand1 = None
        self.operand2 = None
        self.operator = None

    def operand1_callback(self, msg):
        self.operand1 = msg.data

    def operand2_callback(self, msg):
        self.operand2 = msg.data

    def operator_callback(self, msg):
        self.operator = msg.data

    def compute(self):
        if self.operand1 is not None and self.operand2 is not None and self.operator is not None:
            result = None
            if self.operator == '+':
                result = self.operand1 + self.operand2
            elif self.operator == '-':
                result = self.operand1 - self.operand2
            elif self.operator == '*':
                result = self.operand1 * self.operand2
            elif self.operator == '/':
                if self.operand2 != 0:
                    result = self.operand1 / self.operand2
                else:
                    self.get_logger().info('Error: Division by zero')
                    return
            else:
                self.get_logger().info(f'Error: Unknown operator {self.operator}')
                return

            print(f'Result of {self.operand1} {self.operator} {self.operand2} = {result}')


def main(args=None):
    rclpy.init(args=args)
    operation_node = Operation()
    rclpy.spin(operation_node)
    operation_node.destroy_node()
    rclpy.shutdown()