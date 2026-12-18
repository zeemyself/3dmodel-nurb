# 3D Model NURBS Collection (`3dmodel-nurb`)

A collection of 3D-printable NURBS parametric models designed using [nurb](https://github.com/Shpigford/nurb). Each model is authored as a Python function, allowing real-time parametric visualization, printability checking, and multi-format export.

---

## 📁 Repository Structure

Each 3D model resides in its own isolated folder at the repository root:

```text
3dmodel-nurb/
├── AGENTS.md             # Project guidelines & agent instructions
├── README.md             # Repository documentation
├── model_a/              # One model per folder
│   └── parts/
│       ├── model_a.py    # Python part geometry & parameters
│       └── model_a.md    # Design notes & decision card
└── model_b/
    └── parts/
        ├── model_b.py
        └── model_b.md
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

## 🚀 Usage & Workflow

Navigate into any model directory to work with that specific part:

```bash
cd model_a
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
