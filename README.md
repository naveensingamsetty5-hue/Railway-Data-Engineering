# 🚆 Railway Data Engineering – Data Analysis Project

## 📌 Project Overview

This project focuses on exploring, cleaning, transforming, and analyzing railway train information using Python. The main objective is to understand railway operations, identify station-wise train patterns, analyze operating days, and generate meaningful insights through data visualization.

## 🎯 Project Objectives

- Explore and understand railway datasets.
- Identify and handle missing values.
- Perform data cleaning and standardization.
- Filter and transform railway information.
- Analyze train operations by source and destination stations.
- Visualize railway operating patterns.
- Generate useful insights from the dataset.

## 🛠️ Technologies & Tools Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code
- Git & GitHub

## 📂 Dataset Description

The project uses `Railway_info.csv`, containing railway train information.

| Column Name | Description |
|---|---|
| Train_No | Unique train number |
| Train_Name | Name of the train |
| Source_Station_Name | Starting railway station |
| Destination_Station_Name | Destination railway station |
| days | Train operating day |

**Dataset Size:** 11,113 records and 5 columns.

## 📋 Tasks Completed

### Level 1: Data Exploration and Basic Operations

- Loaded the railway dataset using Pandas.
- Displayed the first 10 records.
- Inspected dataset structure and data types.
- Checked missing values.
- Calculated the total number of trains.
- Identified unique source and destination stations.
- Found the most common source and destination stations.
- Standardized station names into uppercase.

### Level 2: Data Transformation and Aggregation

- Filtered trains operating on Saturdays.
- Extracted trains starting from a selected station.
- Grouped train records by source station.
- Calculated average records per weekday.
- Created a new column to categorize operating days.

### Level 3: Advanced Data Analysis

- Analyzed train distribution throughout the week.
- Identified station-wise operating patterns.
- Compared train records across different weekdays.
- Generated analytical insights and recommendations.

### Level 4: Data Visualization and Reporting

- Created day-wise train distribution bar charts.
- Generated top source station visualizations.
- Created source-destination station heatmaps.
- Prepared analytical findings and conclusions.

## 📊 Key Findings

| Analysis | Result |
|---|---:|
| Total train records | 11,113 |
| Unique train numbers | 11,113 |
| Unique source stations | 921 |
| Unique destination stations | 924 |
| Missing values | 0 |
| Duplicate rows | 0 |
| Highest activity day | Friday |
| Friday train records | 1,649 |
| Lowest activity day | Monday |
| Monday train records | 1,503 |

## 📈 Visualizations

### 1. Train Records by Operating Day
Shows the distribution of train records across all seven days.

### 2. Top 15 Source Stations
Displays the stations with the highest number of originating train records.

### 3. Source and Destination Heatmap
Visualizes the relationship between frequently occurring source and destination stations.

## ⚙️ Installation and Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/Railway-Data-Engineering.git
```

**Step 2: Navigate to the project folder**

```bash
cd Railway-Data-Engineering
```

**Step 3: Install required libraries**

```bash
pip install pandas numpy matplotlib seaborn
```

**Step 4: Run the Python program**

```bash
python railway_data_analysis.py
```

**Step 5: View the output**

The program generates cleaned datasets, CSV summaries, and visualization images inside the `rail
