# SPDX-FileCopyrightText: 2026 Ren Watanabe
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point # 通信の型（x, y, zの3次元座標）
from pynput import mouse            # マウス操作・座標取得のためのライブラリ

rclpy.init()                        # rclpyの初期化（最初に1回）
node = Node("mouse_publisher")      # ノード作成
pub = node.create_publisher(Point, "mouse_position", 10)  # パブリッシャ作成
mouse_controller = mouse.Controller()  # マウス位置を取得するオブジェクト


def cb():                           # タイマーで定期的に呼ばれるコールバック関数
    x, y = mouse_controller.position  # 現在のマウス座標(x, y)を取得
    msg = Point()                   # メッセージのオブジェクト
    msg.x = float(x)                # X座標をfloat型にして格納
    msg.y = float(y)                # Y座標をfloat型にして格納
    msg.z = 0.0                     # 画面上は2次元なのでZ座標は0.0
    pub.publish(msg)                # メッセージ送信（パブリッシュ）


def main():
    node.create_timer(0.1, cb)      # 0.1秒ごとにcbを呼ぶタイマー（元の0.5秒でも可）
    rclpy.spin(node)                # 実行（無限ループ）
