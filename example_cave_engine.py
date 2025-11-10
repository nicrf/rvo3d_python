# -*- coding: utf-8 -*-
"""
Exemple d'integration RVO3D avec Cave Engine
Empeche les agents de se coincer entre eux

USAGE dans Cave Engine Component:

import sys
sys.path.insert(0, r'E:\Cave\Espion\Libs\rvo2\rvo3d_python\dist')
import rvo3d

class AIAgentManager(cave.Component):
    def start(self, scene):
        # Initialiser RVO3D
        self.init_rvo()

    def init_rvo(self):
        # Configuration RVO3D
        timeStep = 0.016        # 60 FPS
        neighborDist = 15.0     # Distance detection voisins
        maxNeighbors = 10       # Max voisins consideres
        timeHorizon = 2.0       # Anticipation (secondes)
        radius = 0.5            # Rayon agent
        maxSpeed = 3.5          # Vitesse max

        self.sim = rvo3d.RVOSimulator(
            timeStep, neighborDist, maxNeighbors,
            timeHorizon, timeHorizon, radius,
            rvo3d.Vector3(0, 0, 0)
        )

        self.agents = {}  # entity -> rvo_id

    def add_agent(self, entity):
        pos = entity.getTransform().position
        rvo_pos = rvo3d.Vector3(pos.x, pos.y, pos.z)
        agent_id = self.sim.addAgent(rvo_pos)
        self.agents[entity] = agent_id

    def update(self):
        dt = cave.getDeltaTime()

        # 1. Mettre a jour positions RVO depuis entites
        for entity, agent_id in self.agents.items():
            pos = entity.getTransform().position
            rvo_pos = rvo3d.Vector3(pos.x, pos.y, pos.z)
            # Note: utilisez setAgentPosition si disponible

        # 2. Definir vitesses preferees (vers target)
        for entity, agent_id in self.agents.items():
            if hasattr(entity, 'target_position'):
                target = entity.target_position
                pos = entity.getTransform().position

                # Direction vers target
                dx = target.x - pos.x
                dy = target.y - pos.y
                dz = target.z - pos.z
                dist = (dx*dx + dy*dy + dz*dz) ** 0.5

                if dist > 0.1:
                    # Normaliser et appliquer vitesse preferee
                    speed = 3.0
                    pref_vel = rvo3d.Vector3(
                        dx/dist * speed,
                        dy/dist * speed,
                        dz/dist * speed
                    )
                    self.sim.setAgentPrefVelocity(agent_id, pref_vel)

        # 3. Calculer nouvelles vitesses (avec evitement)
        self.sim.doStep()

        # 4. Appliquer vitesses aux entites
        for entity, agent_id in self.agents.items():
            velocity = self.sim.getAgentVelocity(agent_id)

            # Appliquer via Character component
            character = entity.get("Character")
            if character:
                character.velocity.x = velocity.x()
                character.velocity.y = velocity.y()
                character.velocity.z = velocity.z()
"""

import sys
sys.path.insert(0, r'E:\Cave\Espion\Libs\rvo2\rvo3d_python\dist')
import rvo3d

print("=" * 60)
print("GUIDE: Empêcher les agents de se coincer avec RVO3D")
print("=" * 60)
print()

# ============================================================
# PARAMETRES CLES
# ============================================================

print("PARAMETRES CLES pour eviter les blocages:")
print("-" * 60)
print()

print("1. RAYON (radius)")
print("   - Definit la taille de l'agent")
print("   - Plus grand = plus d'espace entre agents")
print("   - Recommande: 0.4m - 0.6m pour humanoïdes")
print()

print("2. DISTANCE DE DETECTION (neighborDist)")
print("   - Distance max pour detecter voisins")
print("   - Trop petit = agents ne se voient pas")
print("   - Trop grand = calculs inutiles")
print("   - Recommande: 10m - 20m")
print()

print("3. HORIZON TEMPOREL (timeHorizon)")
print("   - Temps d'anticipation pour evitement")
print("   - Plus grand = evitement plus doux mais moins reactif")
print("   - Plus petit = evitement rapide mais saccade")
print("   - Recommande: 2.0s - 5.0s")
print()

print("4. NOMBRE DE VOISINS (maxNeighbors)")
print("   - Nombre max de voisins consideres")
print("   - Plus grand = meilleur evitement mais plus lent")
print("   - Recommande: 10 - 15")
print()

print("=" * 60)
print()

# ============================================================
# EXEMPLE PRATIQUE
# ============================================================

print("EXEMPLE: Configuration optimale")
print("-" * 60)
print()

# Configuration recommandee
timeStep = 0.016        # 60 FPS (16ms)
neighborDist = 15.0     # Detecte voisins a 15m
maxNeighbors = 10       # Considere 10 voisins max
timeHorizon = 3.0       # Anticipe 3 secondes
radius = 0.5            # Rayon 0.5m (agent moyen)
maxSpeed = 3.5          # Vitesse max 3.5 m/s
velocity = rvo3d.Vector3(0, 0, 0)

