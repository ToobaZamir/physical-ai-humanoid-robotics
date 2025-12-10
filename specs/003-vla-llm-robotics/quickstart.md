# Quickstart: Vision-Language-Action (VLA)

**Feature Branch**: `003-vla-llm-robotics`  
**Date**: 2025-12-10  
**Spec**: specs/003-vla-llm-robotics/spec.md

## Overview

This quickstart guide provides the minimum steps to set up a basic Vision-Language-Action (VLA) environment, focusing on OpenAI Whisper for voice-to-text and a conceptual LLM integration for robot control.

## 1. Prerequisites (Assumes ROS 2 Humble/Iron on Ubuntu 22.04)

-   ROS 2 Humble/Iron installed (as per Module 1 setup guide).
-   Python 3.x with `pip` installed.
-   Access to OpenAI API (for Whisper and LLM, if not running local models).
-   A simulated robot environment (e.g., Gazebo or Isaac Sim from previous modules).

## 2. OpenAI Whisper Integration for Voice-to-Text

### 2.1 Install OpenAI Whisper Python Package

```bash
pip install openai-whisper
```

### 2.2 Create a ROS 2 Audio Node (Conceptual)

You'll need a ROS 2 node to capture audio from a microphone (real or simulated) and publish it.

*Example (Conceptual `audio_publisher.py`):*
```python
# import rclpy
# from rclpy.node import Node
# from audio_common_msgs.msg import AudioData
# import sounddevice as sd # Requires `pip install sounddevice`
# import numpy as np

# class AudioPublisher(Node):
#     def __init__(self):
#         super().__init__('audio_publisher')
#         self.publisher_ = self.create_publisher(AudioData, '/audio_input', 10)
#         self.samplerate = 16000 # Hz, standard for Whisper
#         self.channels = 1
#         self.blocksize = 1024 # frames
#         self.stream = sd.InputStream(samplerate=self.samplerate, channels=self.channels, callback=self.audio_callback, blocksize=self.blocksize)
#         self.stream.start()
#         self.get_logger().info('Audio Publisher Node started.')

#     def audio_callback(self, indata, frames, time, status):
#         if status:
#             self.get_logger().warn(f"Audio stream status: {status}")
#         audio_data_msg = AudioData()
#         audio_data_msg.data = indata.flatten().tolist() # Convert numpy array to list
#         audio_data_msg.header.stamp = self.get_clock().now().to_msg()
#         self.publisher_.publish(audio_data_msg)

# def main(args=None):
#     rclpy.init(args=args)
#     node = AudioPublisher()
#     rclpy.spin(node)
#     node.destroy_node()
#     rclpy.shutdown()

# if __name__ == '__main__':
#     main()
```

### 2.3 Create a ROS 2 Whisper Transcriber Node (Conceptual)

This node subscribes to audio, transcribes it, and publishes text.

*Example (Conceptual `whisper_transcriber.py`):*
```python
# import rclpy
# from rclpy.node import Node
# from audio_common_msgs.msg import AudioData
# from std_msgs.msg import String
# import whisper # Requires `pip install openai-whisper`
# import numpy as np

# class WhisperTranscriber(Node):
#     def __init__(self):
#         super().__init__('whisper_transcriber')
#         self.subscription = self.create_subscription(
#             AudioData,
#             '/audio_input',
#             self.audio_callback,
#             10)
#         self.publisher_ = self.create_publisher(String, '/whisper_transcription', 10)
#         self.model = whisper.load_model("base") # Load a Whisper model
#         self.audio_buffer = np.array([], dtype=np.float32)
#         self.get_logger().info('Whisper Transcriber Node started.')

#     def audio_callback(self, msg):
#         audio_np = np.array(msg.data, dtype=np.float32)
#         self.audio_buffer = np.concatenate((self.audio_buffer, audio_np))

#         # Process audio in chunks (simple example, more sophisticated VAD/chunking needed for real-time)
#         if len(self.audio_buffer) > self.model.samplerate * 3: # Process ~3 seconds of audio
#             result = self.model.transcribe(self.audio_buffer)
#             text = result["text"]
#             if text.strip(): # Only publish if text is not empty
#                 str_msg = String()
#                 str_msg.data = text
#                 self.publisher_.publish(str_msg)
#                 self.get_logger().info(f'Transcription: "{text}"')
#             self.audio_buffer = np.array([], dtype=np.float32) # Clear buffer

# def main(args=None):
#     rclpy.init(args=args)
#     node = WhisperTranscriber()
#     rclpy.spin(node)
#     node.destroy_node()
#     rclpy.shutdown()

# if __name__ == '__main__':
#     main()
```

## 3. Conceptual LLM Integration for Robot Control

