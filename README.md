# Quad-copter Drone Simulation

## Recommended Platform
- ROS 2 Jazzy on Ubuntu 24.04
- Gazebo Harmonic

## Getting Started 
Clone the repository in the src folder of your ros2 workspace

```bash
git clone https://github.com/AbhoySB-03/ros2_shared_workspace.git -b intern_jazzy .
```
Build the packages and source your ros2 workspace
```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

## Working with the simulation
Launching the simulation (make sure the workspace is sourced before launching)
```bash
ros2 launch quadcopter_simulation sim.launch.py 
```
CLI to publish rotor speed commands
```bash
ros2 topic pub /x500/command/motor_speed actuator_msgs/msg/Actuators "velocity: [800, 800, 800, 800]"
```
The above command sets all the rotor speeds to 800 rads/s

## Adding python executables
Create any file <script_file_name>.py in the _scripts_ folder. Modify the _CMakeList.txt_ file and add the same file name under the section as showm below
```
install(
  PROGRAMS 
  scripts/<script_file_name>.py
  DESTINATION lib/${PROJECT_NAME}
)
```
Then build the package.

## Running the executables
```bash
ros2 run quadcopter_simulation <script_file_name>.py
```