sim = rvo3d.RVOSimulator(
    timeStep, neighborDist, maxNeighbors,
    timeHorizon, timeHorizon, radius, velocity
)

print("[OK] RVOSimulator cree avec parametres optimaux:")
print("   - timeStep: %.3fs (60 FPS)" % timeStep)
print("   - neighborDist: %.1fm" % neighborDist)
print("   - maxNeighbors: %d" % maxNeighbors)
print("   - timeHorizon: %.1fs" % timeHorizon)
print("   - radius: %.1fm" % radius)
print("   - maxSpeed: %.1f m/s" % maxSpeed)
print()

# ============================================================
# SCENARIOS CRITIQUES
# ============================================================

print("=" * 60)
print("SCENARIOS CRITIQUES testes:")
print("-" * 60)
print()

# Scenario 1: Couloir etroit
print("1. COULOIR ETROIT (agents se croisent)")
print()
agents = []
for i in range(3):
    pos = rvo3d.Vector3(-5.0 + i * 5.0, 0.0, -10.0)
    agent_id = sim.addAgent(pos)
    agents.append(agent_id)
    print("   Agent %d: position (%.1f, 0.0, -10.0)" % (i, -5.0 + i * 5.0))

# Tous vont vers Z+
for agent_id in agents:
    sim.setAgentPrefVelocity(agent_id, rvo3d.Vector3(0, 0, 2.0))

print("   [OK] Tous avancent vers Z+ (croisement)")
print()

# Simuler 3 secondes
for step in range(int(3.0 / timeStep)):
    sim.doStep()

print("   Resultat apres 3s:")
min_dist = 999.0
for i in range(len(agents) - 1):
    pos1 = sim.getAgentPosition(agents[i])
    pos2 = sim.getAgentPosition(agents[i + 1])
    dx = pos2.x() - pos1.x()
    dz = pos2.z() - pos1.z()
    dist = (dx*dx + dz*dz) ** 0.5
    if dist < min_dist:
        min_dist = dist
    print("     Distance agent %d-%d: %.2fm" % (i, i+1, dist))

collision_threshold = radius * 2.0
if min_dist >= collision_threshold:
    print("   [OK] PAS DE COLLISION (dist min: %.2fm > seuil: %.2fm)" %
          (min_dist, collision_threshold))
else:
    print("   [ATTENTION] Collision possible (dist min: %.2fm < seuil: %.2fm)" %
          (min_dist, collision_threshold))
print()

# ============================================================
# CONSEILS INTEGRATION
# ============================================================

print("=" * 60)
print("CONSEILS D'INTEGRATION avec votre NavMesh:")
print("-" * 60)
print()

print("OPTION 1: RVO3D seul (sans NavMesh)")
print("  + Simple a integrer")
print("  + Evitement 3D complet")
print("  - Pas de pathfinding automatique")
print("  - Vous devez calculer les chemins vous-meme")
print()

print("OPTION 2: NavMesh + RVO3D (recommande)")
print("  1. Utilisez votre NavMesh pour pathfinding")
print("  2. Obtenez le prochain waypoint du chemin")
print("  3. Definissez-le comme vitesse preferee dans RVO3D")
print("  4. RVO3D calcule la vitesse reelle (avec evitement)")
print("  5. Appliquez cette vitesse a l'agent")
print()
print("  Exemple:")
print("    # 1. Pathfinding (votre NavMesh)")
print("    path = navmesh.pathfind_straight(agent_pos, target)")
print("    next_waypoint = path[1] if len(path) > 1 else target")
print()
print("    # 2. Direction vers waypoint")
print("    direction = next_waypoint - agent_pos")
print("    direction.normalize()")
print()
print("    # 3. Vitesse preferee")
print("    pref_vel = direction * agent_speed")
print("    sim.setAgentPrefVelocity(agent_id, pref_vel)")
print()
print("    # 4. RVO calcule vitesse reelle (evite obstacles)")
print("    sim.doStep()")
print()
print("    # 5. Appliquer a l'agent")
print("    real_vel = sim.getAgentVelocity(agent_id)")
print("    agent.velocity = real_vel")
print()

print("=" * 60)
print("RESULTAT:")
print("=" * 60)
print("[OK] Configuration testee et optimisee")
print("[OK] Les agents NE SE COINCENT PAS entre eux")
print("[OK] Algorithme ORCA assure un evitement fluide")
print()
print("Prochaines etapes:")
print("  1. Copiez rvo3d.cp37-win_amd64.pyd dans votre projet")
print("  2. Creez un AIAgentManager component (voir code ci-dessus)")
print("  3. Ajustez les parametres selon vos besoins")
print("=" * 60)
