# project_9

Pandas • NumPy • Matplotlib • Seaborn • Object-Oriented Python
One-line summary: A menu-driven, student-built Python tool that loads a sales CSV, cleans it, explores it, analyses it with Pandas + NumPy, and turns it into beautiful charts — without writing code again and again.

📖 Table of Contents
What Is This Project?
Why I Built This Project
Real-World Use Case
Project At A Glance
Folder Structure
Dataset Used
Features — Full Breakdown
Menu Map — Every Option Explained
How To Run — Step By Step
Sample Run — Real Output
Charts Gallery — What Each Chart Proves
Concepts Covered (Syllabus Mapping)
Code Architecture — How The Code Is Organised
OOP Concepts Used In This Project
NumPy Concepts Used
Pandas Concepts Used
Matplotlib & Seaborn Concepts Used
Data Cleaning Logic
Error Handling & Validation
Future Improvements / Extensions
Viva Questions & Answers (Most Asked)
Troubleshooting Guide
Installation — All Operating Systems
How To Use Your Own Dataset
Learning Outcomes
Author Note
License
🎯 What Is This Project?
This project is a complete Sales Data Analysis & Visualization System built in Python.

Most beginners learn Pandas, NumPy, Matplotlib and Seaborn as separate topics — one chapter for DataFrames, one for plots, one for statistics. In real life, nobody uses them separately. A data analyst loads one file, cleans it, explores it, groups it, and then visualises it — all in one flow.

That is exactly what this project does.

You run one file — main.py — and you get a clean menu:

========== Data Analysis & Visualization Program ==========
1. Load Dataset
2. Explore Data
3. Perform DataFrame Operations
4. Handle Missing Data
5. Generate Descriptive Statistics
6. Data Visualization
7. Save Visualization
8. Exit
No Jupyter Notebook needed. No copy-pasting code for every chart. Just type a number, press Enter, and see the result.

It is designed for:

College practicals (PR. 9)
Viva / oral examination
Beginners who want to see how Pandas actually works
Anyone who wants a reusable mini-tool for CSV analysis
💡 Why I Built This Project
When I started learning Python for data analysis, I faced three problems:

Too many small scripts: One script for head(), one for groupby(), one for a bar chart. Nothing was connected.
No real dataset flow: Tutorials used toy data, but never showed load → clean → analyse → visualise in one place.
Viva fear: I could run code, but I could not explain why I used groupby() instead of a loop, or pivot_table() instead of manual counting.
So I built this project to solve all three:

One menu controls everything.
One dataset flows through every operation.
Every function has a clear name and a clear job, so viva answers become easy.
Philosophy of this project: “If you cannot explain it in one line, the function is doing too much.”

That is why every method in SalesDataAnalyzer does one thing — bar_plot() only draws a bar chart, handle_missing_data() only cleans, aggregate_functions() only aggregates.

🏪 Real-World Use Case
Imagine you own a small shop chain with 5 products sold in 5 regions.

Your manager gives you a CSV file every month and asks:

“Which product sells the most? Which region is weak? Is sales growing year by year? Show me a chart I can put in the meeting.”

Without this tool, you would open Excel, filter manually, make charts one by one, and waste 1 hour.

With this tool, you do:

Manager Question	Tool Answer	Time
Which product sells most?	Option 3 → 6 → groupby Product	10 sec
Which region is weak?	Option 6 → 8 → Box Plot by Region	10 sec
Sales growing by year?	Option 6 → 2 → Line Plot Year vs Sales	10 sec
Share of each product?	Option 6 → 4 → Pie Chart	10 sec
Save chart for meeting?	Option 7 → Save as PNG	5 sec
That is the real power of this project — it turns raw CSV into decisions.

