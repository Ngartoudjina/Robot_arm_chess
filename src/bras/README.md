# bras

# Simulation d'une Cellule Robotique UR5 sous ROS 2 Jazzy

Ce projet est une simulation robotique développée sous **ROS 2 Jazzy** et **Gazebo Sim (Harmonic)**. Il met en scène un bras robotique **UR5e** d'Universal Robots monté sur une table de travail personnalisée, équipé d'un **préhenseur (gripper)** parallèle et surveillé par une **caméra externe** en configuration "eye-to-hand" (fixe).

![Aperçu de la Cellule](images/workcell_preview.png)
*Aperçu de la cellule robotique simulée dans Gazebo Sim*

## 📜 Présentation

Ce dépôt contient l'ensemble des paquets de description (URDF/Xacro) et les fichiers de lancement nécessaires pour déployer la cellule dans le simulateur physique. Ce projet est conçu pour servir de base à des tâches de manipulation, de développement en vision par ordinateur et de test d'algorithmes de contrôle.

L'architecture repose sur les standards modernes de ROS 2, utilisant des macros **Xacro** pour la modularité et **`ros2_control`** pour l'interface matérielle.

### Fonctionnalités Clés

* **Robot :** Universal Robots UR5e (basé sur le paquet officiel `ur_description`).
* **Environnement :** Table de travail et zone d'opération personnalisées.
* **Effecteur (End-Effector) :** Gripper parallèle personnalisé avec gestion des joints "mimic" pour un comportement réaliste en simulation.
* **Vision :** Caméra "eye-to-hand" montée sur trépied face au robot, avec pont (bridge) vidéo vers ROS 2.
* **Simulation :** Intégration complète avec Gazebo Sim (Harmonic), incluant la physique et les capteurs.
* **Contrôle :** Configuré avec `ros2_control` (Joint Trajectory Controller pour le bras).

## 🛠️ Prérequis

Avant de lancer ce projet, assurez-vous d'avoir l'environnement suivant :

* **Système d'exploitation :** Ubuntu 24.04 LTS (Noble Numbat)
* **Distribution ROS 2 :** [ROS 2 Jazzy Jalisco](https://docs.ros.org/fr/jazzy/Installation.html)
* **Simulateur :** Gazebo Sim (Harmonic) - généralement inclus avec l'installation "Desktop Full" de ROS 2 Jazzy.

### Paquets ROS Requis

Installez les dépendances nécessaires pour les robots UR et l'intégration Gazebo :

```bash
sudo apt update
sudo apt install ros-jazzy-ur-description \
                 ros-jazzy-ros-gz \
                 ros-jazzy-ros2-control \
                 ros-jazzy-ros2-controllers \
                 ros-jazzy-xacro \
                 ros-jazzy-rqt-joint-trajectory-controller