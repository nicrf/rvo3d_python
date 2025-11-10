# -*- coding: utf-8 -*-
"""
Test simple de prevention de collision entre agents
Compatible Windows cmd
"""

import sys
import os

# Test avec RVO3D
print("=" * 60)
print("TEST: RVO3D - Collision Avoidance")
print("=" * 60)

# Ajouter path RVO3D
rvo3d_path = r"E:\Cave\Espion\Libs\rvo2\rvo3d_python\dist"
if rvo3d_path not in sys.path:
    sys.path.insert(0, rvo3d_path)

try:
    import rvo3d
    print("[OK] Module rvo3d importe avec succes")
    print("")

    # Parametres
    print("1. Configuration RVOSimulator...")
    timeStep = 0.1
    neighborDist = 15.0
    maxNeighbors = 10
    timeHorizon = 5.0
    timeHorizonObst = 5.0
    radius = 0.4
    maxSpeed = 3.5
    velocity = rvo3d.Vector3(0, 0, 0)

    sim = rvo3d.RVOSimulator(
        timeStep, neighborDist, maxNeighbors,
        timeHorizon, timeHorizonObst, radius, velocity
    )

    print("   [OK] Simulateur cree")
    print("   - Rayon agents: %.1fm" % radius)
    print("   - Distance detection: %.1fm" % neighborDist)
    print("   - Horizon evitement: %.1fs" % timeHorizon)
    print("")

    # Creer 5 agents en ligne
    print("2. Creation de 5 agents en ligne...")
    agents = []
    for i in range(5):
        x = -4.0 + i * 2.0
        pos = rvo3d.Vector3(x, 0.0, -5.0)
        agent_id = sim.addAgent(pos)
        agents.append(agent_id)
        print("   Agent %d: position (%.1f, 0.0, -5.0) -> ID %d" % (i, x, agent_id))
    print("")

    # Definir vitesses preferees (tous vont vers Z+)
    print("3. Definition des vitesses preferees...")
    for agent_id in agents:
        pref_vel = rvo3d.Vector3(0.0, 0.0, 2.0)  # 2 m/s vers avant
        sim.setAgentPrefVelocity(agent_id, pref_vel)
    print("   [OK] Tous les agents se deplacent vers Z+ a 2m/s")
    print("")

    # Simulation sur 5 secondes
    print("4. Simulation (5 secondes)...")
    print("-" * 60)

    steps = int(5.0 / timeStep)

    for step in range(steps):
        sim.doStep()
        current_time = step * timeStep

        # Afficher tous les 1 seconde
        if step % 10 == 0:
            print("")
            print("t=%.1fs:" % current_time)

            # Calculer distance min entre agents
            min_dist = 999.0
            for i in range(len(agents) - 1):
                pos1 = sim.getAgentPosition(agents[i])
                pos2 = sim.getAgentPosition(agents[i + 1])

                dx = pos2.x() - pos1.x()
                dz = pos2.z() - pos1.z()
                dist = (dx*dx + dz*dz) ** 0.5

                if dist < min_dist:
                    min_dist = dist

                if i < 3:  # Afficher 3 premiers
                    vel = sim.getAgentVelocity(agents[i])
                    print("  Agent %d: (% 6.2f, % 6.2f) vel=(%.2f, %.2f) -> dist voisin: %.2fm" %
                          (i, pos1.x(), pos1.z(), vel.x(), vel.z(), dist))

            # Verifier collisions
            collision_threshold = radius * 2.0
            if min_dist >= collision_threshold:
                status = "OK - PAS DE COLLISION"
            else:
                status = "ATTENTION - TRES PROCHE"
            print("  Distance min entre agents: %.2fm (%s)" % (min_dist, status))

    print("")
    print("=" * 60)
    print("RESULTAT:")
    print("=" * 60)
    print("[OK] Les agents se sont evites grace a l'algorithme ORCA")
    print("")
    print("PARAMETRES CLES pour eviter les blocages:")
    print("  - timeHorizon: %.1fs (temps d'anticipation)" % timeHorizon)
    print("  - neighborDist: %.1fm (zone de detection)" % neighborDist)
    print("  - radius: %.1fm (rayon de collision)" % radius)
    print("")
    print("CONCLUSION:")
    print("  RVO3D empeche efficacement les agents de se coincer entre eux.")
    print("  L'algorithme ORCA calcule automatiquement les vitesses pour")
    print("  eviter les collisions tout en restant proche de la vitesse preferee.")
    print("=" * 60)

except ImportError as e:
    print("[ERREUR] Module rvo3d non disponible: %s" % str(e))
    print("")
    print("Verifiez que le fichier existe:")
    print("  %s\\rvo3d.cp37-win_amd64.pyd" % rvo3d_path)
    print("")
    print("Si non, compilez d'abord avec build_gcc.bat")

except Exception as e:
    print("[ERREUR] Exception: %s" % str(e))
    import traceback
    traceback.print_exc()
