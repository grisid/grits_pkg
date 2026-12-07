#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        self.even_pub = self.create_publisher(Int32, 'even_numbers', 10)
        self.overflow_pub = self.create_publisher(Int32, 'overflow', 10)
        self.counter = 0
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info('Узел even_pub запущен (10 Гц)')

    def timer_callback(self):
        if self.counter >= 100:
            overflow_msg = Int32()
            overflow_msg.data = self.counter
            self.overflow_pub.publish(overflow_msg)
            self.get_logger().info(f'Переполнение! Отправлено в overflow: {self.counter}')
            self.counter = 0

        msg = Int32()
        msg.data = self.counter
        self.even_pub.publish(msg)
        self.counter += 2


def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
