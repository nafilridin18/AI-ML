# AI & Machine Learning Journey (Phitron AI/ML)

A structured, hands-on repository documenting my complete **AI & Machine Learning** learning journey so far — from **Python fundamentals** and **data manipulation (NumPy & Pandas)** to **Data Visualization (Matplotlib, Seaborn, Plotly)**, **Exploratory Data Analysis (EDA)**, and **Feature Engineering (Imputation, Outlier Handling, Encoding, Scaling & ColumnTransformer pipelines)**.

---

## Table of Contents

1. [What's Inside This Repository](#1-whats-inside-this-repository)
2. [Recommended Learning Order (Step-by-Step Roadmap)](#2-recommended-learning-order-step-by-step-roadmap)
3. [How to Setup & Run](#3-how-to-setup--run)
4. [When to Use What — Practical Decision Guide](#4-when-to-use-what--practical-decision-guide)
   - [Libraries Overview](#a-which-library-to-use-when)
   - [Data Visualization Chart Selection](#b-which-chart-to-use-when)
   - [Handling Missing Values](#c-when-to-use-which-missing-value-imputation)
   - [Outlier Detection & Handling](#d-when-to-use-which-outlier-technique)
   - [Categorical Encoding](#e-when-to-use-which-encoding-method)
   - [Feature Scaling](#f-when-to-use-which-feature-scaler)
5. [Course Resources & Exams](#5-course-resources--exams)

---

## 1. What's Inside This Repository

```text
AI-ML/
├── 00_Course_Resources/                         # Course syllabus, journey roadmap & student instructions
│   ├── AI ML Outline.pdf
│   ├── AI_ML_Journey.pdf
│   └── Phitron AI_ML Student Instruction.pdf
│
├── 01_Python/                                   # Stage 1: Core Python, Practice, File Handling & OOP
│   ├── 01_Basics/                               # Variables, types, operators, loops, data structures, functions
│   ├── 02_Practice/
│   │   ├── 01_Basics_Practice_Day/              # Python Basics Practice Day (p1.py – p9.py)
│   │   ├── 02_Functions/                        # Function problems (problem_1.py – problem_5.py)
│   │   └── 03_Extra_Practice/                   # 01_Beginner, 02_Medium, 03_Hard
│   ├── 03_File_Handling/                        # File_Handling.ipynb (text processing & error handling)
│   ├── 04_OOP/                                  # oop.ipynb (Classes, Inheritance, Polymorphism, Encapsulation, Abstraction)
│   └── screenshots/                             # Reference screenshots
│
├── 02_NumPy/                                    # Stage 2: Numerical Computing with NumPy
│   ├── Numpy_NDArray.ipynb                      # Array creation, dtypes, indexing, slicing, copy vs view, matrices
│   ├── Data-Analysis.ipynb                      # Math, logical ops, sorting, searching, statistics, linear algebra
│   ├── Dataset.ipynb                            # Dataset array operations
│   └── screenshots/                             # Reference screenshots
│
├── 03_Pandas/                                   # Stage 3: Tabular Data Analysis with Pandas
│   ├── 01_Pandas_Basics/                        # pandas.ipynb (CSV/Excel/JSON/Parquet I/O, loc/iloc, sorting, filtering)
│   └── 02_Pandas_Intermediate/                  # pandas_2.ipynb (Nulls, duplicates, apply, datetime, groupby + practice)
│
├── 04_Data_Visualization/                       # Stage 4: Static & Interactive Visualization
│   ├── 01_Matplotlib/                           # Data Visualization.ipynb & solve.ipynb (Line, Scatter, Hist, Bar, Pie)
│   └── 02_Seaborn_and_Plotly/                   # Visualization with Seaborn and plotly.ipynb (KDE, Facet, Pairplot, Interactive)
│
├── 05_EDA_and_Feature_Engineering/              # Stage 5: Exploratory Data Analysis & Feature Engineering
│   ├── 01_Exploratory_Data_Analysis/            # Univariate, Multivariate EDA, ydata-profiling & extra practice
│   ├── 02_Train_Test_Split_and_Missing_Values/  # Train-test split & Pandas/SimpleImputer imputation
│   ├── 03_Outlier_Detection_and_Handling/       # Z-Score, IQR, Winsorization + concept slides (.pptx)
│   ├── 04_Encoding/                             # LabelEncoder, OrdinalEncoder, OneHotEncoder
│   ├── 05_Scaling_and_Pipelines/                # StandardScaler, MinMaxScaler, RobustScaler & ColumnTransformer
│   └── Practice Problem.pdf
│
└── 06_Exams_and_Assignments/                    # Stage 6: Assignments, Mid-Term & Final Exam notebooks + questions
```

---

## 2. Recommended Learning Order (Step-by-Step Roadmap)

Follow the modules in this exact sequence — each stage builds directly on the previous one:

### Step 1: Python Fundamentals (`01_Python/`)
1. **`01_Python/01_Basics/`** — Start with variables & typecasting, numeric types, operators & precedence, user input/output, strings, conditionals, loops, collections (`list`, `tuple`, `set`, `dict`), unpacking, functions, variable scope, and basic `Stack`/`Queue`.
2. **`01_Python/02_Practice/`** — Reinforce fundamentals with `01_Basics_Practice_Day/` (`p1.py`–`p9.py`), `02_Functions/` problems, and `03_Extra_Practice/` (`01_Beginner` → `02_Medium` → `03_Hard`).
3. **`01_Python/03_File_Handling/File_Handling.ipynb`** — Practice reading/writing text files, cleaning real text data (`emails.txt`, `names.txt`), and safe exception handling.
4. **`01_Python/04_OOP/oop.ipynb`** — Learn Object-Oriented Programming: Classes & Objects, Single & Multiple Inheritance, Polymorphism, Encapsulation, and Abstraction (`ABC`).

### Step 2: Numerical Computing with NumPy (`02_NumPy/`)
1. **`Numpy_NDArray.ipynb`** — NDArray creation, attributes, dtypes, random & range arrays, indexing/slicing, **Copy vs View**, advanced indexing, and matrix basics.
2. **`Data-Analysis.ipynb`** — Vectorized math, logical operations, sorting, searching, counting, descriptive statistics, and linear algebra.
3. **`Dataset.ipynb`** — Applying NumPy operations on dataset arrays.

### Step 3: Tabular Data Manipulation with Pandas (`03_Pandas/`)
1. **`03_Pandas/01_Pandas_Basics/pandas.ipynb`** — Loading multiple file formats (`.csv`, `.xlsx`, `.json`, `.parquet`), inspecting DataFrames, `loc` vs `iloc`, modifying columns/indices, sorting, and conditional filtering.
2. **`03_Pandas/02_Pandas_Intermediate/pandas_2.ipynb`** — Creating derived columns, `unique()`/`nunique()`, handling duplicates & missing values, statistical summaries, `apply()`, `datetime`/`timedelta`, and `groupby()` aggregations.

### Step 4: Data Visualization (`04_Data_Visualization/`)
1. **`01_Matplotlib/Data Visualization.ipynb`** → then practice with **`01_Matplotlib/solve.ipynb`** — Master core Matplotlib plots (Line, Scatter, Histogram, Bar, Pie).
2. **`02_Seaborn_and_Plotly/Visualization with Seaborn and plotly.ipynb`** — Move to statistical plots with Seaborn (KDE, Countplot, Barplot, FacetGrid, Regplot/Lmplot, Pairplot, Jointplot) and interactive charts with Plotly Express.

### Step 5: Exploratory Data Analysis & Feature Engineering (`05_EDA_and_Feature_Engineering/`)
> **Important Rule:** Always follow this preprocessing order in real ML workflows to avoid **data leakage**!

1. **EDA First** (`01_Exploratory_Data_Analysis/`):
   - `EDA_P_1_.ipynb` — Analytical view, feature screening, statistical profiling, Univariate Analysis (categorical & numerical).
   - `EDA_P_2.ipynb` — Multivariate Analysis (Hue countplots, Cat-Num barplots, KDE discrepancy, Scatterplots) & automated HTML reporting via `ydata-profiling` (`my_report.html`).
   - `EDA_Extra_Practice_Problems.ipynb` — 7 hands-on Titanic EDA practice problems.
2. **Train-Test Split & Missing Values** (`02_Train_Test_Split_and_Missing_Values/`):
   - `FE_1(_Starter,_Train_Test_and_Handling_Missing_Values)_.ipynb` — Always call `train_test_split` **before** fitting imputers/scalers/encoders! Covers Pandas & `SimpleImputer` for numerical and categorical columns (mode, `'Missing'` tag, missing indicator).
3. **Outlier Detection & Handling** (`03_Outlier_Detection_and_Handling/`):
   - Review `prequites of out layer handling.pptx` and `Outlier Detection & Handling.pptx`.
   - `Feature_Engineering_Outlier_Handling_.ipynb` — Detecting and handling outliers with **Z-Score** and **IQR**.
   - `Winsorization_Technique (1).ipynb` — Percentile-based capping (Winsorization).
4. **Categorical Encoding** (`04_Encoding/`):
   - `Encoding(different section).ipynb` — Converting categories to numbers using `LabelEncoder`, `OrdinalEncoder`, and `OneHotEncoder`.
5. **Feature Scaling & End-to-End Pipeline** (`05_Scaling_and_Pipelines/`):
   - `Feature_Engineering.ipynb` — `StandardScaler` and `MinMaxScaler`.
   - `Robust_Scaler.ipynb` — `RobustScaler` for datasets with outliers.
   - `Titanic_Feature_Engineering_via columntransformer.ipynb` — Putting everything together cleanly with Scikit-Learn's **`ColumnTransformer`** (Split → Impute → Outlier Handling → Encode & Scale → Final ML-Ready Dataset).

### Step 6: Assessments & Practice (`06_Exams_and_Assignments/`)
- Complete the Python Assignment, Mid-Term, Python Final Exam, and ML Assignment 01 to test end-to-end proficiency.

---

## 3. How to Setup & Run

### Option A: Run Locally (VS Code / Jupyter Lab)

1. **Clone the repository**
   ```bash
   git clone https://github.com/nafilridin18/AI-ML.git
   cd AI-ML
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows (PowerShell)
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install required libraries**
   ```bash
   pip install numpy pandas matplotlib seaborn plotly scikit-learn openpyxl pyarrow jupyter ipykernel
   ```
   *(Optional — only needed for `EDA_P_2.ipynb` automated profiling)*:
   ```bash
   pip install ydata-profiling
   ```

4. **Run Python scripts (`.py`)**
   ```bash
   python "01_Python/01_Basics/function.py"
   ```

5. **Run Jupyter Notebooks (`.ipynb`)**
   - Open the folder in **VS Code** (with the Python & Jupyter extensions), select the `.venv` kernel, and run cells step-by-step.
   - Or launch Jupyter in your browser:
     ```bash
     jupyter notebook
     ```
   > **Tip:** Make sure your notebook's working directory matches the folder containing the notebook so relative CSV/Excel paths (like `titanic_data_updated.csv` or `student_data.csv`) load without `FileNotFoundError`.

### Option B: Run on Google Colab
Upload any `.ipynb` file (along with its matching `.csv` dataset from the same folder) to [Google Colab](https://colab.research.google.com/) and run all cells directly in the browser.

---

## 4. When to Use What — Practical Decision Guide

### A. Which Library to Use When?

| Library | Primary Purpose | When to Use |
| :--- | :--- | :--- |
| **Python (Core / OOP)** | General logic, scripting, data structures | Writing clean functions, file I/O, reusable classes, preprocessing utilities |
| **NumPy** | Fast numerical arrays & linear algebra | Matrix math, vectorized calculations, statistical ops on raw numerical arrays |
| **Pandas** | Tabular data (`DataFrame` / `Series`) | Loading CSV/Excel/JSON/Parquet, cleaning, filtering, grouping, time-series |
| **Matplotlib** | Low-level 2D plotting | Full customization of axes, titles, subplots, and foundational static charts |
| **Seaborn** | Statistical data visualization | Quick EDA plots with built-in aggregation, hue grouping, distributions, and regression lines |
| **Plotly Express** | Interactive web visualizations | Hover tooltips, zooming, dashboards, and sharing interactive charts |
| **Scikit-Learn (`sklearn`)** | ML preprocessing & modeling | `train_test_split`, `SimpleImputer`, Encoders, Scalers, `ColumnTransformer` |
| **ydata-profiling** | Automated EDA reports | Generating an instant HTML overview of distributions, correlations, and missingness |

---

### B. Which Chart to Use When?

| Goal | Data Type | Recommended Plot |
| :--- | :--- | :--- |
| **Trend over time / ordered sequence** | Numerical vs Time/Order | **Line Plot** (`plt.plot`, `sns.lineplot`, `px.line`) |
| **Relationship between 2 numeric variables** | Numerical vs Numerical | **Scatter Plot** (`plt.scatter`, `sns.scatterplot`, `px.scatter`), **Regplot / Jointplot** |
| **Distribution of 1 numeric variable** | 1 Numerical | **Histogram** (`plt.hist`, `sns.histplot`) or **KDE Plot** (`sns.kdeplot`) |
| **Compare distribution across categories** | Categorical vs Numerical | **KDE Plot with `hue`**, **Box Plot**, or **Bar Plot** (`sns.barplot`) |
| **Frequency / count of categories** | 1 Categorical (or 2 with `hue`) | **Count Plot** (`sns.countplot`) or **Bar Chart** (`plt.bar`) |
| **Part-to-whole proportions (few categories)** | 1 Categorical (≤ 5 slices) | **Pie Chart** (`plt.pie`) |
| **Compare across multiple subsets** | Multi-variable | **Facet Plot** (`sns.FacetGrid` / `relplot`) |
| **All pairwise numeric relationships at once** | Many Numerical columns | **Pairplot** (`sns.pairplot`) |

---

### C. When to Use Which Missing Value Imputation?

> Always fit your imputer on **training data only** (`fit_transform(X_train)`), then apply it to test data (`transform(X_test)`).

| Column Type | Condition | Best Technique |
| :--- | :--- | :--- |
| **Numerical** | Normally distributed (symmetric, few outliers) | **Mean Imputation** (`SimpleImputer(strategy='mean')`) |
| **Numerical** | Skewed distribution or contains outliers (e.g., `Age`, `Fare`) | **Median Imputation** (`SimpleImputer(strategy='median')`) |
| **Categorical** | Few missing values, dominant category exists (e.g., `Embarked`) | **Most Frequent / Mode** (`SimpleImputer(strategy='most_frequent')`) |
| **Categorical** | Many missing values or "missingness" itself carries meaning (e.g., `Cabin`) | **Constant `'Missing'` string** + optional **Missing Indicator** (`add_indicator=True`) |

---

### D. When to Use Which Outlier Technique?

| Method | Best Used When | How It Works |
| :--- | :--- | :--- |
| **Z-Score** | Feature follows a **Normal (Gaussian)** distribution | Flags values where `|z| > 3` (beyond ±3 standard deviations from mean) |
| **IQR (Interquartile Range)** | Feature is **skewed** (non-normal, e.g., `Fare`) | Flags values `< Q1 - 1.5 * IQR` or `> Q3 + 1.5 * IQR` |
| **Trimming (Removal)** | Dataset is large and outliers are clear data-entry errors | Drops outlier rows completely |
| **Capping / Winsorization** | Dataset is small or you don't want to lose rows | Clips extreme values to chosen percentiles (e.g., 1st/99th or 5th/95th) or IQR bounds |

---

### E. When to Use Which Encoding Method?

| Encoder | Best Used For | Example |
| :--- | :--- | :--- |
| **OneHotEncoder** | **Nominal** categorical input features (no natural order) | `Sex`, `Embarked`, `City` |
| **OrdinalEncoder** | **Ordinal** categorical input features (clear ranking/order) | `Education` (High School < Bachelor < Master), `Size` (S < M < L) |
| **LabelEncoder** | **Target variable (`y`) only** in classification problems | `Survived` (`Yes`/`No` → `1`/`0`), `Species` |

---

### F. When to Use Which Feature Scaler?

> **Rule of thumb:** Tree-based models (Decision Trees, Random Forest, XGBoost) do **not** require scaling, while distance/gradient-based models (Linear/Logistic Regression, KNN, SVM, Neural Networks, PCA) **do**.

| Scaler | Formula / Range | When to Use |
| :--- | :--- | :--- |
| **StandardScaler (Z-Score)** | `(x - mean) / std` → mean `0`, std `1` | Default choice when data is roughly **normally distributed** (Linear/Logistic Regression, SVM, PCA) |
| **MinMaxScaler (Normalization)** | `(x - min) / (max - min)` → `[0, 1]` | When you need **bounded values** (e.g., Neural Networks, image pixel values, KNN) and outliers are already handled |
| **RobustScaler** | `(x - median) / IQR` | When the feature still has **strong outliers** — uses median & IQR so outliers don't distort the scale |
| **ColumnTransformer** | Combines multiple transformers cleanly | **Always use in production/real projects** to apply different imputers, encoders, and scalers to different columns in a single, leak-free pipeline |

---

## 5. Course Resources & Exams

- **Reference Guides (`00_Course_Resources/`):** `AI ML Outline.pdf`, `AI_ML_Journey.pdf`, `Phitron AI_ML Student Instruction.pdf`
- **Solved Exams & Assignments (`06_Exams_and_Assignments/`):**
  - `Python_A_1_(nafilridinssbu_gmail_com).ipynb` — Python Assignment 01
  - `AI_Programming_with_Python_Mid_Term_Solution.ipynb` — Python Mid-Term Solution
  - `Copy_of_Python_Final_Exam_Question.ipynb` — Python Final Exam
  - `ML_Assignment_01_ANS.ipynb` — Machine Learning Assignment 01 (EDA & Feature Engineering)

---

*Maintained by [NAFIL RIDIN](https://github.com/nafilridin18) — actively updated as I progress through the AI & ML curriculum.*
