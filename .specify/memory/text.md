✅ /sp.constitution (Short Version)

Project: Physical AI & Humanoid Robotics Book + RAG Chatbot

Core Principles:

Accurate robotics, ROS 2, Gazebo, Isaac Sim, Unity, VLA concepts

Clear, modular learning per course module

Reproducible instructions and workflows

Spec-driven structure (specify → plan → task → implement)

No hallucination; follow official docs only

Key Standards:

Citations: official docs for ROS, Isaac, Jetson, Unitree, OpenAI

Code: Python & configs must run

Architecture: Digital Twin → Edge Kit → Robot Deployment

Embedded RAG chatbot must follow OpenAI Agents + FastAPI + Neon + Qdrant

Constraints:

Docusaurus v3, MDX/Markdown, GitHub Pages deploy

4 modules, 4–6 chapters each

Must implement simulations, ROS 2 pipelines, Isaac workflows

Exclude unrelated AI ethics, C++ robotics, industrial robot certs

Success Criteria:

Book and RAG chatbot fully functional

Users can complete modules without confusion

Simulations run as documented

Chatbot answers only from book content

Deploys on GitHub Pages successfully

Capstone: voice command → VLA → ROS 2 → simulated humanoid completes tasks




#/sp.specify

Audience: Students new to Physical AI & Humanoid Robotics

Focus: ROS 2 fundamentals for humanoid control

Chapters:

Intro to ROS 2 – architecture & middleware

Nodes, Topics & Services – Python implementation

Python Agents → ROS Controllers via rclpy

URDF – Humanoid robot modeling

Success:

Create/run ROS 2 nodes & topics

Python agents control simple robot actions

Load basic URDF models in Gazebo

Constraints:

Python only, Ubuntu 22.04, ROS 2 Humble/Iron

Use official ROS 2 & URDF docs

Exclude:

C++ programming, advanced ROS debugging

Test:

Run nodes/topics, load URDF in Gazebo, verify actions