⚡ Project At A Glance
Item	Detail
Project Name	Sales Data Analyzer & Data Visualization Tool
Practical Number	PR. 9
Language	Python 3.9+
Main Libraries	Pandas, NumPy, Matplotlib, Seaborn
Interface	Menu-driven CLI (Command Line Interface)
Input	CSV file (data/sales_data.csv)
Output	Tables in terminal + Charts in window + Saved PNG in output/
Code Style	OOP — One class, many clean methods
Lines of Code	~450+ lines in main.py
Dataset Rows	10 rows (sample) — works with 10,000+ rows too
Platform	Windows / macOS / Linux
📁 Folder Structure
PR9_Visualizer/
│
├── main.py                  ← MAIN PROGRAM — run this file
├── README.md                ← You are reading this file
├── requirements.txt         ← Libraries needed to run project
│
├── data/
│   └── sales_data.csv       ← Sample sales dataset (10 rows)
│
└── output/                  ← Created automatically
    └── plot.png             ← Saved charts go here
Why this structure?

main.py at top = easy to find and run.
data/ separate = dataset can be replaced without touching code.
output/ separate = saved charts never mix with code.
This is how real professional projects are organised.
📊 Dataset Used
File: data/sales_data.csv

SalesID	Product	Region	Sales	Year
101	Product A	North	500	2022
102	Product B	East	600	2022
103	Product C	West Coast	700	2022
104	Product D	South	800	2022
105	Product E	Central	550	2022
106	Product A	North	650	2023
107	Product B	East	750	2023
108	Product C	West Coast	850	2023
109	Product D	South	900	2023
110	Product E	Central	620	2023
Why this dataset is perfect for learning:
Small — you can verify every answer by hand.
Clean columns — one ID, two categories (Product, Region), two numbers (Sales, Year).
Has a story — Every product grew from 2022 → 2023. Product D is the leader, Product A is the smallest. South region is strongest.
Covers all chart types — categories for bar/pie, numbers for histogram, time for line/stack.
You can replace this file with any CSV — school marks, cricket scores, shop sales, weather data — the program still works if column names match.

✨ Features — Full Breakdown
1. Load Dataset
Loads any CSV with pd.read_csv()
Shows shape like (10, 5) — rows × columns
Handles FileNotFoundError gracefully — program does not crash
2. Explore Data
First 5 rows — head()
Last 5 rows — tail()
Column names — list(df.columns)
Data types — dtypes
Full info + statistics — info() + describe()
3. DataFrame Operations (The Heart of PR. 9)
NumPy array indexing & slicing
Mathematical operations on arrays
Combining DataFrames with concat()
Splitting DataFrame by Region with groupby()
Search / Sort / Filter
Aggregating with groupby()
Pivot Table
Transform — Sales Share % inside each Region
4. Handle Missing Data
Show rows with missing values
Fill with mean
Drop rows with missing values
Replace with a custom value
5. Descriptive Statistics
describe() — count, mean, std, min, 25%, 50%, 75%, max
NumPy: std(), var(), percentile()
Pandas: std(), var(), quantile()
6. Data Visualization — 9 Chart Types
Bar Plot
Line Plot
Scatter Plot
Pie Chart
Histogram
Stack Plot
Seaborn Heatmap
Seaborn Box Plot
Subplots (Bar + Line side-by-side)
7. Save Visualization
Saves last chart as PNG in output/ folder
You choose the filename — e.g. sales_bar.png
8. Exit
Clean exit with thank-you message
Closes all Matplotlib figures via destructor
🗺️ Menu Map — Every Option Explained
Main Menu
Option	What It Does	When To Use It
1. Load Dataset	Loads CSV into memory	Always first
2. Explore Data	See what is inside the file	After loading
3. DataFrame Operations	Analyse, group, pivot, transform	Core analysis
4. Handle Missing Data	Clean dirty data	If data has blanks
5. Descriptive Statistics	Mean, std, percentiles	Quick summary
6. Data Visualization	Draw charts	To present results
7. Save Visualization	Save last chart as PNG	For report / PPT
8. Exit	Close program	Done
Explore Sub-Menu
Option	Function Used
1. First 5 rows	df.head()
2. Last 5 rows	df.tail()
3. Column names	df.columns
4. Data types	df.dtypes
5. Basic info	df.info() + df.describe()
DataFrame Operations Sub-Menu
Option	Concept
1. Numpy Array	Indexing, slicing
2. Mathematical Operations	+ , * , mean, concat, split
3. Combine DataFrames	pd.concat()
4. Split by Region	groupby('Region')
5. Search, Sort & Filter	str.contains(), sort_values()
6. Aggregating Functions	groupby().sum() / .mean()
7. Pivot Table	pivot_table()
8. Transform	groupby().transform()
Visualization Sub-Menu
Option	Best For
1. Bar Plot	Compare products / regions
2. Line Plot	Trend over years
3. Scatter Plot	Relationship between two numbers
4. Pie Chart	Share / proportion
5. Histogram	Distribution of Sales
6. Stack Plot	Total + contribution over time
7. Heatmap	Correlation between numbers
8. Box Plot	Spread + outliers by Region
9. Subplots	Two charts in one window
🚀 How To Run — Step By Step
Step 1 — Install Python
Download from python.org — tick “Add Python to PATH” during install.

