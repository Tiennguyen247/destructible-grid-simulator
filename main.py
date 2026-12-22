import tkinter as tk
from grid_model import GridManager
from grid_view import GridRenderer


class DestructibleGridApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Destructible Grid Simulator")

        self.grid_manager = GridManager(rows=6, cols=8, default_hp=100)
        self.selected: tuple[int, int] | None = None

        self._build_controls()
        self.renderer = GridRenderer(self.root, width=640, height=480)
        self.renderer.canvas.pack(padx=10, pady=(0, 8))
        self.renderer.canvas.bind("<Button-1>", self._on_canvas_click)

        self._build_status_bar()
        self.renderer.render(self.grid_manager, self.selected)

    def _build_controls(self) -> None:
        controls = tk.Frame(self.root)
        controls.pack(fill=tk.X, padx=10, pady=8)

        tk.Label(controls, text="Rows:").pack(side=tk.LEFT)
        self.rows_var = tk.StringVar(value=str(self.grid_manager.rows))
        tk.Spinbox(controls, from_=1, to=30, width=4, textvariable=self.rows_var).pack(
            side=tk.LEFT, padx=(2, 10)
        )

        tk.Label(controls, text="Cols:").pack(side=tk.LEFT)
        self.cols_var = tk.StringVar(value=str(self.grid_manager.cols))
        tk.Spinbox(controls, from_=1, to=30, width=4, textvariable=self.cols_var).pack(
            side=tk.LEFT, padx=(2, 10)
        )

        tk.Label(controls, text="Damage:").pack(side=tk.LEFT)
        self.damage_var = tk.StringVar(value="25")
        tk.Spinbox(controls, from_=1, to=500, width=5, textvariable=self.damage_var).pack(
            side=tk.LEFT, padx=(2, 10)
        )

        tk.Button(controls, text="Reset Grid", command=self._on_reset).pack(side=tk.LEFT)

    def _build_status_bar(self) -> None:
        self.status_var = tk.StringVar(
            value="Click a block to apply damage. Selected: none"
        )
        status = tk.Label(
            self.root,
            textvariable=self.status_var,
            anchor="w",
            relief=tk.SUNKEN,
            padx=8,
            pady=4,
        )
        status.pack(fill=tk.X, padx=10, pady=(0, 10))

    @staticmethod
    def _parse_positive_int(raw: str, fallback: int, minimum: int = 1) -> int:
        try:
            value = int(raw.strip())
        except ValueError:
            return fallback
        return max(minimum, value)

    def _on_reset(self) -> None:
        rows = self._parse_positive_int(self.rows_var.get(), self.grid_manager.rows, 1)
        cols = self._parse_positive_int(self.cols_var.get(), self.grid_manager.cols, 1)
        self.rows_var.set(str(rows))
        self.cols_var.set(str(cols))

        self.grid_manager.reset(rows=rows, cols=cols)
        self.selected = None
        self.status_var.set(
            f"Grid reset to {rows}x{cols} (HP={self.grid_manager.default_hp}). Selected: none"
        )
        self.renderer.render(self.grid_manager, self.selected)

    def _on_canvas_click(self, event: tk.Event) -> None:
        cell = self.renderer.pixel_to_cell(event.x, event.y)
        if cell is None:
            self.status_var.set("Clicked outside grid bounds.")
            return

        row, col = cell
        self.selected = (row, col)
        damage = self._parse_positive_int(self.damage_var.get(), fallback=25, minimum=1)
        self.damage_var.set(str(damage))

        result = self.grid_manager.apply_damage(row, col, damage)
        if result.status == "empty":
            self.status_var.set(f"Cell ({row}, {col}) is empty — no damage applied.")
        elif result.status == "destroyed":
            self.status_var.set(f"Cell ({row}, {col}) destroyed! HP: 0")
        elif result.status == "damaged":
            self.status_var.set(
                f"Selected ({row}, {col}) | HP: {result.remaining_hp}/{self.grid_manager.default_hp}"
            )
        else:
            self.status_var.set(f"Selection ({row}, {col}) out of bounds.")

        self.renderer.render(self.grid_manager, self.selected)


def main() -> None:
    root = tk.Tk()
    DestructibleGridApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
