<img width="791" height="598" alt="Screenshot 2026-12-14 000023" src="https://github.com/user-attachments/assets/bcc15fc3-d19b-4873-9b25-d142fd0b8f78" />
<img width="792" height="592" alt="Screenshot 2026-12-14 000036" src="https://github.com/user-attachments/assets/063636a8-2394-4c23-a84e-bfa21c05ef6a" />
Space Invaders

A 2D arcade shooter built with Python and Pygame. Move your ship along the bottom of the screen, shoot the descending aliens, and dodge their return fire. One hit from an alien bullet, or an alien reaching your ship, ends the run.

Features
Smooth ship movement with keyboard controls
16 aliens with randomised speeds that bounce between the screen edges and drop a row each time they turn
Alien return fire: one random alien shoots a bullet at a time
Explosion effect when your ship is hit
Two different Game Over states ("Alien got too close" and "You've been shot"), each showing your final score
The game freezes on Game Over, and the survival timer stops
Live score and survival timer
Fullscreen toggle
On-screen controls banner
Controls
Key	Action
A / Left arrow	Move left
D / Right arrow	Move right
Space	Shoot
F	Toggle fullscreen
Esc	Quit

To play again after a Game Over, close the game and run it again.

How to play
Shoot aliens to score a point each. Only one of your bullets can be in the air at a time, so aim carefully.
Aliens drop lower every time they reach a screen edge.
You lose if an alien bullet hits your ship, or if an alien reaches your ship's row while close to it.
Requirements
Python 3
pygame-ce
pip install pygame-ce
Running from source
Clone or download this repository.
Make sure the assets folder is next to spaceinvaders.py and contains the images listed below.
Run:
python spaceinvaders.py
Project structure
space-invaders/
├── spaceinvaders.py
├── README.md
└── assets/
    ├── bg.jpg
    ├── ss.png
    ├── alien.png
    ├── bullet.png
    ├── alienbullet.png
    └── explosion.png
Building a Windows executable

The game loads its images through a helper that works both from source and from a PyInstaller build.

pip install pyinstaller
python -m PyInstaller --onefile --windowed --name SpaceInvaders --add-data "assets;assets" spaceinvaders.py

The executable appears in the dist folder. Leave out --windowed while testing, so error messages stay visible in the console.

Known issues
There is no in-game restart. Close the game and rerun it to play again.
The Windows executable may be flagged by antivirus software as a false positive, which is common for PyInstaller one-file builds.
