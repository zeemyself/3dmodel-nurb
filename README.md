# 3D Model NURBS Collection (`3dmodel-nurb`)

A collection of 3D-printable NURBS parametric models designed using [nurb](https://github.com/Shpigford/nurb). Each model is authored as a Python function, allowing real-time parametric visualization, printability checking, and multi-format export.

---

## 📁 Repository Structure

Each 3D model resides in its own isolated folder at the repository root:

```text
3dmodel-nurb/
├── AGENTS.md             # Project guidelines & agent instructions
├── README.md             # Repository documentation
├── S_Hook/               # Parametric S-Hook model
│   └── parts/
│       ├── s_hook.py     # Python part geometry & parameters
│       └── s_hook.md     # Design notes & decision card
├── gopro_ringlight_mount/ # GoPro mount on ring light base
│   └── parts/
│       ├── gopro_mount.py
│       └── gopro_mount.md
├── moon/                 # Parametric crescent moon / ring segment
│   └── parts/
│       ├── moon.py
│       └── moon.md
└── pole_shield/          # Pole shield mount model
    └── parts/
        ├── pole_shield.py
        └── pole_shield.md
```

---

## 🛠️ Prerequisites & Installation

To inspect, edit, or render these models, install `nurb`:

```bash
# Using uv (recommended)
uv tool install nurb

# Or using pip
pip install nurb
```

---

## 📦 Existing Models

| Model Folder | Part Name | Description |
| :--- | :--- | :--- |
| [`gopro_ringlight_mount/`](gopro_ringlight_mount/) | `gopro_mount` | GoPro 3-prong mount adapter for LED ring light base |
| [`moon/`](moon/) | `moon` | Parametric crescent moon / curved ring segment |
| [`pole_shield/`](pole_shield/) | `pole_shield` | Protective shield / mounting bracket assembly |
| [`S_Hook/`](S_Hook/) | `s_hook` | Parametric S-Hook utility connector |

---

## 🚀 Usage & Workflow

Navigate into any model directory to work with that specific part:

```bash
cd pole_shield
```

### Common Commands

* **Launch Interactive Live Viewer**:
  ```bash
  nurb dev
  ```
  Opens a browser UI with interactive parameter sliders that automatically rebuilds and refreshes on file saves.

* **Check Printability**:
  ```bash
  nurb check
  ```
  Evaluates printability rules, wall thickness, bed contact, and concave edges.

* **Export 3D Files**:
  ```bash
  nurb export
  ```
  Generates STL/STEP mesh exports into the model's `build/` directory.

* **Inspect Part Geometry**:
  ```bash
  nurb inspect
  ```

---

## ➕ Creating a New Model

When creating a new 3D model:

1. Create a dedicated folder in the repository root:
   ```bash
   mkdir my_new_part && cd my_new_part
   ```
2. Initialize the part using `nurb`:
   ```bash
   nurb new my_new_part
   ```
3. Keep all scripts, design cards (`parts/<name>.md`), and exported assets isolated within that model's folder.