1.  **Choose an LLM**: Decide whether to use a cloud-based API (e.g., OpenAI GPT-x) or a local LLM.
2.  **LLM Interface Node (Conceptual `llm_planner.py`)**:
    This node subscribes to transcribed text, queries the LLM with a prompt designed for robotics, and publishes a structured action plan.

    *Example (Conceptual `llm_planner.py`):*
    ```python
    # import rclpy
    # from rclpy.node import Node
    # from std_msgs.msg import String
    # # from openai import OpenAI # Requires `pip install openai`
    # # from vla_msgs.msg import ActionSequence # Custom message for action plan

    # class LLMPlanner(Node):
    #     def __init__(self):
    #         super().__init__('llm_planner')
    #         self.subscription = self.create_subscription(
    #             String,
    #             '/whisper_transcription',
    #             self.text_callback,
    #             10)
    #         self.action_publisher = self.create_publisher(String, '/llm_action_plan', 10) # Using String for simplicity
    #         # self.openai_client = OpenAI(api_key="YOUR_OPENAI_API_KEY")
    #         self.get_logger().info('LLM Planner Node started.')

    #     def text_callback(self, msg):
    #         user_command = msg.data
    #         self.get_logger().info(f'Received command: "{user_command}"')

    #         # Conceptual LLM query
    #         # response = self.openai_client.chat.completions.create(
    #         #     model="gpt-4",
    #         #     messages=[
    #         #         {"role": "system", "content": "You are a robot assistant. Translate user commands into a JSON array of ROS 2 actions. Actions can be NAVIGATE_TO_POSE (x, y, yaw), GRASP_OBJECT (object_name), or MOVE_JOINT (joint_name, angle)."},
    #         #         {"role": "user", "content": user_command}
    #         #     ]
    #         # )
    #         # action_json = response.choices[0].message.content
            
    #         # Placeholder response for demonstration
    #         if "move forward" in user_command.lower():
    #             action_json = '[{"action_type": "NAVIGATE_TO_POSE", "x": 1.0, "y": 0.0, "yaw": 0.0}]'
    #         elif "turn left" in user_command.lower():
    #             action_json = '[{"action_type": "NAVIGATE_TO_POSE", "x": 0.0, "y": 0.0, "yaw": 1.57}]'
    #         else:
    #             action_json = '[{"action_type": "UNKNOWN_COMMAND"}]'

    #         action_msg = String()
    #         action_msg.data = action_json
    #         self.action_publisher.publish(action_msg)
    #         self.get_logger().info(f'Published action plan: "{action_json}"')

    # def main(args=None):
    #     rclpy.init(args=args)
    #     node = LLMPlanner()
    #     rclpy.spin(node)
    #     node.destroy_node()
    #     rclpy.shutdown()

    # if __name__ == '__main__':
    #     main()
    ```

## 4. Conceptual Robot Action Executive

You'll need a ROS 2 node to subscribe to the LLM's action plan and execute the corresponding ROS 2 commands to your simulated robot.

*Example (Conceptual `action_executive.py`):*
```python
# import rclpy
# from rclpy.node import Node
# from std_msgs.msg import String
# from geometry_msgs.msg import Twist
# # from vla_msgs.msg import ActionSequence # Custom message for action plan
# import json

# class ActionExecutive(Node):
#     def __init__(self):
#         super().__init__('action_executive')
#         self.subscription = self.create_subscription(
#             String, # Assuming action plan is a JSON string
#             '/llm_action_plan',
#             self.action_plan_callback,
#             10)
#         self.cmd_vel_publisher = self.create_publisher(Twist, '/cmd_vel', 10) # For navigation
#         self.get_logger().info('Action Executive Node started.')

#     def action_plan_callback(self, msg):
#         action_plan_json = msg.data
#         self.get_logger().info(f'Received action plan: "{action_plan_json}"')
#         
#         try:
#             actions = json.loads(action_plan_json)
#             for action in actions:
#                 action_type = action.get("action_type")
#                 if action_type == "NAVIGATE_TO_POSE":
#                     twist_msg = Twist()
#                     twist_msg.linear.x = action.get("x", 0.0)
#                     twist_msg.linear.y = action.get("y", 0.0)
#                     twist_msg.angular.z = action.get("yaw", 0.0)
#                     self.cmd_vel_publisher.publish(twist_msg)
#                     self.get_logger().info(f"Executing NAVIGATE_TO_POSE: {action}")
#                     # In a real system, this would involve sending a Nav2 goal
#                 elif action_type == "GRASP_OBJECT":
#                     self.get_logger().info(f"Executing GRASP_OBJECT: {action.get('object_name')}")
#                     # In a real system, this would involve sending a MoveIt command
#                 else:
#                     self.get_logger().warn(f"Unknown action type: {action_type}")
#         except json.JSONDecodeError as e:
#             self.get_logger().error(f"Failed to parse action plan JSON: {e}")
#         except Exception as e:
#             self.get_logger().error(f"Error executing action plan: {e}")


# def main(args=None):
#     rclpy.init(args=args)
#     node = ActionExecutive()
#     rclpy.spin(node)
#     node.destroy_node()
#     rclpy.shutdown()

# if __name__ == '__main__':
#     main()
```
This quickstart provides a foundational understanding. Further steps would involve detailed multi-modal sensor integration, robust LLM prompting, and comprehensive Capstone Project development.
