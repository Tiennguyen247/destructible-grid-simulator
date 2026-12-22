import tkinter as tk
from grid_model import Block, GridManager


class GridRenderer:
    def __init__(
        self,
        parent: tk.Misc,
        width: int = 640,
        height: int = 480,
        bg_color: str = "#1e1f24",
    ) -> None:
        self.width = width
        self.height = height
        self.canvas = tk.Canvas(
            parent,
            width=width,
            height=height,
            bg=bg_color,
            highlightthickness=0,
        )
        self.rows = 1
        self.cols = 1

    def cell_size(self) -> tuple[float, float]:
        return self.width / max(1, self.cols), self.height / max(1, self.rows)

    def pixel_to_cell(self, x: int, y: int) -> tuple[int, int] | None:
        if x < 0 or y < 0 or x >= self.width or y >= self.height:
            return None
        cell_w, cell_h = self.cell_size()
        col = int(x // cell_w)
        row = int(y // cell_h)
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            return None
        return (row, col)

    @staticmethod
    def color_for_block(block: Block) -> str:
        ratio = block.ratio()
        if ratio > 0.66:
            return "#3b873e"   # Healthy (green)
        if ratio > 0.33:
            return "#d49b27"   # Damaged (amber)
        return "#c93b3b"       # Critical (red)

    def render(
        self,
        grid_manager: GridManager,
        selected: tuple[int, int] | None = None,
    ) -> None:
        self.rows = grid_manager.rows
        self.cols = grid_manager.cols
        self.canvas.delete("all")

        cell_w, cell_h = self.cell_size()
        pad = 2

        for r in range(self.rows):
            for c in range(self.cols):
                x0 = c * cell_w + pad
                y0 = r * cell_h + pad
                x1 = (c + 1) * cell_w - pad
                y1 = (r + 1) * cell_h - pad

                block = grid_manager.get_cell(r, c)
                if block is None:
                    # Empty cell: faint outline so the grid stays legible
                    self.canvas.create_rectangle(
                        x0, y0, x1, y1,
                        fill="#272930",
                        outline="#353842",
                        dash=(3, 3),
                    )
                else:
                    fill = self.color_for_block(block)
                    self.canvas.create_rectangle(
                        x0, y0, x1, y1,
                        fill=fill,
                        outline="#141519",
                        width=1,
                    )
                    self.canvas.create_text(
                        (x0 + x1) / 2,
                        (y0 + y1) / 2,
                        text=str(block.hp),
                        fill="#ffffff",
                        font=("Segoe UI", 10, "bold"),
                    )

                if selected == (r, c):
                    self.canvas.create_rectangle(
                        x0 - 1, y0 - 1, x1 + 1, y1 + 1,
                        outline="#61dafb",
                        width=2,
                    )
