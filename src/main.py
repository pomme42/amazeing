from amazeing import parse_file
from amazeing.gui.gui import GUI

if __name__ == "__main__":
    config = parse_file("config.txt")
    gui = GUI(config)
    gui.make_gui()
