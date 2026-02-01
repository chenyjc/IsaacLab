import numpy as np
from gr00t.policy.server_client import PolicyClient

# 1. 连接策略服务器 (如果在同一台机器，host 可设为 "localhost")
policy = PolicyClient(host="localhost", port=5555)

# 2. 检查连接状态
if not policy.ping():
    raise RuntimeError("无法连接到 GR00T 策略服务器！")

# 3. 定义任务观测值 (需符合 GR00T-flavored LeRobot v2 格式)
# 这里假设您已经从 Isaac Lab 获取了当前图像和状态
obs = {
    "video": current_camera_frame,  # 图像模态 [8, 9]
    "state": robot_joint_states,    # 状态模态 [9]
    "language": "请把桌上的零件放到旁边的盒子里" # 语言指令 [8, 9]
}

# 4. 获取推理动作
# GR00T N1.6 会返回状态相对动作块 (state-relative action chunks) [10]
action, info = policy.get_action(obs)

# 5. 在仿真环境中执行动作
env.step(action) 