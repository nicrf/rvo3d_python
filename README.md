# RVO3D Python Bindings

Python bindings for **RVO2-3D** (Reciprocal Velocity Obstacles in 3D) - A library for 3D multi-agent collision avoidance.

**Created by:** nicrf
**With assistance from:** Claude AI (Anthropic)
**Date:** 2024-11-09

## Features

- ✅ Full 3D collision avoidance
- ✅ Multi-agent simulation
- ✅ Customizable agent parameters
- ✅ Python 3.7+ support
- ✅ Compiled with MSVC for Windows
- ✅ Easy-to-use Python API

## Installation

### Option 1: Use Pre-compiled Module

1. Copy the `dist/` folder to your project
2. Import and use:

```python
from rvo3d import RVOSimulator, Vector3

sim = RVOSimulator(0.25, 15.0, 10, 10.0, 2.0, 2.0)
agent = sim.addAgent(Vector3(0, 0, 0))
```

### Option 2: Build from Source

**Requirements:**
- Visual Studio 2017+ with C++ tools
- Python 3.7
- Git (to clone RVO2-3D source)

**Steps:**

1. Clone RVO2-3D source (already done if you have RVO2-3D-src folder)

2. Run the build script:
```batch
build_msvc.bat
```

3. The compiled module will be in `dist/`

## Quick Start

### Basic Example

```python
from rvo3d import create_simulator, add_agent, set_agent_pref_velocity
from rvo3d import get_agent_position, get_agent_velocity

# Create simulator
sim = create_simulator(
    time_step=0.25,
    neighbor_dist=15.0,
    max_neighbors=10,
    time_horizon=10.0,
    radius=2.0,
    max_speed=2.0
)

# Add two agents
agent1 = add_agent(sim, (0, 0, 0))
agent2 = add_agent(sim, (10, 0, 10))

# Set preferred velocities
set_agent_pref_velocity(sim, agent1, (1, 0, 1))
set_agent_pref_velocity(sim, agent2, (-1, 0, -1))

# Run simulation
for _ in range(100):
    sim.doStep()

    pos1 = get_agent_position(sim, agent1)
    pos2 = get_agent_position(sim, agent2)

    print(f"Agent 1: {pos1}")
    print(f"Agent 2: {pos2}")
```

### Using C++ API Directly

```python
from rvo3d import RVOSimulator, Vector3

# Create simulator
sim = RVOSimulator(0.25, 15.0, 10, 10.0, 2.0, 2.0)

# Add agent using Vector3
agent = sim.addAgent(Vector3(5, 0, 5))

# Set velocity
sim.setAgentPrefVelocity(agent, Vector3(1, 0, 1))

# Get position
pos = sim.getAgentPosition(agent)
print(f"Position: ({pos.x()}, {pos.y()}, {pos.z()})")

# Simulation step
sim.doStep()
```

## API Reference

### Helper Functions

#### `create_simulator()`
Create a new simulator with default parameters.

**Parameters:**
- `time_step` (float): Time step of simulation (default: 0.25)
- `neighbor_dist` (float): Max distance to consider neighbors (default: 15.0)
- `max_neighbors` (int): Max number of neighbors (default: 10)
- `time_horizon` (float): Time horizon for collision avoidance (default: 10.0)
- `radius` (float): Default agent radius (default: 2.0)
- `max_speed` (float): Default max speed (default: 2.0)
- `velocity` (tuple): Default initial velocity (x, y, z) (default: (0,0,0))

**Returns:** `RVOSimulator`

#### `add_agent(sim, position, **params)`
Add an agent to the simulator.

**Parameters:**
- `sim` (RVOSimulator): Simulator instance
- `position` (tuple): Agent position (x, y, z)
- `neighbor_dist` (float, optional): Override neighbor distance
- `max_neighbors` (int, optional): Override max neighbors
- `time_horizon` (float, optional): Override time horizon
- `radius` (float, optional): Override radius
- `max_speed` (float, optional): Override max speed
- `velocity` (tuple, optional): Initial velocity (x, y, z)

**Returns:** `int` - Agent ID

#### `set_agent_pref_velocity(sim, agent_id, velocity)`
Set the preferred velocity for an agent.

**Parameters:**
- `sim` (RVOSimulator): Simulator instance
- `agent_id` (int): Agent ID
- `velocity` (tuple): Preferred velocity (x, y, z)

#### `get_agent_position(sim, agent_id)`
Get agent position as tuple.

**Returns:** `(float, float, float)` - Position (x, y, z)

#### `get_agent_velocity(sim, agent_id)`
Get agent velocity as tuple.

**Returns:** `(float, float, float)` - Velocity (x, y, z)

### Core Classes

#### `RVOSimulator`

**Constructor:**
```python
sim = RVOSimulator()
sim = RVOSimulator(timeStep, neighborDist, maxNeighbors,
                   timeHorizon, radius, maxSpeed, velocity)
```

**Methods:**

**Agent Management:**
- `addAgent(position)` - Add agent with defaults
- `addAgent(position, neighborDist, maxNeighbors, timeHorizon, radius, maxSpeed, velocity)` - Add with custom params
- `removeAgent(agentNo)` - Remove agent
- `getNumAgents()` - Get agent count

