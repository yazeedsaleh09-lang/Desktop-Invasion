# Desktop Invasion

A small pixel character that lives on your Windows desktop. He drops onto the taskbar, walks
from one side of the screen to the other, turns around at the edges, and jumps when you click
him.

<p align="center">
  <img src="assets/sprites/patrick_idle.png" width="110" alt="The pixel-art character standing">
</p>

> **Status: early prototype.** One character and one loop of behaviour, in about 70 lines of
> Python.

## What it does today
- Shows the character in a frameless, transparent window that stays on top of other windows.
- Falls with simple gravity and lands on the bottom of the usable screen, just above the taskbar.
- Walks left and right, turns around at the screen edges and mirrors the sprite to match.
- Jumps when you click him, only while he is on the ground.

## Run it
Developed on Windows 11 with Python 3.12.

```powershell
git clone https://github.com/yazeedsaleh09-lang/Desktop-Invasion.git
cd Desktop-Invasion
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

To stop him, close the terminal window that started him.

## How it works
`main.py` puts the sprite in a single `QLabel` window. A `QTimer` fires every 20 ms and moves
it: sideways by `speed`, and down by `vertical_speed`, which grows by `gravity` each tick. Reaching
a screen edge flips `speed`; reaching the bottom of the available screen area stops the fall. A
click sets `vertical_speed` to −15 when he is on the ground.

## Built with
Python and [PySide6](https://doc.qt.io/qtforpython-6/) (Qt for Python) 6.12.

## Future vision

> **Not built yet.** This is where the project is headed, not something it does today.

The long-term idea is an interactive desktop game where real application windows become part of
the game world. Today's prototype covers only the first piece: one character moving on the
desktop.

## License
The code is under the [MIT License](LICENSE). The character art in `assets/` is not covered by it.
