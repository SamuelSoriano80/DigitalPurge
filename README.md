# Overview

This project is a top-down 2D shooter built with Python and Pygame. The player controls a green square that moves around the screen using the keyboard while aiming with the mouse. A square "scope" follows the mouse position to indicate where shots will be fired. The player must survive waves of enemies that continuously spawn and move toward them.

How to Play:

- Move: WASD keys
- Aim: Mouse movement
- Shoot: Left mouse click
- Pause: Escape key
- Restart after death: R key

If enemies collide with the player, damage is taken. When health reaches zero it's game over.

The purpose of writing this software was to practice building a complete interactive application from scratch. I focused on structuring the project into multiple modules, implementing game states, and refining user experience.

[Software Demo Video](https://youtu.be/-EHykD1xTSo)

# Development Environment

This project was developed using:

Visual Studio Code as the code editor

Python as the programming language

Pygame library for rendering, input handling, collision detection, etc.

I also used sound effects from Freesound.org

# Useful Websites

- [Pygame Documentation](https://www.pygame.org/docs/)
- [Freesound](https://freesound.org)
- [Python Official Documentation](https://docs.python.org/3/)

# Future Work

If I continue developing this project, I would like to:

- Add multiple enemy types with unique behaviors (fast enemies, ranged enemies, tank enemies)
- Implement persistent high scores
- Add power-ups (faster fire rate, temporary shield, health regeneration)
- Improve visual polish with particle effects on enemy death
- Add background music and adjustable sound settings
- Create a start menu with UI buttons
- Package the game as a standalone executable
