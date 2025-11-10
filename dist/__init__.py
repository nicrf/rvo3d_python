"""
RVO3D - Python bindings for RVO2-3D (Reciprocal Velocity Obstacles in 3D)

This module provides Python bindings for the RVO2-3D library,
which implements 3D collision avoidance for multi-agent simulation.

Created by: nicrf
With assistance from: Claude AI (Anthropic)
Date: 2024-11-09

Usage:
    from rvo3d import RVOSimulator, Vector3

    # Create simulator
    sim = RVOSimulator(timeStep=0.25, neighborDist=15.0, maxNeighbors=10,
                       timeHorizon=10.0, radius=2.0, maxSpeed=2.0)

    # Add agents
    agent1 = sim.addAgent(Vector3(0, 0, 0))
    agent2 = sim.addAgent(Vector3(10, 0, 10))

    # Set preferred velocities
    sim.setAgentPrefVelocity(agent1, Vector3(1, 0, 1))
    sim.setAgentPrefVelocity(agent2, Vector3(-1, 0, -1))

    # Run simulation
    for _ in range(100):
        sim.doStep()
        pos1 = sim.getAgentPosition(agent1)
        print(f"Agent 1 at ({pos1.x()}, {pos1.y()}, {pos1.z()})")
"""

from typing import Tuple, Optional, List
import sys

# Try to import the compiled module
try:
    # Try Python 3.7
    from .rvo3d import *
except ImportError:
    try:
        import rvo3d as rvo3d_module
        # Export all names from the C++ module
        Vector3 = rvo3d_module.Vector3
        RVOSimulator = rvo3d_module.RVOSimulator
        RVO3D_ERROR = rvo3d_module.RVO3D_ERROR
        __version__ = rvo3d_module.__version__
        __author__ = rvo3d_module.__author__
    except ImportError as e:
        raise ImportError(
            f"Failed to import rvo3d module. "
            f"Make sure the .pyd file is compiled and in the correct location. "
            f"Error: {e}"
        )

# ============================================================================
# Helper Functions
# ============================================================================

def create_simulator(time_step: float = 0.25,
                    neighbor_dist: float = 15.0,
                    max_neighbors: int = 10,
                    time_horizon: float = 10.0,
                    radius: float = 2.0,
                    max_speed: float = 2.0,
                    velocity: Optional[Tuple[float, float, float]] = None) -> RVOSimulator:
    """
    Create a new RVOSimulator with default parameters.

    Args:
        time_step: Time step of the simulation (default: 0.25)
        neighbor_dist: Maximum distance to consider other agents (default: 15.0)
        max_neighbors: Maximum number of neighbors to consider (default: 10)
        time_horizon: Time horizon for collision avoidance (default: 10.0)
        radius: Default agent radius (default: 2.0)
        max_speed: Default agent max speed (default: 2.0)
        velocity: Default initial velocity as (x, y, z) tuple (default: (0,0,0))

    Returns:
        RVOSimulator: New simulator instance
    """
    if velocity is None:
        vel = Vector3(0, 0, 0)
    else:
        vel = Vector3(velocity[0], velocity[1], velocity[2])

    return RVOSimulator(time_step, neighbor_dist, max_neighbors,
                       time_horizon, radius, max_speed, vel)


def add_agent(simulator: RVOSimulator,
             position: Tuple[float, float, float],
             neighbor_dist: Optional[float] = None,
             max_neighbors: Optional[int] = None,
             time_horizon: Optional[float] = None,
             radius: Optional[float] = None,
             max_speed: Optional[float] = None,
             velocity: Optional[Tuple[float, float, float]] = None) -> int:
    """
    Add an agent to the simulator.

    Args:
        simulator: The RVOSimulator instance
        position: Agent position as (x, y, z) tuple
        neighbor_dist: Maximum distance to consider other agents (optional)
        max_neighbors: Maximum number of neighbors to consider (optional)
        time_horizon: Time horizon for collision avoidance (optional)
        radius: Agent radius (optional)
        max_speed: Agent max speed (optional)
        velocity: Initial velocity as (x, y, z) tuple (optional)

    Returns:
        int: Agent ID
    """
    pos = Vector3(position[0], position[1], position[2])

    if neighbor_dist is None:
        # Use default parameters
        return simulator.addAgent(pos)
    else:
        # Use custom parameters
        vel = Vector3(0, 0, 0) if velocity is None else Vector3(velocity[0], velocity[1], velocity[2])
        return simulator.addAgent(pos, neighbor_dist, max_neighbors,
                                 time_horizon, radius, max_speed, vel)


def set_agent_pref_velocity(simulator: RVOSimulator,
                            agent_id: int,
                            velocity: Tuple[float, float, float]):
    """
    Set the preferred velocity for an agent.

    Args:
        simulator: The RVOSimulator instance
        agent_id: Agent ID
        velocity: Preferred velocity as (x, y, z) tuple
    """
    vel = Vector3(velocity[0], velocity[1], velocity[2])
    simulator.setAgentPrefVelocity(agent_id, vel)


def get_agent_position(simulator: RVOSimulator,
                      agent_id: int) -> Tuple[float, float, float]:
    """
    Get the position of an agent.

    Args:
        simulator: The RVOSimulator instance
        agent_id: Agent ID

    Returns:
        Tuple[float, float, float]: Agent position as (x, y, z)
    """
    pos = simulator.getAgentPosition(agent_id)
    return (pos.x(), pos.y(), pos.z())


def get_agent_velocity(simulator: RVOSimulator,
                      agent_id: int) -> Tuple[float, float, float]:
    """
    Get the velocity of an agent.

    Args:
        simulator: The RVOSimulator instance
        agent_id: Agent ID

    Returns:
        Tuple[float, float, float]: Agent velocity as (x, y, z)
    """
    vel = simulator.getAgentVelocity(agent_id)
    return (vel.x(), vel.y(), vel.z())


def set_agent_position(simulator: RVOSimulator,
                      agent_id: int,
                      position: Tuple[float, float, float]):
    """
    Set the position of an agent.

    Args:
        simulator: The RVOSimulator instance
        agent_id: Agent ID
        position: New position as (x, y, z) tuple
    """
    pos = Vector3(position[0], position[1], position[2])
    simulator.setAgentPosition(agent_id, pos)


def create_default_agent_params(neighbor_dist: float = 15.0,
                                max_neighbors: int = 10,
                                time_horizon: float = 10.0,
                                radius: float = 2.0,
                                max_speed: float = 2.0) -> dict:
    """
    Create a dictionary with default agent parameters.

    Returns:
        dict: Agent parameters
    """
    return {
        "neighbor_dist": neighbor_dist,
        "max_neighbors": max_neighbors,
        "time_horizon": time_horizon,
        "radius": radius,
        "max_speed": max_speed
    }


# ============================================================================
# Exports
# ============================================================================

__all__ = [
    # Classes from C++ module
    'RVOSimulator',
    'Vector3',
    'RVO3D_ERROR',

    # Helper functions
    'create_simulator',
    'add_agent',
    'set_agent_pref_velocity',
    'get_agent_position',
    'get_agent_velocity',
    'set_agent_position',
    'create_default_agent_params',
]