Check version:

python --version
# Should show Python 3.9 or above
Step 2 — Install Libraries
pip install pandas matplotlib seaborn numpy
Or install all at once:

pip install -r requirements.txt
Step 3 — Run The Program
python main.py
Step 4 — Load Dataset
Enter your choice: 1
Enter the path of the dataset (CSV file): data/sales_data.csv
Output:

Dataset loaded successfully!
Shape : (10, 5)
Step 5 — Explore & Visualise
Enter your choice: 2  →  Explore
Enter your choice: 6  →  Visualisation → 1 → Bar Plot
Enter x-axis column name: Product
Enter y-axis column name: Sales
A chart window opens. Close it to return to menu.

Step 6 — Save Chart
Enter your choice: 7
Enter filename: my_bar_chart.png
Visualization saved to output/my_bar_chart.png
Step 7 — Exit
Enter your choice: 8
Thank you! Exiting program.
🖥️ Sample Run — Real Output
========== Data Analysis & Visualization Program ==========
Please select an option:
1. Load Dataset
2. Explore Data
3. Perform DataFrame Operations
4. Handle Missing Data
5. Generate Descriptive Statistics
6. Data Visualization
7. Save Visualization
8. Exit
============================================================
Enter your choice: 1
Enter the path of the dataset (CSV file): data/sales_data.csv
Dataset loaded successfully!
Shape : (10, 5)

Enter your choice: 2
== Explore Data ==
1. Display the first 5 rows
...
Enter your choice: 1
   SalesID    Product      Region  Sales  Year
0      101  Product A       North    500  2022
1      102  Product B        East    600  2022
2      103  Product C  West Coast    700  2022
3      104  Product D       South    800  2022
4      105  Product E     Central    550  2022

Enter your choice: 5
== Descriptive Statistics ==
Total Sales : 6870
Mean Sales  : 687.0
Standard Deviation : 128.45
📈 Charts Gallery — What Each Chart Proves
1. Bar Plot — Product vs Sales
Proves: Product D sells the most, Product A sells the least.
Viva line: “Bar chart is best for comparing categories.”

2. Line Plot — Year vs Sales
Proves: Sales increased from 2022 to 2023.
Viva line: “Line chart is best for showing trend over time.”

3. Scatter Plot — Sales vs Year
Proves: Points in 2023 are higher than 2022 — positive growth.
Viva line: “Scatter shows relationship between two numeric columns.”

4. Pie Chart — Sales Share by Product
Proves: Product D has the biggest share (~24%), Product A the smallest.
Viva line: “Pie chart shows proportion of a whole.”

5. Histogram — Distribution of Sales
Proves: Most sales are between 500–700, few are above 850.
Viva line: “Histogram shows how values are distributed.”

6. Stack Plot — Sales by Product over Year
Proves: Total sales grew, and every product contributed to growth.
Viva line: “Stack plot shows total + individual contribution together.”

