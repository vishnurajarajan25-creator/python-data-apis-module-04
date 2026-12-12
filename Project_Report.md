# Project Report
## Student Performance Data Analysis and REST API Integration

### 1. Introduction
This project demonstrates a basic end-to-end Python data analysis workflow. A synthetic student performance dataset is loaded, cleaned, explored, and visualized. A public demo REST API is also consumed to demonstrate HTTP requests and JSON processing.

### 2. Objectives
- Load tabular data using Pandas.
- Use NumPy and Pandas for numerical analysis and manipulation.
- Identify and remove duplicate rows.
- Handle missing numeric values using median imputation.
- Create visualizations using Matplotlib and Seaborn.
- Send an HTTP GET request and process a JSON response.
- Generate a concise analysis summary.

### 3. Tools and Libraries
Python, NumPy, Pandas, Matplotlib, Seaborn, Requests, JSONPlaceholder API.

### 4. Dataset
`student_performance.csv` is a synthetic educational dataset containing student ID, name, department, attendance percentage, daily study hours, assignment score, and exam score. Missing values and one duplicate row are intentionally included for cleaning practice.

### 5. Methodology
1. Read the CSV file with `pandas.read_csv()`.
2. Inspect the data using `head()`, `info()`, and `describe()`.
3. Remove duplicate records using `drop_duplicates()`.
4. Fill missing numeric values with each column's median.
5. Use NumPy to create a simple result category.
6. Group records by department and calculate average exam scores.
7. Plot exam-score distribution and department averages.
8. Request posts from JSONPlaceholder using `requests.get()`.
9. Check the HTTP response and parse the JSON payload.
10. Save a generated summary in the reports folder.

### 6. API Details
- Method: GET
- Endpoint: `https://jsonplaceholder.typicode.com/posts`
- Expected response: JSON array of demo post objects
- Error handling: `raise_for_status()` and a request timeout are used.

### 7. Results
Run the Python script or notebook to calculate the actual summary values and create the charts. The generated summary file records the cleaned record count, average exam score, average attendance, pass rate, and number of API records returned. Results may vary if the dataset is edited or the API is unavailable.

### 8. Conclusion
The project demonstrates how Python libraries can be combined to clean, analyze, and visualize tabular data, while Requests can connect a Python program to a REST API and process JSON data. It covers the core Module 04 objectives in one reproducible workflow.

### 9. Future Improvements
- Use a larger real-world open dataset.
- Add more detailed statistical analysis.
- Build an interactive dashboard.
- Store API responses in a database.
- Add automated tests and more robust API error handling.
