*This project has been created as part of the 42 curriculum by fleerent, grlemonn*

# A-Maze-ing

## Description
In this project, we had to implement a maze generator in Python that takes a configuration file and generates a maze. This maze will be visually represented via a GUI. 


## Instructions
### How to run
```bash
python3 a_maze_ing.py config.txt
```
- a_maze_ing.py: main program file.
- config.txt: the only argument. It is a plain text file that defines the maze generation options.
### Config
The config is structured as followed:
Key | Description | Example 
-----|------|------
WIDTH | Maze width | WIDTH=20
HEIGHT | Maze height | HEIGHT=15
ENTRY | Entry coordinates (x, y) | ENTRY=0,0
EXIT | Exit coordinates (x,y) | EXIT=4,4
OUTPUT_FILE | Output filename | OUTPUT_FILE=maze.txt
PERFECT | is the maze perfect? \n(Does it only have one solution?) | PERFECT=True
SEED | randomness seed | SEED=1234567
INSTANT | to generate instantly or to have animation |  INSTANT=False
ALGORITHM | Which algorithm to use | ALGORITHM=backtracking

The algorithms that are usable are: kruskal, prim, huntkill, backtracking, wallpomme, pomme

### GUI

The graphical interface has a few extra commands:

Keypress | Description
-----|------
1 | Re-generate and show new map
2 | Show, if available, the shortest path from entry to exit
3 | Change the color pallette
5 | Close the GUI and stop the program

## Generating Algorithms
### Iterative Backtracking

Starting from a random point, creating a random path. If this random path cannot move anymore, go back to the last point that can and continue generating from there. It repeats this until all visited cells have no more paths to make.

### Hunt and Kill

Starting from the top left, generates a path that wont stop until it cannot move anymore. Then it stops generating from that path and starts generating a new path from the next closest to the top left. It repeats this until there are no more paths to make.

### Prim

### Kruskal

### Pomme

### Wall Pomme

## Solving Algorithm

### BFS

## Team and Project Management
### Roles

|<center>Task</center> | fleerent | grlemonn|
|----|----|----|
| Parsing |  | <center>&check;</center>|
| Generating Algorithms | <center>&check;</center> | <center>&check;</center> |
| Solving Algorithm | | <center>&check;</center> |
| Exporting | |<center>&check;</center> |
| GUI |<center>&check;</center> | |
| README |<center>&check;</center> | |

### Planning
At the start we both worked in parallel, fleerent making the gui and grlemonn making the generator. After both were done and had a working prototype, fleerent made an extra generating algorithm while grlemonn worked on making a non-perfect maze.

### Possible Improvements

### Tools
For the GUI we used the mlx graphical library provided by 42.


## Resources
[Wikipedia](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
: Maze generating algorithms

[Mlx Docs](https://github.com/noradefitero/42_MiniLibX_Python_Manual): Documentation for the mlx library

[Python Docs](https://docs.python.org/3/library/index.html): Documentation for the python standard library
## Reusability

### Classes

#### Config

The config class has follwing fields:
```python
    WIDTH: int = Field(ge=1)
    HEIGHT: int = Field(ge=1)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str
    PERFECT: bool = False
    SEED: Optional[str] = generate_seed()
    INSTANT: bool = False
    ALGORITHM: Optional[Algorithm | list[Algorithm]] = None
    FAST: bool = False
```
Which get set by the following function:
```python
parse_file(file_name: str) -> Config:
``` 
Example config.txt file:
```
WIDTH=100
HEIGHT=100
ENTRY=0,0
EXIT=90,90
OUTPUT_FILE=maze.txt
PERFECT=False
SEED=1234567
INSTANT=True
ALGORITHM = kruskal, prim, huntkill, backtracking, wallpomme, pomme
FAST=True
```

#### Cell
The Cells purpose is to say which walls it has.

example:
```python3
    new_cell = Cell.ALL_CLOSED
```
#### Maze

The Maze class has following fields:
```python
    self.grid = grid
    self.config = config
```
Where grid is a 2d array of Cells and config of class Config

### Usage

#### Instantianting generator

To import the module:

```python3
import mazegen as mg
```

To instantiate the generator you must use the generator class of the algorithm you wish to use together with the config given.

example:
```python
config = mg.parse_file("config.txt")
generator = mg.WallPommeGenerator(config)
```
Where config is of class Config and generator a MazeGenerator

#### Using the generator

To instantly generate a maze use:

```python
maze = generator.generate_maze()
```

Where generator is the same as above and maze is of Class Maze.