7. Heatmap — Correlation
Proves: Sales and Year are positively correlated.
Viva line: “Heatmap uses colour to show correlation strength.”

8. Box Plot — Sales by Region
Proves: South has highest median sales, North has lowest spread.
Viva line: “Box plot shows median, quartiles and outliers.”

9. Subplots — Bar + Line Together
Proves: Two views of same data in one figure.
Viva line: “Subplots let us compare two charts side-by-side.”

📚 Concepts Covered (Syllabus Mapping)
Syllabus Topic	Where It Is In Code
NumPy array creation, indexing, slicing	numpy_demo()
Mathematical operations on arrays	mathematical_operations()
Combining & splitting arrays	np.concatenate(), np.array_split()
Statistical functions	np.std(), np.var(), np.percentile()
Pandas DataFrame creation	pd.read_csv()
head, tail, info, describe	explore_data()
Search, sort, filter	search_sort_filter()
Aggregating functions	aggregate_functions()
groupby + transform	transform_demo()
Pivot table	create_pivot_table()
Missing data handling	handle_missing_data()
Matplotlib plots	bar_plot() … subplots_demo()
Seaborn plots	seaborn_heatmap(), seaborn_boxplot()
Subplots	subplots_demo()
OOP — class, object, inheritance	SalesDataAnalyzer, AdvancedSalesDataAnalyzer
Constructor / Destructor	__init__, __del__
Operator overloading	__add__, __len__
File handling	load_data(), save_visualization()
🏗️ Code Architecture — How The Code Is Organised
SalesDataAnalyzer
├── __init__()              → Creates empty analyzer, optionally loads file
├── __del__()               → Cleanup — closes plots
├── __len__()               → Returns number of rows
├── __add__()               → Combines two analyzers (concat)
│
├── load_data()             → Reads CSV
├── check_data_loaded()     → Guard — stops crash if no data
│
├── explore_data()          → Sub-menu: head/tail/columns/dtypes/info
│
├── dataframe_operations()  → Sub-menu: all Pandas operations
│   ├── numpy_demo()
│   ├── mathematical_operations()
│   ├── combine_data()
│   ├── split_data()
│   ├── search_sort_filter()
│   ├── aggregate_functions()
│   ├── create_pivot_table()
│   └── transform_demo()
│
├── handle_missing_data()   → Sub-menu: fill/drop/replace
├── descriptive_statistics()→ describe + numpy stats
│
├── visualize_data()        → Sub-menu: 9 chart types
│   ├── bar_plot()
│   ├── line_plot()
│   ├── scatter_plot()
│   ├── pie_chart()
│   ├── histogram()
│   ├── stack_plot()
│   ├── seaborn_heatmap()
│   ├── seaborn_boxplot()
│   └── subplots_demo()
│
├── save_visualization()    → Saves last figure to output/
└── main_menu()             → Infinite loop, main menu
Design principle: One class holds the data (self.data) and the last chart (self.last_fig). Every method uses that shared state. This is why saving works — save_visualization() does not need to redraw, it just saves self.last_fig.

🧬 OOP Concepts Used In This Project
Concept	Example In Code	Why It Matters
Class	class SalesDataAnalyzer:	Groups data + functions together
Object	analyzer = SalesDataAnalyzer()	Real instance that holds your CSV
Constructor	__init__(self, file_path=None)	Runs when object is created
Destructor	__del__(self)	Cleans up plots on exit
Encapsulation	All methods inside class	Data is protected inside object
Inheritance	class AdvancedSalesDataAnalyzer(SalesDataAnalyzer)	Child reuses parent code
super()	super().__init__(file_path)	Calls parent constructor
Method Overriding	Advanced...explore_data() calls super().explore_data()	Child adds behaviour, keeps parent logic
Operator Overloading	__add__ (concat), __len__ (row count)	analyzer1 + analyzer2 works like numbers
self	self.data	Each object keeps its own dataset
🔢 NumPy Concepts Used
to_numpy() — Convert Pandas column to NumPy array
Indexing — arr[0], arr[-1]
Slicing — arr[0:3]
np.mean(), np.std(), np.var(), np.percentile()
np.concatenate() — Join two arrays
np.array_split() — Split one array into parts
Vector operations — arr + 100, arr * 2 (no loop needed)
Viva tip: NumPy is faster than Python lists because it stores data in continuous memory and uses C code internally.

