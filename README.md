# AI & Machine Learning Learning Repository

A structured, hands-on repository documenting my **AI & Machine Learning** journey (Phitron AI/ML track) — covering everything from core Python programming and data manipulation to data visualization, exploratory data analysis (EDA), and end-to-end feature engineering pipelines.

> **Current Progress:** Python Fundamentals ➔ NumPy ➔ Pandas ➔ Data Visualization (Matplotlib, Seaborn, Plotly) ➔ Exploratory Data Analysis (EDA) ➔ Feature Engineering (Missing Values, Outliers, Encoding, Scaling & `ColumnTransformer`)

---

## Table of Contents

1. [Repository Structure & What's Included](#1-repository-structure--whats-included)
2. [Learning Path — What Comes After What](#2-learning-path--what-comes-after-what)
3. [Detailed Module Breakdown](#3-detailed-module-breakdown)
4. [When to Use What — Practical Cheat Sheet](#4-when-to-use-what--practical-cheat-sheet)
5. [How to Set Up & Run Locally](#5-how-to-set-up--run-locally)
6. [Exams, Assignments & Reference Materials](#6-exams-assignments--reference-materials)

---

## 1. Repository Structure & What's Included

```text
AI-ML/
├── Python/                         # Step 1: Core Python, OOP, File Handling & Practice
│   ├── Basic/                      # Variables, loops, conditions, data structures, functions
│   ├── File Handle/                # Reading/writing files, cleaning text data, error handling
│   ├── oop/                        # Classes, Inheritance, Polymorphism, Encapsulation, Abstraction
│   └── Practice/                   # Beginner, Medium, Hard & Function practice problems
├── Numpy/                          # Step 2: Numerical Computing with NumPy
│   ├── Numpy_NDArray.ipynb         # NDArray creation, attributes, indexing, slicing, matrices
│   ├── Data-Analysis.ipynb         # Math/logical ops, sorting, searching, stats, linear algebra
│   └── Dataset.ipynb               # Working with numerical datasets in NumPy
├── Pandas/                         # Step 3: Tabular Data Manipulation with Pandas
│   ├── Pandas 1/                   # Loading CSV/Excel/JSON/Parquet, loc/iloc, filtering, sorting
│   └── Pandas 2/                   # Duplicates, nulls, stats, apply(), datetime, groupby
├── Data Visualization/             # Step 4: Static & Interactive Data Visualization
│   ├── Part 1/                     # Matplotlib (line, scatter, histogram, bar, pie) + practice
│   └── Part 2/                     # Seaborn & Plotly (KDE, facet, pairplot, regplot, interactive)
├── EDA & freature Eng/             # Step 5 & 6: EDA + Full Feature Engineering Pipeline
│   ├── Exploretory Data Analysis/  # Univariate, Multivariate, ydata-profiling HTML report
│   ├── Starter,_Train_Test_and_Handling_Missing_Values/  # Split + Pandas/SimpleImputer imputation
│   ├── outlier detection and handling/                   # Z-Score, IQR, Winsorization + slides
│   ├── Encoding/                   # LabelEncoder, OrdinalEncoder, OneHotEncoder
│   └── Scaling/                    # StandardScaler, MinMaxScaler, RobustScaler, ColumnTransformer
├── Exam/                           # Assignments, Mid-Term & Final Exam notebooks + PDFs
├── AI ML Outline.pdf               # Course curriculum outline
├── AI_ML_Journey.pdf               # Roadmap & journey overview
└── Phitron AI_ML Student Instruction.pdf
```

---

## 2. Learning Path — What Comes After What

Follow the modules in this exact sequence so each concept builds naturally on the previous one:

```mermaid
flowchart LR
    A["1. Python<br/>Basics, OOP, File I/O"] --> B["2. NumPy<br/>Arrays & Linear Algebra"]
    B --> C["3. Pandas<br/>DataFrames & Cleaning"]
    C --> D["4. Data Visualization<br/>Matplotlib, Seaborn, Plotly"]
    D --> E["5. EDA<br/>Univariate, Multivariate & Profiling"]
    E --> F["6. Feature Engineering<br/>Split -> Impute -> Outliers -> Encode -> Scale"]
    F --> G["7. Exams & Practice<br/>Assessments & Mini-Projects"]
```

### Recommended Order Inside Each Stage

| Order | Stage | Folder / File to Follow Next | Goal |
| :---: | :--- | :--- | :--- |
| **1** | **Python Basics** | `Python/Basic/` ➔ `Python/Practice/` | Master syntax, data types, control flow, lists/tuples/sets/dicts, functions, stack & queue |
| **2** | **File Handling & OOP** | `Python/File Handle/File_Handling.ipynb` ➔ `Python/oop/oop.ipynb` | Read/clean text files safely and write modular object-oriented Python |
| **3** | **NumPy** | `Numpy/Numpy_NDArray.ipynb` ➔ `Numpy/Data-Analysis.ipynb` ➔ `Numpy/Dataset.ipynb` | Fast vectorized math, broadcasting, indexing/slicing, stats & linear algebra |
| **4** | **Pandas** | `Pandas/Pandas 1/pandas.ipynb` ➔ `Pandas/Pandas 2/pandas_2.ipynb` | Load multi-format files, filter/sort, handle nulls/duplicates, `apply()`, datetime, `groupby()` |
| **5** | **Data Visualization** | `Data Visualization/Part 1/Data Visualization.ipynb` (`solve.ipynb`) ➔ `Part 2/Visualization with Seaborn and plotly.ipynb` | Plot distributions, relationships, comparisons, and interactive dashboards |
| **6** | **EDA** | `EDA & freature Eng/Exploretory Data Analysis/EDA_P_1_.ipynb` ➔ `EDA_P_2.ipynb` ➔ `EDA_Extra_Practice_Problems.ipynb` | Understand dataset structure, distributions, correlations & automated profiling |
| **7** | **Train-Test Split & Missing Values** | `EDA & freature Eng/Starter,_Train_Test_and_Handling_Missing_Values/` | Split data *first* (prevent data leakage), then impute numerical & categorical nulls |
| **8** | **Outlier Detection & Handling** | `EDA & freature Eng/outlier detection and handling/` | Detect and treat extreme values via Z-Score, IQR, and Winsorization |
| **9** | **Encoding** | `EDA & freature Eng/Encoding/Encoding(different section).ipynb` | Convert categorical text columns into ML-ready numeric features |
| **10** | **Scaling & Pipeline** | `EDA & freature Eng/Scaling/Feature_Engineering.ipynb` ➔ `Robust_Scaler.ipynb` ➔ `Titanic_Feature_Engineering_via columntransformer.ipynb` | Scale numeric features and unify preprocessing cleanly with `ColumnTransformer` |
| **11** | **Exams & Assessments** | `Exam/` | Test end-to-end skills on Python assignments, Mid-Term, Final Exam & ML Assignment 01 |

> **Golden Rule in Machine Learning Preprocessing:**
> Always perform **`train_test_split` BEFORE** imputation, outlier capping, encoding, and scaling. Fit transformers (`fit_transform`) **only on `X_train`** and apply (`transform`) to `X_test` to avoid **data leakage**.

---

## 3. Detailed Module Breakdown

### Module 1: Python (`Python/`)
- **Basics (`Python/Basic/`):** Variables, typecasting, numeric types & scientific notation, operators, operator precedence, strings & string methods, user input, output formatting, conditional statements, loops, lists, tuples, sets, dictionaries, unpacking, functions, global vs. local scope, plus basic Stack and Queue implementations.
- **File Handling (`Python/File Handle/`):** Practical text cleaning pipelines (`emails.txt` ➔ `unique_emails.txt`, `names.txt` ➔ `clean_names.txt`) and safe index error handling.
- **OOP (`Python/oop/oop.ipynb`):** Classes & objects, single & multiple inheritance, polymorphism, encapsulation, and abstraction (`abc.ABC`, `@abstractmethod`).
- **Practice (`Python/Practice/`):** Python Basics Practice Day (`p1.py`–`p9.py`), Function problems (`problem_1.py`–`problem_5.py`), and Extra Practice across Beginner, Medium, and Hard levels.

### Module 2: NumPy (`Numpy/`)
- **`Numpy_NDArray.ipynb`:** Creating NDArrays from scratch or existing data, array attributes (`shape`, `ndim`, `dtype`, `size`), random generation, ranges (`arange`, `linspace`), indexing, slicing, copy vs. view, advanced indexing, and matrix operations.
- **`Data-Analysis.ipynb`:** Arithmetic & math functions, logical operations, sorting, searching, counting, statistical functions (`mean`, `median`, `std`, `var`), and linear algebra.
- **`Dataset.ipynb`:** Practicing numerical operations on array datasets.

### Module 3: Pandas (`Pandas/`)
- **`Pandas 1/pandas.ipynb`:** Reading CSV, Excel (`.xlsx`), JSON, and Parquet files; DataFrame basics; creating DataFrames from built-in Python structures; `loc` vs `iloc`; modifying index/columns/values; iteration; sorting; conditional filtering.
- **`Pandas 2/pandas_2.ipynb`:** Adding derived columns, `unique()` & `nunique()`, detecting & handling duplicate rows and missing values, summary statistics, custom `apply()` transformations, `datetime` & `timedelta`, and `groupby()` aggregations.

### Module 4: Data Visualization (`Data Visualization/`)
- **Part 1 — Matplotlib (`Part 1/`):** 2D line plots (raw & from Pandas), scatter plots, histograms, bar charts, pie charts, plus practice problems and solutions (`solve.ipynb`).
- **Part 2 — Seaborn & Plotly (`Part 2/`):** Seaborn lineplot, scatterplot, facet plots, histogram, KDE plot, countplot, barplot, `regplot`/`lmplot`, `pairplot`, `jointplot`; plus interactive Plotly Express scatter, line, and histogram plots.

### Module 5: Exploratory Data Analysis (`EDA & freature Eng/Exploretory Data Analysis/`)
- **`EDA_P_1_.ipynb`:** Analytical view of a dataset, feature screening, statistical profiling, univariate analysis for both categorical and numerical columns.
- **`EDA_P_2.ipynb`:** Multivariate analysis (countplot with `hue`, barplot for categorical vs. numerical, KDE plot for categorical discrepancy, scatterplots) and automated EDA using `ydata-profiling` (saved to `my_report.html`).
- **`EDA_Extra_Practice_Problems.ipynb`:** 7 structured practice problems on the Titanic dataset (structure, missing values, duplicates, survival rate, categorical features, fare distribution).

### Module 6: Feature Engineering (`EDA & freature Eng/`)
- **Train-Test Split & Missing Values (`Starter,_Train_Test_and_Handling_Missing_Values/`):** Proper `train_test_split`, numerical imputation with Pandas & `SimpleImputer` (mean/median), categorical imputation with mode, constant `"Missing"` string, and missingness indicator.
- **Outlier Detection & Handling (`outlier detection and handling/`):** Prerequisite theory slides (`Outlier Detection & Handling.pptx`, `prequites of out layer handling.pptx`), Z-Score method, IQR (Interquartile Range) method, and Winsorization (`Winsorization_Technique (1).ipynb`).
- **Encoding (`Encoding/`):** `LabelEncoder`, `OrdinalEncoder`, and `OneHotEncoder` applied cleanly across different feature types.
- **Scaling & Unified Pipeline (`Scaling/`):** `StandardScaler`, `MinMaxScaler`, `RobustScaler`, and a complete end-to-end Titanic preprocessing pipeline using scikit-learn's `ColumnTransformer` (`Titanic_Feature_Engineering_via columntransformer.ipynb`).

---

## 4. When to Use What — Practical Cheat Sheet

### A. Choosing the Right Library

| Library | When to Use |
| :--- | :--- |
| **Python (Built-in)** | General scripting, file I/O, OOP design, custom logic, small data structures |
| **NumPy** | Fast vectorized math, multi-dimensional arrays, linear algebra, matrix operations |
| **Pandas** | Tabular datasets (CSV/Excel/JSON/Parquet), cleaning, filtering, grouping, time-series |
| **Matplotlib** | Fine-grained control over static plots, custom axes/layouts, foundational charts |
| **Seaborn** | Quick, publication-ready statistical plots directly from Pandas DataFrames (KDE, pairplot, hue comparisons) |
| **Plotly (`plotly.express`)** | Interactive charts with hover tooltips, zooming, and web/dashboard sharing |
| **`ydata-profiling`** | Rapid automated EDA report (correlations, nulls, distributions, alerts) on a new dataset |
| **Scikit-learn (`sklearn`)** | Train-test splitting, imputation, encoding, scaling, `ColumnTransformer` pipelines & ML modeling |

---

### B. Choosing the Right Visualization

| Goal / Data Type | Best Plot to Use |
| :--- | :--- |
| Trend over time or ordered sequence | **Line Plot** (`plt.plot`, `sns.lineplot`, `px.line`) |
| Distribution of a single numerical column | **Histogram** (`sns.histplot`) or **KDE Plot** (`sns.kdeplot`) |
| Frequency count of a categorical column | **Count Plot** (`sns.countplot`) or **Bar Chart** |
| Part-to-whole proportions (few categories) | **Pie Chart** (`plt.pie`) |
| Relationship between 2 numerical columns | **Scatter Plot** (`sns.scatterplot`, `px.scatter`) or **Regplot / Jointplot** |
| Comparing a numerical metric across categories | **Bar Plot** (`sns.barplot`) or **Box / KDE Plot with `hue`** |
| Comparing 2 categorical columns | **Count Plot with `hue`** |
| Overview of all pairwise numerical relationships | **Pairplot** (`sns.pairplot`) |
| Splitting plots across category subplots | **Facet Plot** (`sns.FacetGrid` / `sns.relplot` / `sns.catplot`) |

---

### C. Handling Missing Values

| Situation | Recommended Technique |
| :--- | :--- |
| Numerical column, **normal / symmetric** distribution (no heavy outliers) | **Mean Imputation** (`SimpleImputer(strategy='mean')`) |
| Numerical column, **skewed** distribution or contains outliers | **Median Imputation** (`SimpleImputer(strategy='median')`) |
| Categorical column with few missing values | **Mode / Most Frequent Imputation** (`SimpleImputer(strategy='most_frequent')`) |
| Categorical column where missingness itself carries meaning (e.g., `Cabin`) | **Constant `"Missing"` category** + optional **Missing Indicator** (`add_indicator=True`) |

---

### D. Outlier Detection & Handling

| Distribution / Scenario | Method to Use | Action |
| :--- | :--- | :--- |
| Data is approximately **normally distributed (Gaussian)** | **Z-Score Method** ($\|z\| > 3$) | Trim or cap extreme points |
| Data is **skewed** (e.g., `Fare`, income, marks) | **IQR Method** ($Q_1 - 1.5 \times IQR$, $Q_3 + 1.5 \times IQR$) | Trim or cap values outside whiskers |
| Want to keep all rows without losing dataset size | **Winsorization / Capping** (percentile clipping, e.g., 1st–99th or 5th–95th) | Replace extremes with boundary thresholds instead of dropping rows |

---

### E. Categorical Encoding

| Feature Type | Encoder to Use | Example |
| :--- | :--- | :--- |
| **Target variable (`y`)** with class labels | `LabelEncoder` | `Survived` (`Yes`/`No` ➔ `1`/`0`) |
| **Ordinal features** (categories have a natural rank/order) | `OrdinalEncoder` | Education (`High School < BSc < MSc`), Ticket Class, Grade |
| **Nominal features** (no inherent order between categories) | `OneHotEncoder` | `Sex`, `Embarked` (`C`, `Q`, `S`), City, Color |

---

### F. Feature Scaling

| Scaler | Formula / Range | When to Use |
| :--- | :--- | :--- |
| **`StandardScaler`** | $z = \frac{x - \mu}{\sigma}$ (mean 0, std 1) | Default choice for **normally distributed** features and models like Linear/Logistic Regression, SVM, KNN, PCA, Neural Networks |
| **`MinMaxScaler`** | $x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$ (usually `[0, 1]`) | When you need bounded values (e.g., image pixels, neural networks) and **no extreme outliers** |
| **`RobustScaler`** | $x' = \frac{x - \text{median}}{IQR}$ | When the column still has **outliers or heavy skewness** (uses median & IQR instead of mean & std) |
| **`ColumnTransformer`** | Combines multiple transformers | **Always use in production/real pipelines** to apply different imputers, encoders, and scalers to different columns in one clean, leak-free step |

---

## 5. How to Set Up & Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/nafilridin18/AI-ML.git
cd AI-ML
```

### 2. Create & Activate a Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv .venv

# Activate on Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Activate on macOS / Linux
source .venv/bin/activate
```

### 3. Install Required Libraries
```bash
pip install numpy pandas matplotlib seaborn plotly scikit-learn jupyter openpyxl pyarrow ydata-profiling
```
> *Note:* `openpyxl` is needed for reading `.xlsx` files, `pyarrow` for `.parquet` files, and `ydata-profiling` for automated EDA reports (`EDA_P_2.ipynb`).

### 4. Run Python Scripts & Jupyter Notebooks
- **Run a `.py` script:**
  ```bash
  python "Python/Basic/function.py"
  ```
- **Open Jupyter Notebooks:**
  ```bash
  jupyter notebook
  ```
  Or open the folder directly in **VS Code** (with the Python & Jupyter extensions) or upload any `.ipynb` file to **Google Colab**.

> **Dataset Path Tip:** Most notebooks expect their corresponding `.csv` / `.xlsx` / `.json` / `.parquet` dataset in the **same folder** as the notebook. Run Jupyter from the notebook's folder (or update the file path if running in Google Colab).

---

## 6. Exams, Assignments & Reference Materials

The `Exam/` folder contains solved assessments and question papers up to this stage:
- `AI Programming With Python Assignment 01.pdf` & `Python_A_1_(nafilridinssbu_gmail_com).ipynb`
- `AI Programming with Python Mid Term Question.pdf` & `AI_Programming_with_Python_Mid_Term_Solution.ipynb`
- `Copy_of_Python_Final_Exam_Question.ipynb` (with `school_data.csv`)
- `ML_Assignment_01_ANS.ipynb`

Root-level reference PDFs:
- `AI ML Outline.pdf` — Full curriculum outline
- `AI_ML_Journey.pdf` — Overall AI/ML roadmap
- `Phitron AI_ML Student Instruction.pdf` — Course guidelines

---

*Maintained by **Nafil Ridin** — continuously updated as I progress into Machine Learning Algorithms, Deep Learning, and AI projects.*
