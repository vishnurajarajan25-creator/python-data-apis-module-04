# Module 04 – Python Data & APIs

## Project: Student Performance Data Analysis and REST API Integration

This project demonstrates the Module 04 learning objectives:
- NumPy and Pandas for data analysis
- Data cleaning and manipulation
- Matplotlib and Seaborn visualizations
- REST API consumption with Python `requests`
- JSON response processing
- A complete analysis workflow and report generation

## Folder structure
```text
Module_04_Python_Data_APIs/
├── data/student_performance.csv
├── notebooks/Module_04_Python_Data_APIs.ipynb
├── src/analyze_student_performance.py
├── reports/Project_Report.pdf
├── reports/Project_Report.md
├── LinkedIn_Post.md
├── requirements.txt
└── README.md
```

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run:
   `python src/analyze_student_performance.py`

The script reads the included CSV, removes duplicates, fills missing numeric values with medians, creates summary statistics and charts, and retrieves sample JSON data from JSONPlaceholder.

## Run in Google Colab
Upload `notebooks/Module_04_Python_Data_APIs.ipynb` to Google Colab. Upload `data/student_performance.csv` when prompted, or change the notebook's `DATA_PATH` to the uploaded file location. Run all cells from top to bottom.

## Dataset note
The included student dataset is synthetic and created for educational practice. It does not contain real student records. The API example uses the public JSONPlaceholder demo endpoint (`https://jsonplaceholder.typicode.com/posts`); internet access is required for that section.

## Deliverables
- GitHub: upload this project folder to a new public or private repository.
- Google Colab: upload and run the notebook, then share its link.
- LinkedIn: use the draft in `LinkedIn_Post.md` after you have run the project and verified your outputs.

## Suggested GitHub repository name
`python-data-apis-module-04`
