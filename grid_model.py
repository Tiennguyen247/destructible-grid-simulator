from dataclasses import dataclass


@dataclass
class Block:
    hp: int
    max_hp: int

    def ratio(self) -> float:
        return self.hp / self.max_hp if self.max_hp > 0 else 0.0

@dataclass
class DamageResult:
    status: str  # "out_of_bounds" | "empty" | "damaged" | "destroyed"
    row: int
    col: int
    remaining_hp: int

class GridManager:
    def __init__(self, rows: int = 6, cols: int = 8, default_hp: int = 100) -> None:
        self.rows = rows
        self.cols = cols
        self.default_hp = default_hp
        self.grid: list[list[Block | None]] = []
        self.reset()

    def reset(self, rows: int | None = None, cols: int | None = None) -> None:
        if rows is not None:
            self.rows = max(1, rows)
        if cols is not None:
            self.cols = max(1, cols)
        self.grid = [
            [Block(self.default_hp, self.default_hp) for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    def in_bounds(self, row: int, col: int) -> bool:
        return 0 <= row < self.rows and 0 <= col < self.cols

    def get_cell(self, row: int, col: int) -> Block | None:
        if not self.in_bounds(row, col):
            return None
        return self.grid[row][col]

    def apply_damage(self, row: int, col: int, amount: int) -> DamageResult:
        if not self.in_bounds(row, col):
            return DamageResult("out_of_bounds", row, col, 0)

        block = self.grid[row][col]
        if block is None:
            return DamageResult("empty", row, col, 0)

        damage = max(0, amount)
        block.hp = max(0, block.hp - damage)

        if block.hp == 0:
            self.grid[row][col] = None
            return DamageResult("destroyed", row, col, 0)

        return DamageResult("damaged", row, col, block.hp)