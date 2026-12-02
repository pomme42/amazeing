*This project has been created as part of the 42 curriculum by fleerent, grlemonn*

# A-Maze-ing

## Description
In this project, we had to implement a maze generator in Python that takes a configuration file and generates a maze. This maze will be visually represented via a GUI. 


## Instructions
### How to run
```bash
make run
```
### Config
The config (config.txt) is structured as followed:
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
FAST | whether the animation should be fast | FAST=True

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
ALGORITHM = kruskal, prim, huntkill, backtracking, wall_divide_and_conquer, divide_and_conquer
FAST=True
```

The algorithms that are usable are: kruskal, prim, huntkill, backtracking, wall_divide_and_conquer, divide_and_conquer

### GUI

The graphical interface has a few extra commands:

Keypress | Description
-----|------
1 | Re-generate and show new map
2 | Show, if available, the shortest path from entry to exit
3 | Change the color pallette
5 | Close the GUI and stop the program

## Generating Algorithms
### Introduction

We chose a plethora of generating algorithms so we could get the bonus for different generating algorithms. Each one generates in a different and interesting way.

### Iterative Backtracking

Starting from a random point, creating a random path. If this random path cannot move anymore, go back to the last point that can and continue generating from there. It repeats this until all visited cells have no more paths to make.

### Hunt and Kill

Starting from the top left, generates a path that wont stop until it cannot move anymore. Then it stops generating from that path and starts generating a new path from the next closest to the top left. It repeats this until there are no more paths to make.

### Prim

starts from a random cell in the grid
adds its walls to the list of walls
and while there are walls in that list:
    pops a random wall from the list
    if only one cell next to the wall is visited then
        destroys the wall
        adds the walls of the unvisited cell to the list
        adds the unvisited cell to the visited ones

### Kruskal

stores a set for each cell containing only themself
and a list of all the walls
it shuffles the latter
then goes through them one by one
if the two cells seperatated by the wall are from different sets
    it destroys the wall
    merges the two sets
    then goes to the next one

### Divide And Conquer

if the current grid has a width or a height bigger than 3:
splits it in 4 sub-grids (or 2 if only one of those dimensions is bigger than 3)
then apply the same strategy to each one of the sub-grids
and destroy 4 or 1 random walls to connect the 4 or 2 sub-grids
otherwise, it removes all the walls inside of it
then in the case of the 2x3 and 3x2 it puts a wall in the middle
and in the case of the 3x3 it puts 2 random walls in the middle

### Wall Divide And Conquer

same strategy as divide_and_conquer but adds another step at the end
goes through every possible wall
check if it can be added without breaking the requirements
doesn't add the wall if putting it would make the path between the two cells that the wall splits longer than 3 cells

## Solving Algorithm

### BFS

initialise a queue with only the starting cell in it
while there is an element in the queue:
    pops the first one
    adds the neighbor cells to the queue if they haven't been explored yet
    store using a dictionnary the index of the previous node when adding the neighbors
once the maze has been explored if the exit doesn't have the index of a previous node then there is no valid path between them
otherwise computes the list of direction to get from the start to the end and returns it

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
At the start we both worked in parallel, fleerent making the gui and grlemonn making the generator. After both were done and had a working prototype, fleerent made an extra generating algorithm while grlemonn worked on making a non-perfect maze. Then it was just a matter of fixing the bugs and getting everything ready for the exported module.

### What worked well and what could be improved
We worked very well in parralel and coding wasn't an issue. Since we were both confident in our work, we could work fast.
What could've been better is having a better code structure. A naming convention or having documentation through development wouldn't have been bad either.

### Tools
The python standard library was used throughout the code for various purposes. For the GUI we used the mlx graphical library provided by 42. We also used the pydantic module for model validation.

## Advance Features

### Real Time Maze Generation
we used python generators so that we could generate the maze as we show each steps

### Different Algorithms
the program handles multiples algorithm at the same time and the way it chooses which one to use is that it takes the first one that is valid for the given config
both divide and conquer algorithms are only valid for non perfect mazes meanwhile the others are only valid for perfect mazes

### Fast Image Generation
We differentiated 2 ways to show images on the gui. The slow way is to repaint the maze every frame, while the fast way is to only repaint the currently worked on wall. This makes it so big mazes are much faster to paint. 

## Resources

- [Maze generating algorithms Wikipedia](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [BFS wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)
- [DFS wikipedia](https://en.wikipedia.org/wiki/Depth-first_search)
- [Prim's Algorithm wikipedia](https://en.wikipedia.org/wiki/Prim%27s_algorithm)
- [Kruskal's Algorithm wikipedia](https://en.wikipedia.org/wiki/Kruskal%27s_algorithm)
- [Documentation for the mlx library](https://github.com/noradefitero/42_MiniLibX_Python_Manual)
- [Documentation for the python standard library](https://docs.python.org/3/library/index.html)

no ai was used for the making of this project

## Reusability

### Introduction

The following is documentation for how to use our mazegen module. This only contains the maze generation and not the gui or the exporter.

### Classes

#### Config

The config class has follwing fields:
```python
    WIDTH: int = Field(ge=1, le=100)
    HEIGHT: int = Field(ge=1, le=100)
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
ALGORITHM = kruskal, prim, huntkill, backtracking, wall_divide_and_conquer, divide_and_conquer
FAST=True
```

for booleans,
True can be expressed as: True, true or yes
False can be expressed as: False, false or no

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
"""
or without using a file:
config = Config(
    WIDTH=20, HEIGHT=20, ENTRY=(0, 0), EXIT=(19, 19), OUTPUT_FILE=""
)
"""
generator = mg.WallDivideAndConquerGenerator(config)
```
Where config is of class Config and generator a MazeGenerator

#### Using the generator

To instantly generate a maze use:

```python
maze = generator.generate_maze()
# generator = generator.get_maze_generator() # to get a python generator, useful to generate the maze in real time
```

Where generator is the same as above and maze is of Class Maze.
