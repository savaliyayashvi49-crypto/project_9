class SalesDataAnalyzer:
    """Encapsulates all functionalities for sales data analysis."""

    def __init__(self, file_path=None):
        self.data = None
        self.last_fig = None
        if file_path:
            self.load_data(file_path)

    def __del__(self):
        # Destructor - cleanup if necessary
        self.data = None
        plt.close('all')

    def __len__(self):
        return 0 if self.data is None else len(self.data)

    def __add__(self, other):
        """Operator overloading: combine two analyzers (concat)."""
        if self.data is None:
            return other.data
        if other.data is None:
            return self.data
        return pd.concat([self.data, other.data], ignore_index=True)

    # ---------- 1. Load Dataset ----------
    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
            print(f"Shape : {self.data.shape}")
            return True
        except FileNotFoundError:
            print(f"Error: File not found - {file_path}")
        except Exception as e:
            print(f"Error loading file: {e}")
        return False

    def check_data_loaded(self):
        if self.data is None:
            print("Please load dataset first (Option 1).")
            return False
        return True

    # ---------- 2. Explore Data ----------
    def explore_data(self):
        if not self.check_data_loaded():
            return
        while True:
            print("\n== Explore Data ==")
            print("1. Display the first 5 rows")
            print("2. Display the last 5 rows")
            print("3. Display column names")
            print("4. Display data types")
            print("5. Display basic info")
            print("6. Back to Main Menu")
            ch = input("Enter your choice: ")
            if ch == "1":
                print(self.data.head())
            elif ch == "2":
                print(self.data.tail())
            elif ch == "3":
                print(list(self.data.columns))
            elif ch == "4":
                print(self.data.dtypes)
            elif ch == "5":
                print(self.data.info())
                print(self.data.describe(include='all'))
            elif ch == "6":
                break
            else:
                print("Invalid choice!")

    # ---------- 3. DataFrame Operations ----------
    def dataframe_operations(self):
        if not self.check_data_loaded():
            return
        while True:
            print("\n== Perform DataFrame Operations ==")
            print("1. Numpy Array - Indexing & Slicing")
            print("2. Mathematical Operations")
            print("3. Combine DataFrames (concat)")
            print("4. Split DataFrame by Region")
            print("5. Search, Sort & Filter")
            print("6. Aggregating Functions (groupby)")
            print("7. Pivot Table")
            print("8. Transform - Sales Share %")
            print("9. Back to Main Menu")
            ch = input("Enter your choice: ")
            if ch == "1":
                self.numpy_demo()
            elif ch == "2":
                self.mathematical_operations()
            elif ch == "3":
                self.combine_data()
            elif ch == "4":
                self.split_data()
            elif ch == "5":
                self.search_sort_filter()
            elif ch == "6":
                self.aggregate_functions()
            elif ch == "7":
                self.create_pivot_table()
            elif ch == "8":
                self.transform_demo()
            elif ch == "9":
                break
            else:
                print("Invalid choice!")

    def numpy_demo(self):
        # A. Creation, Indexing, Slicing of Numpy Arrays
        sales_arr = self.data['Sales'].to_numpy()
        print("\nNumpy Array (Sales):", sales_arr)
        print("First element [0]:", sales_arr[0])
        print("First 3 elements [0:3]:", sales_arr[0:3])
        print("Last element [-1]:", sales_arr[-1])
        print("Shape:", sales_arr.shape, "| dtype:", sales_arr.dtype)

    def mathematical_operations(self):
        # B. Mathematical Operations, Combining and Splitting Arrays
        if 'Sales' not in self.data.columns:
            print("Sales column not found!")
            return
        arr = self.data['Sales'].to_numpy(dtype=float)
        print("\nOriginal Sales:", arr)
        print("Sales + 100 :", arr + 100)
        print("Sales * 2   :", arr * 2)
        print("Sales mean  :", np.mean(arr))
        # Combine / split arrays
        combined = np.concatenate([arr[:3], arr[3:]])
        print("Combined array:", combined)
        print("Split arrays:", np.array_split(arr, 2))

    def combine_data(self, other_dataframe=None):
        if other_dataframe is None:
            print("\nCombining current data with itself (demo of concat)...")
            combined = pd.concat([self.data, self.data.head(2)], ignore_index=True)
        else:
            combined = pd.concat([self.data, other_dataframe], ignore_index=True)
        print(combined.tail(3))
        print(f"New shape: {combined.shape}")
        return combined

    def split_data(self):
        if 'Region' not in self.data.columns:
            print("Region column not found!")
            return
        print("\nSplit by Region:")
        for region, group in self.data.groupby('Region'):
            print(f"\n--- {region} ({len(group)} rows) ---")
            print(group)

    def search_sort_filter(self):
        print("\n--- Search ---")
        value = input("Enter Product name to search (e.g. Product A): ")
        print(self.data[self.data['Product'].astype(str).str.contains(value, case=False, na=False)])
        print("\n--- Sort by Sales (Descending) ---")
        print(self.data.sort_values(by='Sales', ascending=False))
        print("\n--- Filter by Region ---")
        region = input("Enter Region to filter (e.g. North): ")
        print(self.data[self.data['Region'].astype(str).str.contains(region, case=False, na=False)])

    def aggregate_functions(self):
        # C. Aggregating Functions
        print("\n--- Aggregating Functions ---")
        print("Total Sales :", self.data['Sales'].sum())
        print("Mean Sales  :", self.data['Sales'].mean())
        print("Count       :", self.data['Sales'].count())
        print("\nTotal Sales by Region (groupby):")
        print(self.data.groupby('Region')['Sales'].sum())
        print("\nMean Sales by Product (groupby):")
        print(self.data.groupby('Product')['Sales'].mean())

    def create_pivot_table(self):
        if {'Region', 'Product', 'Sales'}.issubset(self.data.columns):
            pivot = pd.pivot_table(self.data, values='Sales', index='Region',
                                    columns='Product', aggfunc='sum', fill_value=0)
            print("\n--- Pivot Table (Region x Product) ---")
            print(pivot)
            return pivot
        print("Required columns (Region, Product, Sales) not found!")
        return None

    def transform_demo(self):
        # groupby() + transform()
        self.data['Sales_Share_%'] = self.data.groupby('Region')['Sales'].transform(
            lambda x: x / x.sum() * 100)
        print("\nSales Share % within each Region added:")
        print(self.data[['Product', 'Region', 'Sales', 'Sales_Share_%']])

    # ---------- 4. Handle Missing Data ----------
    def handle_missing_data(self):
        if not self.check_data_loaded():
            return
        while True:
            print("\n== Handle Missing Data ==")
            print("1. Display rows with missing values")
            print("2. Fill missing values with mean")
            print("3. Drop rows with missing values")
            print("4. Replace missing values with a specific value")
            print("5. Back to Main Menu")
            ch = input("Enter your choice: ")
            if ch == "1":
                missing = self.data[self.data.isnull().any(axis=1)]
                if missing.empty:
                    print("No missing values found in the dataset!")
                else:
                    print(missing)
            elif ch == "2":
                self.data.fillna(self.data.mean(numeric_only=True), inplace=True)
                print("Missing values filled with mean.")
            elif ch == "3":
                before = len(self.data)
                self.data.dropna(inplace=True)
                print(f"Dropped {before - len(self.data)} rows.")
            elif ch == "4":
                val = input("Enter value to replace missing values with: ")
                self.data.fillna(val, inplace=True)
                print(f"Missing values replaced with {val}.")
            elif ch == "5":
                break
            else:
                print("Invalid choice!")

    # ---------- 5. Descriptive Statistics ----------
    def descriptive_statistics(self):
        if not self.check_data_loaded():
            return
        # D. Statistical Functions in Arrays
        print("\n== Descriptive Statistics ==")
        print(self.data.describe())
        if 'Sales' in self.data.columns:
            arr = self.data['Sales'].to_numpy(dtype=float)
            print(f"\nStandard Deviation : {np.std(arr):.2f}")
            print(f"Variance           : {np.var(arr):.2f}")
            print(f"25th Percentile    : {np.percentile(arr, 25)}")
            print(f"50th Percentile    : {np.percentile(arr, 50)}")
            print(f"75th Percentile    : {np.percentile(arr, 75)}")
            print("\nPandas: std(), var(), quantile()")
            print("std():", self.data['Sales'].std())
            print("var():", self.data['Sales'].var())
            print(self.data['Sales'].quantile([0.25, 0.5, 0.75]))

    # ---------- 6. Data Visualization ----------
    def visualize_data(self):
        if not self.check_data_loaded():
            return
        while True:
            print("\n== Data Visualization ==")
            print("1. Bar Plot")
            print("2. Line Plot")
            print("3. Scatter Plot")
            print("4. Pie Chart")
            print("5. Histogram")
            print("6. Stack Plot")
            print("7. Seaborn Heatmap")
            print("8. Seaborn Box Plot")
            print("9. Subplots (Bar + Line)")
            print("10. Back to Main Menu")
            ch = input("Enter your choice: ")
            if ch == "1":
                self.bar_plot()
            elif ch == "2":
                self.line_plot()
            elif ch == "3":
                self.scatter_plot()
            elif ch == "4":
                self.pie_chart()
            elif ch == "5":
                self.histogram()
            elif ch == "6":
                self.stack_plot()
            elif ch == "7":
                self.seaborn_heatmap()
            elif ch == "8":
                self.seaborn_boxplot()
            elif ch == "9":
                self.subplots_demo()
            elif ch == "10":
                break
            else:
                print("Invalid choice!")

    def bar_plot(self):
        x = input("Enter x-axis column name (e.g. Product): ") or "Product"
        y = input("Enter y-axis column name (e.g. Sales): ") or "Sales"
        if x not in self.data.columns or y not in self.data.columns:
            print("Column not found!"); return
        plt.figure()
        plt.bar(self.data[x].astype(str), self.data[y])
        plt.title("Bar Plot"); plt.xlabel(x); plt.ylabel(y); plt.xticks(rotation=30)
        plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Bar plot displayed successfully!")

    def line_plot(self):
        x = input("Enter x-axis column name (e.g. Year): ") or "Year"
        y = input("Enter y-axis column name (e.g. Sales): ") or "Sales"
        if x not in self.data.columns or y not in self.data.columns:
            print("Column not found!"); return
        plt.figure()
        plt.plot(self.data[x], self.data[y], marker='o')
        plt.title("Line Plot"); plt.xlabel(x); plt.ylabel(y)
        plt.grid(True); plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Line plot displayed successfully!")

    def scatter_plot(self):
        x = input("Enter x-axis column name: ") or "Sales"
        y = input("Enter y-axis column name: ") or "Year"
        if x not in self.data.columns or y not in self.data.columns:
            print("Column not found!"); return
        print("Generating scatter plot...")
        plt.figure()
        plt.scatter(self.data[x], self.data[y])
        plt.title("Scatter Plot"); plt.xlabel(x); plt.ylabel(y)
        plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Scatter plot displayed successfully!")

    def pie_chart(self):
        col = input("Enter column for pie chart (e.g. Product): ") or "Product"
        val = input("Enter values column (e.g. Sales): ") or "Sales"
        if col not in self.data.columns or val not in self.data.columns:
            print("Column not found!"); return
        grouped = self.data.groupby(col)[val].sum()
        plt.figure()
        plt.pie(grouped, labels=grouped.index, autopct='%1.1f%%')
        plt.title("Pie Chart"); plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Pie chart displayed successfully!")

    def histogram(self):
        col = input("Enter numeric column for histogram (e.g. Sales): ") or "Sales"
        if col not in self.data.columns:
            print("Column not found!"); return
        plt.figure()
        plt.hist(self.data[col].dropna(), bins=5, edgecolor='black')
        plt.title("Histogram"); plt.xlabel(col); plt.ylabel("Frequency")
        plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Histogram displayed successfully!")

    def stack_plot(self):
        # Stack Plot: Sales by Product over Year
        if not {'Year', 'Product', 'Sales'}.issubset(self.data.columns):
            print("Need Year, Product, Sales columns!"); return
        pivot = self.data.pivot_table(index='Year', columns='Product', values='Sales',
                                      aggfunc='sum', fill_value=0)
        plt.figure()
        plt.stackplot(pivot.index, *[pivot[c] for c in pivot.columns], labels=pivot.columns)
        plt.title("Stack Plot - Sales by Product over Year")
        plt.xlabel("Year"); plt.ylabel("Sales"); plt.legend(loc='upper left')
        plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Stack plot displayed successfully!")

    def seaborn_heatmap(self):
        # F. Seaborn - Heatmap
        numeric = self.data.select_dtypes(include='number')
        if numeric.empty:
            print("No numeric data for heatmap!"); return
        plt.figure()
        sns.heatmap(numeric.corr(), annot=True, cmap='coolwarm')
        plt.title("Seaborn Heatmap - Correlation")
        plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Heatmap displayed successfully!")

    def seaborn_boxplot(self):
        # F. Seaborn - Box Plot
        if 'Region' not in self.data.columns or 'Sales' not in self.data.columns:
            print("Need Region and Sales columns!"); return
        plt.figure()
        sns.boxplot(x='Region', y='Sales', data=self.data)
        plt.title("Seaborn Box Plot - Sales by Region")
        plt.tight_layout(); plt.show(); self.last_fig = plt.gcf()
        print("Box plot displayed successfully!")

    def subplots_demo(self):
        # E. Subplots
        fig, axes = plt.subplots(1, 2, figsize=(10, 4))
        axes[0].bar(self.data['Product'].astype(str), self.data['Sales'])
        axes[0].set_title("Bar Plot"); axes[0].tick_params(axis='x', rotation=30)
        axes[1].plot(self.data['Year'], self.data['Sales'], marker='o')
        axes[1].set_title("Line Plot")
        plt.tight_layout(); plt.show(); self.last_fig = fig
        print("Subplots displayed successfully!")

    # ---------- 7. Save Visualization ----------
    def save_visualization(self):
        if self.last_fig is None:
            print("No visualization created yet! Create one first (Option 6).")
            return
        os.makedirs("output", exist_ok=True)
        filename = input("Enter filename (e.g. plot.png): ") or "plot.png"
        path = os.path.join("output", filename)
        self.last_fig.savefig(path)
        print(f"Visualization saved to {path}")

    # ---------- Main Menu ----------
    def main_menu(self):
        while True:
            print("\n========== Data Analysis & Visualization Program ==========")
            print("Please select an option:")
            print("1. Load Dataset")
            print("2. Explore Data")
            print("3. Perform DataFrame Operations")
            print("4. Handle Missing Data")
            print("5. Generate Descriptive Statistics")
            print("6. Data Visualization")
            print("7. Save Visualization")
            print("8. Exit")
            print("============================================================")
            choice = input("Enter your choice: ")
            if choice == "1":
                path = input("Enter the path of the dataset (CSV file): ") or "data/sales_data.csv"
                self.load_data(path)
            elif choice == "2":
                self.explore_data()
            elif choice == "3":
                self.dataframe_operations()
            elif choice == "4":
                self.handle_missing_data()
            elif choice == "5":
                self.descriptive_statistics()
            elif choice == "6":
                self.visualize_data()
            elif choice == "7":
                self.save_visualization()
            elif choice == "8":
                print("Thank you! Exiting program.")
                break
            else:
                print("Invalid choice! Please try again.")


class AdvancedSalesDataAnalyzer(SalesDataAnalyzer):
    """Inheritance demo: extends SalesDataAnalyzer."""
    def __init__(self, file_path=None):
        super().__init__(file_path)

    def explore_data(self):
        print("[Advanced Analyzer] Using extended explore...")
        super().explore_data()


if __name__ == "__main__":
    analyzer = SalesDataAnalyzer()
    analyzer.main_menu()
