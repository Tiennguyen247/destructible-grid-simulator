# Destructible Grid Simulator

An interactive 2D destructible grid prototype built with **Python 3** and **Tkinter**. Users can configure grid dimensions, select and damage individual blocks, observe visual health states, destroy blocks into empty cells, and reset the grid.

## Features

- **Configurable Grid Dimensions:** Generate rectangular grids with custom row and column counts.
- **Block Health & Destruction:** Each block starts with uniform health (`default_hp = 100`), takes configurable damage on click, clamps at `0` HP, and becomes `None` (empty) when destroyed.
- **Empty & Bounds Guards:** Ignores clicks on empty cells and out-of-bounds coordinates without crashing.
- **Visual Feedback:** Color-coded health tiers (`> 66%` green, `> 33%` amber, `<= 33%` red), dashed empty cells, HP labels, and a selection highlight.
- **Status Bar:** Displays selected `(row, col)` coordinates, remaining HP, and interaction outcomes.

## Project Structure

```text
destructible-grid-simulator/
├── README.md
├── main.py               # DestructibleGridApp (UIController, controls, click wiring)
├── grid_model.py         # Block, DamageResult, GridManager (2D list source of truth)
├── grid_view.py          # GridRenderer (Canvas rendering & pixel-to-cell mapping)
├── test_grid_stage2.py   # Console checks for dimensions, independence, bounds, reset
└── test_grid_stage3.py   # Console checks for damage, clamping, destruction, guards
```

## Setup & Run

No external dependencies are required; Tkinter is part of the Python standard library.

```bash
# Optional: verify Tkinter is available
python -m tkinter

# Run the simulator
python main.py
```

### Console Verification Scripts

```bash
python test_grid_stage2.py
python test_grid_stage3.py
```

## Controls

- **Left-Click on Canvas:** Select `(row, col)` and apply the configured damage amount.
- **Rows / Cols Spinboxes:** Set grid dimensions (clamped to at least `1`).
- **Damage Spinbox:** Set damage power per click (clamped to at least `1`).
- **Reset Grid:** Regenerate all cells to full health with the current row/column counts.

## Data Structure & Architecture

- **Single Source of Truth:** `GridManager.grid` is a 2D Python list (`list[list[Block | None]]`) indexed by `grid[row][col]`. Destroyed cells are replaced with `None` rather than keeping duplicate UI state.
- **Separation of Concerns:**
  - `grid_model.py` owns state transitions (`reset`, `in_bounds`, `get_cell`, `apply_damage`).
  - `grid_view.py` converts pixel clicks to `(row, col)` and redraws the canvas from `GridManager`.
  - `main.py` coordinates controls, status messages, and event bindings.

## QA & Verification Status

Update these lists based on what you actually execute in your current session:

- **Passed:** _List verified test IDs/cases (e.g., Stage 2/3 console scripts if re-run)._
- **Failed:** _None recorded yet / list any failures and symptoms._
- **Tests Not Performed:** _List any of the 10 acceptance checks not yet manually verified in `main.py`._
- **Known Limitations:**
  - Fixed `640x480` canvas size can crowd large grids (such as `30x30`).
  - Uniform starting HP only (no per-block variants or single-block regeneration yet).
  - Screenshots/recording not yet attached.

## Demo

Add a screenshot or short screen recording here once captured.