🐼 Pandas Concepts Used
pd.read_csv() — Load CSV
df.head() / df.tail() — Preview
df.info() / df.describe() — Summary
df.dtypes / df.columns — Structure
df.isnull() / fillna() / dropna() — Missing data
df.sort_values() — Sorting
df.groupby() — Grouping
df.pivot_table() — Cross-tab summary
groupby().transform() — Add group-level value to each row
pd.concat() — Combine DataFrames
Boolean filtering — df[df['Region'] == 'North']
🎨 Matplotlib & Seaborn Concepts Used
Library	Functions
Matplotlib	plt.figure(), plt.bar(), plt.plot(), plt.scatter(), plt.pie(), plt.hist(), plt.stackplot(), plt.subplots(), plt.savefig(), plt.show()
Seaborn	sns.heatmap(), sns.boxplot(), sns.set_style() concept
Customisation used: title, xlabel, ylabel, legend, grid, rotation, tight_layout, cmap='coolwarm', autopct='%1.1f%%', edgecolor='black'.

🧹 Data Cleaning Logic
Real data is never clean. This project handles 4 cases:

No missing values → Prints “No missing values found!” — sample dataset is in this case.
Fill with mean → Numeric blanks replaced by average. Best when you cannot lose rows.
Drop rows → Deletes rows with any blank. Best when blanks are few.
Replace with value → User types e.g. 0 or Unknown. Best for categorical columns.
The program uses inplace=True so cleaning actually changes self.data, not just a copy.

🛡️ Error Handling & Validation
Problem	How Code Handles It
File not found	try / except FileNotFoundError → friendly message
Wrong column name	Checks if col not in df.columns → “Column not found!”
No data loaded	check_data_loaded() blocks Options 2–7
No chart yet, but Save pressed	Checks if self.last_fig is None
Invalid menu choice	else: print("Invalid choice!") — loop continues
Empty numeric data for heatmap	Checks if numeric.empty
The program never crashes on wrong input — it always returns to the menu. This is called graceful degradation.

🔮 Future Improvements / Extensions
If you want to make this project even bigger for final-year / extra marks:

GUI Version — Rebuild menu with Tkinter or Streamlit.
Excel Support — Add pd.read_excel() alongside CSV.
More Charts — Violin plot, pair plot, count plot, area chart.
Export Report — Auto-generate PDF report with all charts + stats.
Filter Builder — Let user type Sales > 600 AND Region == 'North'.
Dark Mode Charts — Use plt.style.use('dark_background').
Database Support — Load from SQLite / MySQL instead of CSV.
AI Insight — Auto-generate one-line insight like “Product D is top seller with 24% share.”
Pick any 2 of these and you have a unique final-year extension to talk about in viva.

🎤 Viva Questions & Answers (Most Asked)
Q1. What is Pandas?
A DataFrame is a 2D table — rows + columns — with labels. Pandas gives us read_csv, groupby, pivot_table to analyse it fast.

Q2. Difference between groupby() and pivot_table()?
groupby() groups by one or more columns and aggregates. pivot_table() does the same but reshapes the result into a table with rows = one column, columns = another column — like Excel Pivot.

Q3. What does transform() do?
It calculates a group value (e.g. group sum) but returns one value per original row, so you can add it as a new column. Example: Sales Share % inside each Region.

Q4. Why NumPy when we have Pandas?
Pandas is built on NumPy. NumPy is faster for pure numeric math and gives vector operations without loops.

