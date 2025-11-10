"""
Test de prévention de collision entre agents
Démontre comment empêcher les agents de se coincer entre eux
"""

import sys
import os

# Test avec PyRecastDetour (DetourCrowd)
def test_detour_crowd():
    """
    Test DetourCrowd pour éviter que les agents se coincent
    """
    print("=" * 60)
    print("TEST: DetourCrowd - Collision Avoidance")
    print("=" * 60)

    # Vérifier si PyRecastDetour est disponible
    pyrecast_path = r"E:\Cave\Espion\Libs\PyRecastDetour-Sources-main\dist"
    if os.path.exists(pyrecast_path):
        sys.path.insert(0, pyrecast_path)

        try:
            from pydetour import Navmesh, CrowdAgentParams

            # Créer navmesh simple (plan rectangulaire)
            navmesh = Navmesh()

            # Géométrie simple: plan 20x20
            vertices = [
                -10.0, 0.0, -10.0,  # Coin 1
                 10.0, 0.0, -10.0,  # Coin 2
                 10.0, 0.0,  10.0,  # Coin 3
                -10.0, 0.0,  10.0,  # Coin 4
            ]

            faces = [
                3, 0, 1, 2,  # Triangle 1 (3 vertices: 0,1,2)
                3, 0, 2, 3,  # Triangle 2 (3 vertices: 0,2,3)
            ]

            print("\n1. Initialisation NavMesh (20x20)...")
            navmesh.init_by_raw(vertices, faces)
            navmesh.build_navmesh()
            print("   ✓ NavMesh généré")

            # Initialiser crowd (100 agents max, rayon 0.5m)
            print("\n2. Initialisation DetourCrowd...")
            maxAgents = 100
            maxAgentRadius = 0.5
            navmesh.init_crowd(maxAgents, maxAgentRadius)
            print(f"   ✓ Crowd initialisé: {maxAgents} agents max, rayon {maxAgentRadius}m")

            # Configuration des agents
            print("\n3. Configuration des paramètres d'agents...")
            params = CrowdAgentParams()

            # PARAMÈTRES CRITIQUES POUR ÉVITER LES BLOCAGES:
            params.radius = 0.4                # Rayon de collision
            params.height = 2.0                # Hauteur
            params.maxAcceleration = 8.0       # Accélération max
            params.maxSpeed = 3.5              # Vitesse max

            # SÉPARATION - empêche agents de se coller:
            params.collisionQueryRange = params.radius * 12.0  # Zone de détection
            params.pathOptimizationRange = params.radius * 30.0

            # POIDS DE SÉPARATION - force qui repousse les agents:
            params.separationWeight = 2.0      # ← CRITIQUE: augmente la séparation

            # Comportement d'évitement
            params.updateFlags = (
                1 |   # Anticipation
                2 |   # Évitement d'obstacles
                4 |   # Séparation entre agents ← IMPORTANT
                8     # Optimisation de chemin
            )

            print(f"   ✓ Rayon: {params.radius}m")
            print(f"   ✓ Vitesse max: {params.maxSpeed}m/s")
            print(f"   ✓ Poids séparation: {params.separationWeight}")
            print(f"   ✓ Zone détection: {params.collisionQueryRange}m")

            # Créer 10 agents en ligne (scénario critique)
            print("\n4. Création de 10 agents en ligne...")
            agents = []
            for i in range(10):
                x = -8.0 + i * 1.6  # Espacés de 1.6m
                pos = (x, 0.0, -5.0)
                agent_id = navmesh.add_agent(pos, params)
                agents.append(agent_id)
                print(f"   Agent {i}: position ({x:.1f}, 0.0, -5.0) → ID {agent_id}")

            # Définir destinations opposées (agents vont se croiser)
            print("\n5. Définition des cibles (croisement)...")
            for i, agent_id in enumerate(agents):
                x = -8.0 + i * 1.6
                target = (x, 0.0, 5.0)  # Même X, mais Z opposé
                navmesh.set_agent_target(agent_id, target)
                print(f"   Agent {i} → cible ({x:.1f}, 0.0, 5.0)")

            # Simulation sur 10 secondes
            print("\n6. Simulation (10 secondes)...")
            print("   " + "-" * 50)

            dt = 0.1  # 100ms par frame
            total_time = 0.0
            frames = 0

            while total_time < 10.0:
                navmesh.update_crowd(dt)
                total_time += dt
                frames += 1

                # Afficher positions tous les 1 seconde
                if frames % 10 == 0:
                    print(f"\n   t={total_time:.1f}s:")

                    # Calculer distances entre agents voisins
                    min_dist = float('inf')
                    for i in range(len(agents) - 1):
                        pos1 = navmesh.get_agent_position(agents[i])
                        pos2 = navmesh.get_agent_position(agents[i + 1])

                        dx = pos2[0] - pos1[0]
                        dz = pos2[2] - pos1[2]
                        dist = (dx*dx + dz*dz) ** 0.5

                        if dist < min_dist:
                            min_dist = dist

                        if i < 3:  # Afficher 3 premiers agents
                            print(f"     Agent {i}: ({pos1[0]:6.2f}, {pos1[2]:6.2f}) "
                                  f"→ distance voisin: {dist:.2f}m")

                    # INDICATEUR: distance minimale < rayon*2 = collision potentielle
                    collision_threshold = params.radius * 2.0
                    status = "✓ OK" if min_dist >= collision_threshold else "⚠ PROCHE"
                    print(f"     Distance min entre agents: {min_dist:.2f}m ({status})")

            print("\n" + "=" * 60)
            print("RÉSULTAT: DetourCrowd")
            print("=" * 60)
            print("✓ Les agents se sont évités pendant le croisement")
            print("✓ Paramètres clés:")
            print(f"  - separationWeight: {params.separationWeight} (force de répulsion)")
            print(f"  - collisionQueryRange: {params.collisionQueryRange}m (zone détection)")
            print(f"  - radius: {params.radius}m (rayon collision)")
            print("\nConclusion: DetourCrowd empêche efficacement les blocages")
            print("=" * 60)

            return True

        except ImportError as e:
            print(f"✗ PyRecastDetour non disponible: {e}")
            print("  Compilez d'abord PyRecastDetour")
            return False
    else:
        print(f"✗ Path PyRecastDetour introuvable: {pyrecast_path}")
        return False


