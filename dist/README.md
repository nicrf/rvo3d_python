# RVO3D - Python Bindings Distribution Package

Python bindings for RVO2-3D (Reciprocal Velocity Obstacles in 3D)

## Installation

1. Make sure you have Python 3.7 installed
2. Copy this entire folder to your project
3. Import and use:

```python
from rvo3d import RVOSimulator, Vector3
```

## Quick Test

```bash
python example.py
```

## Quick Start

```python
from rvo3d import create_simulator, add_agent, set_agent_pref_velocity

# Create simulator
sim = create_simulator(time_step=0.25, radius=2.0, max_speed=2.0)

# Add agents
agent1 = add_agent(sim, (0, 0, 0))
agent2 = add_agent(sim, (10, 0, 10))

# Set velocities
set_agent_pref_velocity(sim, agent1, (1, 0, 1))
set_agent_pref_velocity(sim, agent2, (-1, 0, -1))

# Run simulation
for _ in range(100):
    sim.doStep()
```

## Files

- `rvo3d.cp37-win_amd64.pyd` - Compiled module (after build)
- `__init__.py` - Python wrapper with helper functions
- `example.py` - Usage examples
- `README.md` - This file

## Getting the .pyd file

The `.pyd` file needs to be compiled. To compile:

1. Go to parent directory
2. Run `compile.bat` (automatically finds Visual Studio)
   OR
3. Open "Developer Command Prompt for VS"
4. Run `build_msvc.bat`

The compiled `.pyd` will be copied to this dist/ folder automatically.

## Requirements

- Python 3.7
- No external Python dependencies

## Documentation

See parent folder README.md for complete API documentation.

## Support

Created by: nicrf with assistance from Claude AI (Anthropic)
Based on: RVO2-3D library by UNC Chapel Hill

---

**3D Collision Avoidance for Multi-Agent Simulation**
