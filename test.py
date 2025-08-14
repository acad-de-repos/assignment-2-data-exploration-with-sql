import unittest
import pandas as pd
from sqlalchemy import create_engine, text
from assignment import perform_sql_eda

class TestSQLEDA(unittest.TestCase):
    def setUp(self):
        """Set up a temporary in-memory SQLite database for testing"""
        self.engine = create_engine('sqlite:///:memory:')
        self.connection = self.engine.connect()

        # Create tables
        self.connection.execute(text("""
        CREATE TABLE departments (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        );
        """))
        self.connection.execute(text("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            salary INTEGER,
            department_id INTEGER,
            FOREIGN KEY (department_id) REFERENCES departments (id)
        );
        """))

        # Insert sample data
        self.connection.execute(text("INSERT INTO departments (id, name) VALUES (1, 'IT'), (2, 'HR'), (3, 'Finance');"))
        self.connection.execute(text("""
        INSERT INTO employees (id, name, age, salary, department_id) VALUES
        (1, 'Alice', 30, 80000, 1),
        (2, 'Bob', 45, 95000, 2),
        (3, 'Charlie', 28, 72000, 1),
        (4, 'David', 52, 120000, 3),
        (5, 'Eve', 38, NULL, 1),
        (6, 'Frank', 41, 60000, 2),
        (7, 'Grace', 35, 150000, 3),
        (8, 'Henry', 48, 90000, 1);
        """))
        self.connection.commit()

    def tearDown(self):
        """Close the database connection after each test"""
        self.connection.close()

    def test_perform_sql_eda_returns_dict(self):
        """Test that the function returns a dictionary"""
        results = perform_sql_eda(self.connection)
        self.assertIsInstance(results, dict)

    def test_task_1_missing_salaries(self):
        """Test that task 1 correctly counts missing salaries"""
        results = perform_sql_eda(self.connection)
        df = results.get('task_1')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertEqual(df['missing_salaries'].iloc[0], 1)

    def test_task_2_impute_salaries(self):
        """Test that task 2 correctly imputes missing salaries"""
        results = perform_sql_eda(self.connection)
        df = results.get('task_2')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertFalse(df['salary'].isnull().any())
        # Check if the imputed salary for Eve is correct
        it_avg_salary = int((80000 + 72000 + 90000) / 3)  # Convert to int
        self.assertEqual(df.loc[df['name'] == 'Eve', 'salary'].iloc[0], it_avg_salary)

    def test_task_3_is_senior_feature(self):
        """Test that task 3 correctly creates the is_senior feature"""
        results = perform_sql_eda(self.connection)
        df = results.get('task_3')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertIn('is_senior', df.columns)
        self.assertEqual(df.loc[df['name'] == 'Bob', 'is_senior'].iloc[0], 1)
        self.assertEqual(df.loc[df['name'] == 'Alice', 'is_senior'].iloc[0], 0)

    def test_task_4_avg_salary_per_department(self):
        """Test that task 4 correctly calculates the average salary per department"""
        results = perform_sql_eda(self.connection)
        df = results.get('task_4')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertEqual(len(df), 3)
        # Check IT department average salary (excluding null)
        it_avg = (80000 + 72000 + 90000) / 3
        self.assertAlmostEqual(df.loc[df['department_name'] == 'IT', 'average_salary'].iloc[0], it_avg, places=0)

    def test_task_5_top_earner_per_department(self):
        """Test that task 5 correctly finds the top earner in each department"""
        results = perform_sql_eda(self.connection)
        df = results.get('task_5')
        self.assertIsInstance(df, pd.DataFrame)
        self.assertEqual(len(df), 3)
        # Check top earners
        self.assertEqual(df.loc[df['department_name'] == 'IT', 'name'].iloc[0], 'Henry')
        self.assertEqual(df.loc[df['department_name'] == 'HR', 'name'].iloc[0], 'Bob')
        self.assertEqual(df.loc[df['department_name'] == 'Finance', 'name'].iloc[0], 'Grace')

if __name__ == '__main__':
    unittest.main()