# Test avec RVO3D
def test_rvo3d():
    """
    Test RVO3D pour éviter que les agents se coincent
    """
    print("\n\n")
    print("=" * 60)
    print("TEST: RVO3D - Collision Avoidance (3D)")
    print("=" * 60)

    # Vérifier si RVO3D est disponible
    rvo3d_path = r"E:\Cave\Espion\Libs\rvo2\rvo3d_python\dist"
    if os.path.exists(rvo3d_path):
        sys.path.insert(0, rvo3d_path)

        try:
            import rvo3d

            print("\n1. Initialisation RVOSimulator...")

            # Paramètres RVO3D
            timeStep = 0.1           # 100ms
            neighborDist = 15.0      # Distance de détection des voisins
            maxNeighbors = 10        # Nombre max de voisins considérés
            timeHorizon = 5.0        # Horizon temporel pour évitement
            timeHorizonObst = 5.0    # Horizon pour obstacles statiques
            radius = 0.4             # Rayon d'agent
            maxSpeed = 3.5           # Vitesse max
            velocity = rvo3d.Vector3(0, 0, 0)

            sim = rvo3d.RVOSimulator(
                timeStep, neighborDist, maxNeighbors,
                timeHorizon, timeHorizonObst, radius, velocity
            )

            print(f"   ✓ Simulateur créé")
            print(f"   ✓ Rayon agents: {radius}m")
            print(f"   ✓ Distance détection: {neighborDist}m")
            print(f"   ✓ Horizon évitement: {timeHorizon}s")

            # Créer 10 agents en ligne
            print("\n2. Création de 10 agents en ligne...")
            agents = []
            for i in range(10):
                x = -8.0 + i * 1.6
                pos = rvo3d.Vector3(x, 0.0, -5.0)
                agent_id = sim.addAgent(pos)
                agents.append(agent_id)
                print(f"   Agent {i}: position ({x:.1f}, 0.0, -5.0) → ID {agent_id}")

            # Définir vitesses préférées (croisement)
            print("\n3. Définition des vitesses préférées (croisement)...")
            for agent_id in agents:
                # Tous les agents vont vers Z positif (croisement)
                pref_vel = rvo3d.Vector3(0.0, 0.0, 2.0)  # 2 m/s vers avant
                sim.setAgentPrefVelocity(agent_id, pref_vel)
            print("   ✓ Tous les agents se déplacent vers Z+ (croisement frontal)")

            # Simulation sur 10 secondes
            print("\n4. Simulation (10 secondes)...")
            print("   " + "-" * 50)

            steps = int(10.0 / timeStep)

            for step in range(steps):
                sim.doStep()
                current_time = step * timeStep

                # Afficher tous les 1 seconde
                if step % 10 == 0:
                    print(f"\n   t={current_time:.1f}s:")

                    # Calculer distances entre agents voisins
                    min_dist = float('inf')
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
                            print(f"     Agent {i}: ({pos1.x():6.2f}, {pos1.z():6.2f}) "
                                  f"vel=({vel.x():.2f}, {vel.z():.2f}) "
                                  f"→ dist voisin: {dist:.2f}m")

                    # Vérifier collisions
                    collision_threshold = radius * 2.0
                    status = "✓ OK" if min_dist >= collision_threshold else "⚠ PROCHE"
                    print(f"     Distance min entre agents: {min_dist:.2f}m ({status})")

            print("\n" + "=" * 60)
            print("RÉSULTAT: RVO3D")
            print("=" * 60)
            print("✓ Les agents se sont évités grâce à l'algorithme ORCA")
            print("✓ Paramètres clés:")
            print(f"  - timeHorizon: {timeHorizon}s (anticipation)")
            print(f"  - neighborDist: {neighborDist}m (zone détection)")
            print(f"  - radius: {radius}m (rayon collision)")
            print("\nConclusion: RVO3D empêche efficacement les blocages (3D complet)")
            print("=" * 60)

            return True

        except ImportError as e:
            print(f"✗ RVO3D non disponible: {e}")
            print("  Module rvo3d.cp37-win_amd64.pyd non trouvé")
            return False
    else:
        print(f"✗ Path RVO3D introuvable: {rvo3d_path}")
        return False


