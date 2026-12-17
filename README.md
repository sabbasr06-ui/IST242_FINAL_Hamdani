 Coin Maze

collect the coins and escape from the mazew

Coin Maze is a 2D arcade-style maze game developed using Python and Pygame. Inspired by classic arcade games such Pac-Man, Coin Maze uses strategy, decision-making, and survival into one hard experience.

Every time you play and press r to restart, a newly generated maze shows up. go through unpredictable pathways, collect coins, avoid  enemies, and reach the exit before you are caught.

But theres an issue... the more coins you collect, the slower you become.

Will you escape with a few coins, or risk your life for a higher score?

Game Features

- random mazes:  Experience a different maze every time you play.
- smart enemies Face ghosts with different hunting strategies.
- risk vs reward Collecting more coins increases your score but decreases your movement speed.
- movement Navigate through tight corners with continuous, Snake-inspired movement.
- many routes: Discover alternate pathways to escape pursuing enemies.
-  Choose between escaping quickly or collecting more coins for a higher score.
-  Restart the game and experience an entirely new maze.

 How to Play

You begin in a randomly maze filled with coins, walls, and  ghosts.

Your main goal is to reach the exit without getting caught. Collecting coins will increase your score, but every coin makes escaping more difficult by slowing you down.

Plan your route carefully, learn enemy movements, and decide how much risk you are willing to take.

 Winning Conditions

- Reach the green EXIT tile.
- Avoid being killed by the ghosts.
- Collect as many coins as you  can.

Collecting every coin is optional
Losing Conditions

- Getting caught by a ghost ends the game.
- Press R to restart and generate a new maze.

 Meet the Enemies

 Red Ghost: The Hunter

The Hunter is hard. It calculates the shortest available path toward the player and constantly chases them throughout the maze.

Running away might not be enough. You will need to be smart about it

Purple Ghost: flanker

The Flanker is unpredictable. Instead of always following the player directly, it can predict movement and attempt to cut off escape routes.

Be careful around corners. they might be around to kill you.

Controls

| Key | Action |
|-----|--------|
| W / Up Arrow | Move Up |
| A / Left Arrow | Move Left |
| S / Down Arrow | Move Down |
| D / Right Arrow | Move Right |
| R | Restart Game |
| ESC | Exit Game |

 Scoring System

| Action | Points |
|--------|--------|
| Collect a Coin | +10 |
| Reach the Exit | Win the Game |
| Get Caught | Game Over |

The challenge is not just escaping. It is escaping with the highest score possible.

 Installation

 Requirements

- Python 3
- Pygame Community Edition
- Visual Studio Code or another Python-compatible IDE

Step 1: Download the Project

Download or clone this repository and open the project folder.

 Step 2: Install Dependencies

Open your terminal and run:


python -m pip install pygame-ce


Step 3: Run the Game


python Main.py


Project Structure


CoinMaze/
│
├── entities.py          # Main game loop and keyboard controls
├── graphics.py      # Player and enemy classes
├── levels.py      # Game visuals and rendering
├── logic.py        # Random maze generation and coin placement
├── main.py         # Movement, collisions, and enemy AI
└── README.md        # Project documentation


 