**Simulation:**
- `doStep()` - Perform one simulation step
- `getTimeStep()` - Get time step
- `setTimeStep(timeStep)` - Set time step
- `getGlobalTime()` - Get global time

**Agent Getters:**
- `getAgentPosition(agentNo)` - Returns `Vector3`
- `getAgentVelocity(agentNo)` - Returns `Vector3`
- `getAgentPrefVelocity(agentNo)` - Returns `Vector3`
- `getAgentRadius(agentNo)` - Returns `float`
- `getAgentMaxSpeed(agentNo)` - Returns `float`
- `getAgentNeighborDist(agentNo)` - Returns `float`
- `getAgentMaxNeighbors(agentNo)` - Returns `int`
- `getAgentTimeHorizon(agentNo)` - Returns `float`
- `getAgentNumAgentNeighbors(agentNo)` - Returns `int`
- `getAgentAgentNeighbor(agentNo, neighborNo)` - Returns `int`

**Agent Setters:**
- `setAgentPosition(agentNo, position)` - Set position (`Vector3`)
- `setAgentVelocity(agentNo, velocity)` - Set velocity (`Vector3`)
- `setAgentPrefVelocity(agentNo, velocity)` - Set preferred velocity (`Vector3`)
- `setAgentRadius(agentNo, radius)` - Set radius
- `setAgentMaxSpeed(agentNo, maxSpeed)` - Set max speed
- `setAgentNeighborDist(agentNo, neighborDist)` - Set neighbor distance
- `setAgentMaxNeighbors(agentNo, maxNeighbors)` - Set max neighbors
- `setAgentTimeHorizon(agentNo, timeHorizon)` - Set time horizon
- `setAgentDefaults(neighborDist, maxNeighbors, timeHorizon, radius, maxSpeed, velocity)` - Set defaults

#### `Vector3`

**Constructor:**
```python
v = Vector3()           # Zero vector
v = Vector3(x, y, z)    # From coordinates
v = Vector3(other)      # Copy
```

**Methods:**
- `x()` - Get x coordinate
- `y()` - Get y coordinate
- `z()` - Get z coordinate

## Examples

See `example.py` for complete working examples:

1. **Basic Simulation** - Two agents avoiding collision
2. **Multiple Agents** - 8 agents in a circle
3. **Flying Agents** - 3D movement with Y axis
4. **Custom Parameters** - Different agent sizes and speeds

Run examples:
```bash
cd dist
python example.py
```

## Parameters Guide

### Agent Parameters

- **radius**: Collision radius of the agent (meters)
- **maxSpeed**: Maximum speed the agent can move (meters/second)
- **neighborDist**: Maximum distance to consider other agents (meters)
- **maxNeighbors**: Maximum number of neighbors to consider
- **timeHorizon**: Time to look ahead for collisions (seconds)
  - Larger = earlier response, less freedom
  - Smaller = later response, more freedom

### Simulation Parameters

- **timeStep**: Time between simulation steps (seconds)
  - Typical values: 0.1 - 0.5
  - Smaller = more accurate, slower
  - Larger = faster, less accurate

## Performance

- Typical performance: 100+ agents at 60 FPS
- Complexity: O(n log n) where n = number of agents
- Memory usage: ~1KB per agent

## Comparison: RVO2 vs RVO2-3D

| Feature | RVO2 (2D) | RVO2-3D (3D) |
|---------|-----------|--------------|
| Dimensions | 2D (X, Z) | 3D (X, Y, Z) |
| Use cases | Ground movement | Flying, swimming, drones |
| Performance | Faster | Slightly slower |
| Complexity | Simpler | More complex |

## Troubleshooting

### Module not found

Make sure the `.pyd` file is in the same directory as `__init__.py` or in your Python path.

```python
import sys
sys.path.append('path/to/dist')
import rvo3d
```

### Compilation errors

- Ensure Visual Studio C++ tools are installed
- Check that Python 3.7 is in PATH
- Verify RVO2-3D source is in `../RVO2-3D-src/`

### Linking errors

The build script compiles RVO2-3D sources automatically. If you get linking errors, try:
1. Delete `obj/` folder
2. Run `build_msvc.bat` again

## Credits

**Original Library:**
- [RVO2-3D](https://github.com/snape/RVO2-3D) - University of North Carolina at Chapel Hill
- Authors: Jur van den Berg, Stephen J. Guy, Jamie Snape, Ming C. Lin, Dinesh Manocha

**Python Bindings:**
- Created by: nicrf
- With assistance from: Claude AI (Anthropic)
- Using: PyBind11 v2.13.6

## License

Apache License 2.0 (same as RVO2-3D library)

## Support

For issues with:
- **RVO2-3D library**: See https://github.com/snape/RVO2-3D
- **Python bindings**: Contact nicrf

## Version History

**1.0.0** (2024-11-09)
- Initial release
- Full API bindings for RVO2-3D
- Python 3.7 support
- Helper functions for easy use
- Complete examples

---

**Built for 3D multi-agent simulation and collision avoidance**