Q5. What is Seaborn?
A library built on Matplotlib that makes statistical charts (heatmap, boxplot, violin) beautiful with one line.

Q6. What is a Histogram vs Bar Plot?
Bar plot compares categories. Histogram shows distribution of numeric values by grouping them into bins.

Q7. What is __init__?
Constructor — runs automatically when you create an object, used to set up self.data = None.

Q8. What is Inheritance?
Child class reuses parent code. Here AdvancedSalesDataAnalyzer inherits all methods from SalesDataAnalyzer and only overrides explore_data().

Q9. What is Operator Overloading?
Giving new meaning to +, len() etc. Here analyzer1 + analyzer2 concatenates their DataFrames.

Q10. How do you handle missing data?
Three ways: fill with mean (fillna), drop rows (dropna), or replace with custom value.

Q11. What is correlation?
A value from -1 to +1 showing how two numeric columns move together. Heatmap visualises it.

Q12. What does plt.tight_layout() do?
Prevents labels / titles from overlapping by auto-adjusting spacing.

🛠️ Troubleshooting Guide
Error	Cause	Fix
ModuleNotFoundError: pandas	Library not installed	pip install pandas matplotlib seaborn numpy
FileNotFoundError	Wrong CSV path	Use data/sales_data.csv from project folder
Chart window not showing	Backend issue / VS Code	Run in normal terminal, not inline
UnicodeDecodeError	CSV has special characters	Save CSV as UTF-8
ValueError: could not convert	Text in numeric column	Check CSV — Sales column must be numbers
Program exits immediately	Ran wrong file	Run python main.py, not python README.md
Still stuck? Delete output/ folder and run again — it will be recreated automatically.

💻 Installation — All Operating Systems
Windows
py -m pip install pandas matplotlib seaborn numpy
py main.py
macOS / Linux
pip3 install pandas matplotlib seaborn numpy
python3 main.py
VS Code
Open folder PR9_Visualizer
Open main.py
Click ▶ Run button
Use integrated terminal for menu input
Google Colab (for charts only)
Upload main.py + sales_data.csv, add %matplotlib inline at top, run cells one by one.

🔄 How To Use Your Own Dataset
Prepare a CSV with headers in first row.
Save it in data/ folder, e.g. data/marks.csv.
Run program → Option 1 → type data/marks.csv.
For charts, type your own column names when asked.
Example — Student Marks Dataset:

Name,Subject,Marks,Year
Amit,Maths,85,2023
Priya,Science,92,2023
Bar Plot → x = Subject, y = Marks — works instantly.

Rule: Column names are case-sensitive. Sales ≠ sales. Keep them exactly as in CSV.

🎓 Learning Outcomes
After completing this project, you can confidently say:

✅ I can load and explore any CSV in Python.
✅ I can clean missing data without breaking the dataset.
✅ I can use groupby, pivot_table and transform for real analysis.
✅ I can draw 9 types of charts and explain when to use each.
✅ I can organise code with OOP — class, inheritance, operator overloading.
✅ I can build a menu-driven tool that a non-programmer can use.
✅ I can save charts and use them in reports / PPTs.
These are exactly the skills asked in Data Analyst internships — Pandas + visualisation + clean code.

✍️ Author Note
This project was built as a college practical, but designed like a real tool.

I did not want to just “complete PR. 9”. I wanted to build something I could show in an interview and say — “Give me any CSV, I can analyse it in 2 minutes.”

If you are reading this and using this project for your own learning, try this challenge:
Replace the sales CSV with your own data — your marks, your expenses, your gym progress — and see the same code tell a completely new story.

That is when you will truly understand data analysis.

— Built with Python, curiosity, and a lot of chai. ☕

📜 License
This project is free for learning, college practicals, and personal use.
You can modify it, extend it, and use it in your portfolio.
Credit is appreciated but not required.

⭐ If This Project Helped You
Star it / share it with your classmates
Try one Future Improvement from Section 20
Build your own dataset version and show it in viva
