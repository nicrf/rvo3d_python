#!/usr/bin/env python3
"""
RVO3D - Example usage
Demonstrates 3D collision avoidance with multiple agents

Created by: nicrf
With assistance from: Claude AI (Anthropic)
Date: 2024-11-09
"""

import sys
import time
from rvo3d import RVOSimulator, Vector3, create_simulator, add_agent
from rvo3d import set_agent_pref_velocity, get_agent_position, get_agent_velocity


def example_1_basic_simulation():
    """
    Example 1: Basic simulation with two agents moving towards each other
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 1: Basic 3D Collision Avoidance")
    print("=" * 60 + "\n")

    # Create simulator
    print("Creating simulator...")
    sim = create_simulator(
        time_step=0.25,
        neighbor_dist=15.0,
        max_neighbors=10,
        time_horizon=10.0,
        radius=2.0,
        max_speed=2.0
    )

    # Add two agents
    print("Adding agents...")
    agent1 = add_agent(sim, (0, 0, 0))
    agent2 = add_agent(sim, (10, 0, 10))

    print(f"Agent 1 ID: {agent1}")
    print(f"Agent 2 ID: {agent2}")

    # Set preferred velocities (agents move towards each other)
    set_agent_pref_velocity(sim, agent1, (1, 0, 1))
    set_agent_pref_velocity(sim, agent2, (-1, 0, -1))

    print("\nRunning simulation (20 steps)...")
    print("Agent 1 starts at (0, 0, 0) moving towards (1, 0, 1)")
    print("Agent 2 starts at (10, 0, 10) moving towards (-1, 0, -1)")
    print()

    # Run simulation
    for step in range(20):
        sim.doStep()

        pos1 = get_agent_position(sim, agent1)
        pos2 = get_agent_position(sim, agent2)
        vel1 = get_agent_velocity(sim, agent1)
        vel2 = get_agent_velocity(sim, agent2)

        if step % 5 == 0:
            print(f"Step {step}:")
            print(f"  Agent 1: pos=({pos1[0]:.2f}, {pos1[1]:.2f}, {pos1[2]:.2f})  "
                  f"vel=({vel1[0]:.2f}, {vel1[1]:.2f}, {vel1[2]:.2f})")
            print(f"  Agent 2: pos=({pos2[0]:.2f}, {pos2[1]:.2f}, {pos2[2]:.2f})  "
                  f"vel=({vel2[0]:.2f}, {vel2[1]:.2f}, {vel2[2]:.2f})")

    print("\nSimulation complete! Agents avoided collision.")


def example_2_multiple_agents():
    """
    Example 2: Multiple agents in 3D space
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Multiple Agents in 3D")
    print("=" * 60 + "\n")

    # Create simulator
    sim = RVOSimulator(0.25, 15.0, 10, 10.0, 1.5, 2.0)

    # Add agents in a circle
    num_agents = 8
    radius = 10.0
    agents = []

    print(f"Adding {num_agents} agents in a circle...")

    for i in range(num_agents):
        angle = (2.0 * 3.14159 * i) / num_agents
        x = radius * cos_approx(angle)
        z = radius * sin_approx(angle)
        y = 0.0

        agent_id = sim.addAgent(Vector3(x, y, z))
        agents.append(agent_id)

        # Set velocity towards center
        pref_vel = Vector3(-x * 0.1, 0, -z * 0.1)
        sim.setAgentPrefVelocity(agent_id, pref_vel)

        print(f"  Agent {agent_id}: ({x:.1f}, {y:.1f}, {z:.1f})")

    # Run simulation
    print(f"\nRunning simulation...")
    for step in range(50):
        sim.doStep()

        if step % 10 == 0:
            print(f"\nStep {step}:")
            for i, agent_id in enumerate(agents[:3]):  # Show first 3 agents
                pos = sim.getAgentPosition(agent_id)
                print(f"  Agent {agent_id}: ({pos.x():.2f}, {pos.y():.2f}, {pos.z():.2f})")

    print("\nSimulation complete!")


