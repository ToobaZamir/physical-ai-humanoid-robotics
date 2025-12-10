<!--
Sync Impact Report:
Version change: None (initial creation) -> 1.0.0
Modified principles: All (initial population)
Added sections: Key Standards, Constraints, Success Criteria
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .specify/templates/adr-template.md: ⚠ pending
  - .specify/templates/agent-file-template.md: ⚠ pending
  - .specify/templates/checklist-template.md: ⚠ pending
  - .specify/templates/phr-template.prompt.md: ⚠ pending
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
Follow-up TODOs: None
-->
# Physical AI & Humanoid Robotics Book + RAG Chatbot Constitution

## Core Principles

### I. Accurate Robotics Concepts
Focus on ROS 2, Gazebo, Isaac Sim, Unity, VLA concepts.

### II. Clear, Modular Learning
Content organized per course module to facilitate clear and progressive learning.

### III. Reproducible Instructions and Workflows
All instructions, code, and configurations must be fully reproducible by users.

### IV. Spec-Driven Development
The project development must strictly follow the specify → plan → task → implement methodology.

### V. No Hallucination
All content, especially for the RAG chatbot, must strictly adhere to and only extract information from official documentation and the book content itself.

## Key Standards

### I. Citations
All technical claims and code examples must be explicitly cited, referencing official documentation for ROS, Isaac, Jetson, Unitree, and OpenAI.

### II. Code Quality
All Python code and configuration files provided must be functional, runnable, and tested.

### III. Architecture Pattern
The architectural implementation must adhere to a "Digital Twin → Edge Kit → Robot Deployment" paradigm.

### IV. Embedded RAG Chatbot Stack
The embedded RAG chatbot must be built using OpenAI Agents, FastAPI, Neon, and Qdrant.

## Constraints

### I. Platform and Deployment
The book will be built with Docusaurus v3, using MDX/Markdown, and deployed via GitHub Pages.

### II. Content Structure
The book must consist of exactly 4 modules, each containing 4–6 chapters.

### III. Mandatory Implementations
The book content and associated code must include practical implementations of simulations, ROS 2 pipelines, and Isaac workflows.

### IV. Exclusions
Topics explicitly excluded from the scope are unrelated AI ethics discussions, C++ robotics, and industrial robot certifications.

## Success Criteria

### I. Functional Deliverables
Both the Physical AI & Humanoid Robotics Book and the accompanying RAG chatbot must be fully functional upon completion.

### II. User Experience
Users must be able to complete all modules without confusion, demonstrating clear understanding and application of concepts.

### III. Simulation Fidelity
All documented simulations must run successfully and as expected, reflecting the instructional content accurately.

### IV. Chatbot Accuracy
The RAG chatbot must exclusively answer questions based on the content of the book, preventing any external information or hallucination.

### V. Deployment Success
The entire project must successfully deploy and be accessible via GitHub Pages.

### VI. Capstone Functionality
The capstone project must demonstrate a functional pipeline: voice command → VLA → ROS 2 → simulated humanoid completing tasks.

## Governance
This constitution supersedes all other project practices. Any amendments require formal documentation, approval, and a clear migration plan. All Pull Requests (PRs) and code reviews must verify compliance with these principles, standards, constraints, and success criteria. Complexity must always be justified.

**Version**: 1.0.0 | **Ratified**: 2025-12-10 | **Last Amended**: 2025-12-10