from .. import Cell, Config
from . import Export


class StandardExport(Export):
    def export(self, maze: list[list[Cell]], config: Config) -> str:
        result = "\n".join(
            ["".join([hex(cell)[2:] for cell in row]) for row in maze]
        )
        result += "\n\n"
        result += f"{config.ENTRY[0]},{config.ENTRY[1]}\n"
        result += f"{config.EXIT[0]},{config.EXIT[1]}"
        return result
