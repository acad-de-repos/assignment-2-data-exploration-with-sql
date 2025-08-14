# Data Exploration with SQL Assignment

## Problem Description

In this assignment, you will perform exploratory data analysis (EDA) and feature engineering on a dataset using SQL. Your tasks will involve cleaning data, creating new features, and calculating descriptive statistics to understand the dataset's characteristics. This assignment builds on basic SQL knowledge and introduces more advanced techniques for data preparation.

## Learning Objectives

By completing this assignment, you will learn:
- How to handle missing data using SQL
- How to create new features from existing columns
- How to perform data type conversions
- How to calculate summary statistics for different groups
- How to use Common Table Expressions (CTEs) to structure complex queries

## Setup Instructions

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Make sure you have the following packages installed:
   - pandas (>=1.3.0)
   - sqlalchemy (>=1.4.0)

## Instructions

1. Open the `assignment.py` file.
2. You will find a function definition: `perform_sql_eda(db_connection)`.
3. The function takes a database connection object as input.
4. Your tasks are to:
   *   **Task 1**: Count the number of missing values in the `salary` column.
   *   **Task 2**: Impute the missing `salary` values with the average salary of their respective departments.
   *   **Task 3**: Create a new feature called `is_senior` which is 1 if the employee's age is greater than or equal to 40, and 0 otherwise.
   *   **Task 4**: Calculate the average salary for each department.
   *   **Task 5**: Find the employee with the highest salary in each department.

## Hints

*   Use `COUNT()` and `CASE` statements for Task 1.
*   Use a subquery or a CTE to calculate the average salary per department for Task 2.
*   Use a `CASE` statement to create the new feature in Task 3.
*   Use `GROUP BY` to calculate the average salary for each department in Task 4.
*   Use window functions like `ROW_NUMBER()` or a correlated subquery to find the top earner in each department for Task 5.

## Testing Your Solution

Run the test file to verify your implementation:
```bash
python test.py
```

The tests will check:
- That your function returns a dictionary with the correct keys
- That each returned DataFrame has the expected columns and data types
- That the query results are accurate based on the test data
- That the data cleaning and feature engineering steps are correctly implemented

## Expected Output

Your function should return a dictionary of pandas DataFrames, where each key is the task number (e.g., 'task_1', 'task_2', etc.) and the value is the resulting DataFrame from the corresponding SQL query.

## Sample Data Format

The database will contain two tables: `employees` and `departments`.

### `employees` table:
- `id` (INTEGER, PRIMARY KEY)
- `name` (TEXT)
- `age` (INTEGER)
- `salary` (INTEGER)
- `department_id` (INTEGER, FOREIGN KEY)

### `departments` table:
- `id` (INTEGER, PRIMARY KEY)
- `name` (TEXT)

## Troubleshooting

### Common Errors
- `DatabaseError: execution failed on statement`: Check your SQL syntax for errors.
- `KeyError`: Ensure your returned dictionary has the correct keys ('task_1', 'task_2', etc.).
- `AssertionError`: Your query results do not match the expected output. Double-check your logic.

## Further Exploration (Optional)

*   Explore other window functions like `RANK()` and `DENSE_RANK()`.
*   Try different imputation strategies for missing values (e.g., using the overall average salary).
*   How would you create more complex features, such as salary buckets (e.g., low, medium, high)?
*   Can you write a query to calculate the median salary for each department?

## Resources

- [SQL Data Cleaning Guide](https://www.datacamp.com/community/tutorials/sql-data-cleaning)
- [SQL Feature Engineering](https://learnsql.com/blog/feature-engineering-using-sql/)
- [SQL Window Functions](https://www.sqlshack.com/sql-window-functions/)
- [Common Table Expressions (CTEs)](https://www.sqlservertutorial.net/sql-server-basics/sql-server-cte/)