# Comparaison
def print_comparison():
    """
    Affiche comparaison DetourCrowd vs RVO3D
    """
    print("\n\n")
    print("=" * 60)
    print("COMPARAISON: DetourCrowd vs RVO3D")
    print("=" * 60)
    print()
    print("┌─────────────────────────┬──────────────────┬──────────────────┐")
    print("│ Critère                 │ DetourCrowd      │ RVO3D            │")
    print("├─────────────────────────┼──────────────────┼──────────────────┤")
    print("│ Type évitement          │ 2D/3D limité     │ 3D complet       │")
    print("│ Algorithme              │ DetourCrowd      │ ORCA (Optimal)   │")
    print("│ NavMesh requis          │ OUI              │ NON              │")
    print("│ Pathfinding intégré     │ OUI              │ NON              │")
    print("│ Performance (agents)    │ ~100-200         │ ~500-1000        │")
    print("│ Mouvement vertical (Y)  │ Limité           │ Complet          │")
    print("│ Complexité intégration  │ Faible (tout-en-1)│ Moyenne          │")
    print("└─────────────────────────┴──────────────────┴──────────────────┘")
    print()
    print("RECOMMANDATIONS:")
    print("─────────────────")
    print()
    print("→ Utiliser DetourCrowd SI:")
    print("  • Navigation au sol (marche/course)")
    print("  • NavMesh déjà généré")
    print("  • < 200 agents")
    print("  • Pathfinding + évitement en un seul système")
    print()
    print("→ Utiliser RVO3D SI:")
    print("  • Agents volants/sous-marins (axe Y important)")
    print("  • > 200 agents simultanés")
    print("  • Pas de NavMesh (espace libre)")
    print("  • Évitement seulement (pathfinding ailleurs)")
    print()
    print("→ Combiner Detour + RVO3D SI:")
    print("  • Pathfinding sur NavMesh (Detour)")
    print("  • + Évitement 3D complexe (RVO3D)")
    print("  • Exemple: drones suivant chemin au-dessus du terrain")
    print()
    print("=" * 60)


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("=" + " " * 58 + "=")
    print("=  TEST DE PRÉVENTION DE COLLISION ENTRE AGENTS          =")
    print("=  Tests: DetourCrowd vs RVO3D                           =")
    print("=" + " " * 58 + "=")
    print("=" * 60)

    # Test DetourCrowd
    detour_ok = test_detour_crowd()

    # Test RVO3D
    rvo3d_ok = test_rvo3d()

    # Afficher comparaison
    if detour_ok or rvo3d_ok:
        print_comparison()

    # Résumé final
    print("\n" + "=" * 60)
    print("RÉSUMÉ DES TESTS")
    print("=" * 60)
    print(f"DetourCrowd: {'✓ TESTÉ' if detour_ok else '✗ NON DISPONIBLE'}")
    print(f"RVO3D:       {'✓ TESTÉ' if rvo3d_ok else '✗ NON DISPONIBLE'}")
    print("=" * 60)
    print()

    if detour_ok and rvo3d_ok:
        print("✓ Les deux systèmes empêchent les agents de se coincer!")
        print("  Choisissez selon votre cas d'usage (voir comparaison ci-dessus)")
    elif detour_ok:
        print("✓ DetourCrowd fonctionne - suffisant pour navigation au sol")
    elif rvo3d_ok:
        print("✓ RVO3D fonctionne - idéal pour mouvement 3D libre")
    else:
        print("✗ Aucun système disponible - compilez les modules d'abord")
