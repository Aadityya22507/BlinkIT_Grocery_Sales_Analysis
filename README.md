# BlinkIT Grocery Sales Analysis

**Domain:** Retail & Grocery Sales Analytics  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook

## Project overview
This project explores grocery sales records to understand sales performance across product types, outlet types and outlet locations. It follows the four objectives in the supplied Sapphire IQ project brief.

## Dataset
- File: `data/BlinkIT_Grocery_Data.xlsx`
- Rows: 8,523
- Columns: 12
- Main fields: item type, item fat content, outlet type, outlet location, item weight, sales and rating.

## Project objectives
1. Understand the business and its sales performance.
2. Check data reliability (missing values, duplicate rows and inconsistent labels).
3. Explore factors associated with better sales performance.
4. Summarize findings and provide practical recommendations.

## How to run
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the analysis:
   ```bash
   python src/blinkit_sales_analysis.py
   ```
   Run the command from the project root folder so the relative dataset path works.
5. Or open `notebooks/BlinkIT_Grocery_Sales_Analysis.ipynb` in Jupyter Notebook and run the cells in order.

## Folder structure
- `data/` – source Excel dataset
- `src/` – Python analysis script
- `notebooks/` – notebook version of the analysis
- `outputs/charts/` – charts generated from the dataset
- `outputs/` – summary tables and generated chart images
- `report/` – project report

## Data cleaning notes
The supplied dataset has missing values in `Item Weight`. The script fills those values using the column median. It also standardizes common labels in `Item Fat Content` (for example, `LF` to `Low Fat`). The original Excel file is kept unchanged in the project data folder.

## Important
The results are descriptive summaries of the supplied dataset. They show associations and differences, not proof that one feature causes higher sales.
