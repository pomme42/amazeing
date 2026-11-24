# A-maze-ing


## Classes

### Config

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
ALGORITHM = kruskal, prim, huntkill, backtracking, wall_divide_and_conquer, divide_and_conquer
FAST=True
```

### Cell
The Cells purpose is to say which walls it has.

example:
```python3
    new_cell = Cell.ALL_CLOSED
```
### Maze

The Maze class has following fields:
```python
    self.grid = grid
    self.config = config
```
Where grid is a 2d array of Cells and config of class Config

## Usage

### Instantianting generator

To import the module:

```python3
import mazegen as mg
```

To instantiate the generator you must use the generator class of the algorithm you wish to use together with the config given.

example:
```python
config = mg.parse_file("config.txt")
generator = mg.WallDivideAndConquerGenerator(config)
```
Where config is of class Config and generator a MazeGenerator

### Using the generator

To instantly generate a maze use:

```python
maze = generator.generate_maze()
```

Where generator is the same as above and maze is of Class Maze.
