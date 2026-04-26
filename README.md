# Smart Echo Robot (ROS 2)
Un projet de contrôle de robot basé sur l'analyse de texte. Le nœud écoute des commandes sur `/cmd_text`, effectue des calculs de vitesse et de direction, et publie une réponse structurée sur `/robot_response`.

## Fonctionnalités
- **Analyse Linguistique** : Détection des mots-clés (avance, recule, stop, gauche, droite).
- **Calcul de Vitesse** : Ajustement dynamique (vite = x2, lentement = x0.5).
- **Réponse Structurée** : Sortie au format texte organisé pour le diagnostic.

## Installation
1. Clonez ce repo dans votre `ros2_ws/src`.
2. Compilez : `colcon build --packages-select echo_robot_project`.
3. Sourcez : `source install/setup.bash`.

## 🚀 How to Run

Suivez ces étapes pour lancer le projet dans votre environnement ROS 2 :

### 1. Compilation
Ouvrez un terminal dans votre workspace et compilez le package :
```bash
cd ~/ros2_ws
colcon build --packages-select echo_robot_project
source install/setup.bash
```bash

2. Lancer le nœud du robot
Dans le même terminal, exécutez le nœud principal :
```Bash
ros2 run echo_robot_project echo_exe
```
3. Envoyer des commandes (Nouveau Terminal):
Ouvrez un deuxième terminal, activez l'environnement, et envoyez une commande texte :
```Bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic pub --once /cmd_text std_msgs/msg/String "{data: 'avance vite gauche'}"
```
4. Observer la réponse (Nouveau Terminal):
Pour voir les calculs de vitesse et de direction en temps réel :
```Bash
ros2 topic echo /robot_response