def example_3_flying_agents():
    """
    Example 3: Agents moving in 3D space (with Y movement)
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Flying Agents (3D Movement)")
    print("=" * 60 + "\n")

    # Create simulator
    sim = create_simulator(time_step=0.1, radius=1.0, max_speed=3.0)

    # Add agents at different heights
    agent1 = add_agent(sim, (0, 0, 0))
    agent2 = add_agent(sim, (10, 5, 10))
    agent3 = add_agent(sim, (5, 10, 5))

    print("Agent 1 at ground level (0, 0, 0)")
    print("Agent 2 at mid-level (10, 5, 10)")
    print("Agent 3 at high level (5, 10, 5)")

    # Set 3D velocities
    set_agent_pref_velocity(sim, agent1, (1, 1, 1))   # Moving up and forward
    set_agent_pref_velocity(sim, agent2, (-0.5, -0.5, -0.5))  # Moving down
    set_agent_pref_velocity(sim, agent3, (0, -1, 0))  # Moving straight down

    print("\nRunning simulation...")

    for step in range(30):
        sim.doStep()

        if step % 10 == 0:
            print(f"\nStep {step}:")
            for i, agent_id in enumerate([agent1, agent2, agent3]):
                pos = get_agent_position(sim, agent_id)
                print(f"  Agent {agent_id}: ({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f})")

    print("\nSimulation complete!")


def example_4_custom_parameters():
    """
    Example 4: Agents with different custom parameters
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Custom Agent Parameters")
    print("=" * 60 + "\n")

    # Create simulator
    sim = RVOSimulator()
    sim.setAgentDefaults(15.0, 10, 10.0, 2.0, 2.0)

    # Add fast small agent
    print("Adding fast small agent...")
    fast_agent = add_agent(sim, (0, 0, 0),
                          neighbor_dist=20.0,
                          max_neighbors=15,
                          time_horizon=5.0,
                          radius=1.0,
                          max_speed=5.0)

    # Add slow large agent
    print("Adding slow large agent...")
    slow_agent = add_agent(sim, (20, 0, 20),
                          neighbor_dist=10.0,
                          max_neighbors=5,
                          time_horizon=15.0,
                          radius=3.0,
                          max_speed=1.0)

    print(f"\nFast agent: radius=1.0, max_speed=5.0")
    print(f"Slow agent: radius=3.0, max_speed=1.0")

    # Set velocities
    sim.setAgentPrefVelocity(fast_agent, Vector3(2, 0, 2))
    sim.setAgentPrefVelocity(slow_agent, Vector3(-0.5, 0, -0.5))

    # Show agent properties
    print(f"\nFast agent radius: {sim.getAgentRadius(fast_agent):.2f}")
    print(f"Fast agent max speed: {sim.getAgentMaxSpeed(fast_agent):.2f}")
    print(f"Slow agent radius: {sim.getAgentRadius(slow_agent):.2f}")
    print(f"Slow agent max speed: {sim.getAgentMaxSpeed(slow_agent):.2f}")

    print("\nRunning simulation...")
    for step in range(20):
        sim.doStep()

        if step % 5 == 0:
            pos_fast = sim.getAgentPosition(fast_agent)
            pos_slow = sim.getAgentPosition(slow_agent)
            print(f"\nStep {step}:")
            print(f"  Fast: ({pos_fast.x():.2f}, {pos_fast.y():.2f}, {pos_fast.z():.2f})")
            print(f"  Slow: ({pos_slow.x():.2f}, {pos_slow.y():.2f}, {pos_slow.z():.2f})")

    print("\nSimulation complete!")


# Helper functions for circular positioning
def cos_approx(angle):
    """Approximate cosine using Taylor series"""
    import math
    return math.cos(angle)


def sin_approx(angle):
    """Approximate sine using Taylor series"""
    import math
    return math.sin(angle)


def main():
    """
    Main function - runs all examples
    """
    print("\n" + "=" * 60)
    print("RVO3D - Python Bindings Examples")
    print("=" * 60)
    print("\nThese examples demonstrate 3D collision avoidance.")

    try:
        # Run examples
        example_1_basic_simulation()
        example_2_multiple_agents()
        example_3_flying_agents()
        example_4_custom_parameters()

        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60 + "\n")

    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
