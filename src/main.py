from amazeing import parse_file
from amazeing.exporter import StandardExport
from amazeing.gui.gui import GUI
from amazeing.maze_generation import BackTrackingGenerator

if __name__ == "__main__":
    config = parse_file("config.txt")
    generator = BackTrackingGenerator(config)
    # random.seed(67)
    maze = generator.generate_maze()
    StandardExport().export(maze)
    gui = GUI(config)
    gui.make_gui()
