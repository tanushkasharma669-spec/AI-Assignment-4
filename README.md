# AI Assignment 4 – Constraint Satisfaction Problems (CSP)

CSP problems are defined using three components:

* **Variables** – Elements whose values must be determined
* **Domains** – Possible values for each variable
* **Constraints** – Restrictions that define valid solutions

The problems in this assignment are solved using **Backtracking Search and Constraint Checking**.

---

# Problems Implemented

## 1. Australia Map Coloring

The **Map Coloring Problem** assigns colors to regions such that **no two neighboring regions share the same color**.

In this problem the regions of Australia considered are:

* Western Australia (WA)
* Northern Territory (NT)
* South Australia (SA)
* Queensland (Q)
* New South Wales (NSW)
* Victoria (V)
* Tasmania (T)

The program assigns colors to each state while ensuring neighboring states have different colors.

**File**

```
australia_map_coloring.py
```

---

## 2. Telangana District Map Coloring

This problem applies CSP to the **districts of Telangana**.

Each district is treated as a variable and must be assigned a color such that **adjacent districts do not share the same color**.

The district boundaries are read from a **GeoJSON file** and the resulting colored map is generated.

**Files**

```
telangana.py
telangana_map.py
telangana_district.geojson
```

### Output

![Telangana Map Output](telangana_map_output.png)

---

## 3. Sudoku Solver using CSP

The Sudoku puzzle is modeled as a CSP where:

* Each **cell** is a variable
* Each cell has a **domain of numbers 1–9**
* Constraints ensure:

  * No repetition in rows
  * No repetition in columns
  * No repetition in each **3×3 subgrid**

The solver uses **Backtracking Search** to find the valid Sudoku solution.

**File**

```
sudoku_csp.py
```

### Sudoku Question

![Sudoku Question](sudoku_q.png)

### Sudoku Solution

![Sudoku Solution](sudoku_a.png)

---

## 4. Crypt Arithmetic Puzzle

In this problem letters represent digits in an arithmetic equation.

Example form:

```
WORD1
+ WORD2
-------
RESULT
```

Each letter corresponds to a unique digit and the arithmetic equation must hold.

Constraints include:

* No two letters map to the same digit
* Leading letters cannot be zero
* The arithmetic equation must be satisfied

**File**

```
crypt_arithmetic_csp.py
```


