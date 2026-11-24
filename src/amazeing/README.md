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
```
Which get set by the following function:
```python
parse_file(file_name: str) -> Config:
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

To instantiate the generator you must use the generator class of the algorithm you wish to use together with the config given.

example:
```python
config = parse_file("config.txt")
generator = BackTrackingGenerator(config)
```
Where config is of class Config and generator a MazeGenerator

### Using the generator

To instantly generate a maze use:

```python
maze = generator.generate_maze()
```

Where generator is the same as above and maze is of Class Maze.

### Exporting

To export the maze to a text file use:

```python
exporter = StandardExport()
exporter.export(maze, config)
```

This will print the maze and its solution to OUTPUT_FILE defined in the config.
