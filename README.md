# FIFA World Cup 2026 Player Analysis

An interactive data analysis and visualization project that explores FIFA World Cup 2026 player performance data using Python, Pandas, Matplotlib, Seaborn, and Streamlit.

The project transforms raw football performance data into meaningful insights through statistical analysis, visualizations, and an interactive dashboard.

---

## Project Overview

The *FIFA World Cup 2026 Player Analysis* project analyzes player performance data across multiple categories, including:

* Player information
* Club information
* Tournament stages
* Attacking performance
* Passing and dribbling
* Defensive performance
* Goalkeeper statistics
* Physical performance
* Advanced performance metrics
* Tournament-level performance

The project includes both a Python-based analysis workflow and an interactive Streamlit dashboard for exploring player data.

---

## Project Objectives

The main objectives of this project are to:

* Explore and understand a football player performance dataset
* Analyze player statistics using Python
* Identify top-performing players
* Compare attacking and defensive performance
* Analyze player ratings and performance scores
* Explore relationships between different football statistics
* Create meaningful data visualizations
* Build an interactive Streamlit dashboard
* Implement player search and filtering functionality

---

## Dataset

The project uses a FIFA World Cup 2026 player performance dataset.

The dataset contains information related to:

### Player Information

* Player Name
* Club Name
* Tournament Stage

### Attacking Statistics

* Goals
* Assists
* Shots
* Shots on Target
* Key Passes
* Offsides

### Passing and Dribbling

* Passes
* Pass Accuracy
* Crosses
* Successful Crosses
* Dribbles
* Successful Dribbles

### Defensive Statistics

* Tackles
* Interceptions
* Clearances
* Blocks
* Aerial Duels Won
* Aerial Duels Lost
* Recoveries
* Defensive Actions

### Goalkeeper Statistics

* Saves
* Save Percentage
* Punches
* Clean Sheets
* Goals Conceded
* Penalty Saves

### Physical Performance

* Distance Covered
* Sprint Distance
* Top Speed
* Accelerations
* Decelerations
* Stamina Score

### Advanced Metrics

* Player Rating
* Performance Score
* Offensive Contribution
* Defensive Contribution
* Possession Impact
* Pressure Resistance
* Creativity Score
* Consistency Score
* Clutch Performance Score

### Tournament Performance

* Total Tournament Goals
* Total Tournament Assists
* Total Tournament Minutes
* Player of the Match Awards
* Tournament Rating

---

## Analysis and Visualizations

The project uses multiple data analysis and visualization techniques.

### Bar Charts

Used to compare player performance and identify top players.

### Histograms

Used to analyze the distribution of player ages and performance metrics.

### Scatter Plots

Used to analyze relationships between variables such as:

* Age and rating
* Goals and assists
* Performance score and tournament rating

###  Box Plots

Used to compare player performance distributions and identify outliers.

###  Correlation Analysis

Used to understand relationships between numerical performance metrics.

###  Filtered Data Analysis

The dashboard allows users to explore selected player records and performance data.

---

##  Streamlit Dashboard

The project includes an interactive dashboard developed using Streamlit.

The dashboard allows users to:

* View player performance data
* Search for players
* Filter player records
* Explore statistical information
* View visualizations
* Analyze player performance interactively

Run the dashboard with:

bash
streamlit run app.py


The application will open in your browser at:

text
http://localhost:8501


---

##  Player Search

The dashboard includes a player search feature based on the dataset's actual player_name column.

The search supports partial and case-insensitive matching.

For example, users can search for:

text
player


and retrieve matching player records.

If no matching player exists in the dataset, the dashboard displays an empty result.

---

##  Technologies Used

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Core programming language      |
| Pandas     | Data manipulation and analysis |
| NumPy      | Numerical computations         |
| Matplotlib | Data visualization             |
| Seaborn    | Statistical visualization      |
| Plotly     | Interactive visualization      |
| Streamlit  | Interactive dashboard          |
| Git        | Version control                |
| GitHub     | Project hosting                |
| VS Code    | Development environment        |

---

##  Project Structure

```text
FIFA-World-Cup-Player-Analysis/
│
├── data/
│   └── fifa_world_cup_2026_player_performance.csv
│
├── screenshots/
│   ├── dashboard-overview.png
│   ├── filtered-data.png
│   ├── player-overview.png
│   ├── player-search.png
│   ├── position-analysis.png
│   ├── top-players-rating.png
│   └── top-players.png
│
├── visualizations/
│   ├── 01_player_age_histogram.png
│   └── player_records_by_position.png
│
├── analysis.py
├── app.py
├── explore_data.py
├── requirements.txt
├── fifa project documentation.docx
├── .gitignore
└── README.md
```
---

###  Installation and Setup

### 1. Clone the Repository

git clone https://github.com/kashafsarfrazcs-dev/FIFA-World-Cup-Player-Analysis.git


### 2. Navigate to the Project Directory

cd FIFA-World-Cup-Player-Analysis


### 3. Create a Virtual Environment

python -m venv venv


### 4. Activate the Virtual Environment

#### Windows

venv\Scripts\activate


### 5. Install Dependencies

pip install -r requirements.txt


### 6. Run the Streamlit Dashboard

streamlit run app.py


---

##  Data Analysis Workflow

```text
1. Raw FIFA Player Dataset
          ↓
2. Data Exploration
          ↓
3. Data Cleaning and Preparation
          ↓
4. Statistical Analysis
          ↓
5. Data Visualization
          ↓
6. Interactive Streamlit Dashboard
          ↓
7. Player Performance Insights
```
---

###  Screenshots

The project includes screenshots demonstrating:

* Dashboard overview
* Player search
* Filtered player data
* Player performance overview
* Position analysis
* Top player rankings
* Player rating analysis

All screenshots are available in the:

text
screenshots/


directory.

---

##  Testing and Validation

The project was tested by:

* Running the data exploration scripts
* Checking dataset columns and data types
* Verifying player search functionality
* Testing dashboard filters
* Checking visualizations
* Testing the Streamlit application
* Resolving column-name errors
* Validating the final project structure

---


##  Learning Outcomes

Through this project, I gained practical experience in:

* Python programming
* Pandas data analysis
* Data cleaning
* Exploratory Data Analysis
* Statistical analysis
* Data visualization
* Streamlit dashboard development
* Debugging Python applications
* Project organization
* Git and GitHub
* Technical documentation

---

##  Future Improvements

Future improvements could include:

* Adding more advanced interactive filters
* Adding player comparison functionality
* Adding team-level analysis
* Adding historical World Cup comparisons
* Adding interactive Plotly charts
* Adding machine learning-based performance predictions
* Deploying the Streamlit dashboard online
* Adding more advanced football analytics

---

##  Author

*Kashaf Sarfraz*

Computer Science Student | Data Analysis Enthusiast


---

##  Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

---

##  License

This project is intended for educational and portfolio purposes.
