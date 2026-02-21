# Autonomous Robot System

An intelligent autonomous robot simulation system designed for environment mapping, path planning, and autonomous navigation.

This project demonstrates the integration of robotics control, mapping algorithms, planning logic, logging systems, and environment simulation into a modular and structured architecture.

---

## Project Overview

The Autonomous Robot System simulates a robot capable of:

- Navigating within an environment
- Mapping surroundings
- Planning optimal paths
- Logging operational data
- Executing movement decisions autonomously

The architecture is modular, separating environment modeling, robot logic, planning algorithms, utilities, and logging functionality.

---

## System Architecture

Environment Simulation  
→ Mapping Module  
→ Path Planning  
→ Robot Control Logic  
→ Execution & Logging  

---

## Project Structure

```
autonomous-robot-system/
│
├── main.py               # Entry point of the system
├── robot.py              # Robot behavior & movement logic
├── planner.py            # Path planning algorithms
├── mapping.py            # Environment mapping logic
├── environment.py        # Environment simulation setup
├── utils.py              # Utility helper functions
├── logger.py             # Logging system
├── robot_data_log.csv    # Robot execution log data
├── __pycache__/          # Python cache files

---

## Core Modules

### main.py
- Orchestrates the full system
- Initializes environment and robot
- Executes navigation loop

### robot.py
- Defines robot state
- Handles movement updates
- Interacts with planner and mapping modules

### planner.py
- Implements path planning logic
- Determines optimal movement decisions

### mapping.py
- Builds internal representation of the environment
- Updates map based on robot movement

### environment.py
- Simulates environment constraints
- Defines obstacles and boundaries

### logger.py
- Tracks robot activity
- Logs execution data to CSV

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/autonomous-robot-system.git
cd autonomous-robot-system
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## Running the System

```bash
python main.py
```

The system will simulate robot movement and generate log outputs in:

```
robot_data_log.csv
```

---

## Key Features

- Autonomous path planning
- Environment mapping
- Modular robot control
- Execution logging system
- Clean, extensible architecture

---

## Learning Outcomes

This project demonstrates:

- Robotics system architecture design
- Modular software engineering
- Path planning fundamentals
- Simulation-based robotics testing
- Logging & data collection systems

---

## Future Improvements

- Implement advanced path planning (A*, RRT)
- Add SLAM integration
- Introduce real-time visualization
- Reinforcement learning-based navigation
- Multi-robot coordination

---

## Author

Lucky Panu
Robotics | Autonomous Systems | AI Engineering
