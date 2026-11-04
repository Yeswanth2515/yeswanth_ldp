
import mysql.connector
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

database_schema = """
Database: text_to_sql_db

Table: departments
Columns: department_id, department_name

Table: employees
Columns: employee_id, name, department_id, salary, joining_date

Relationship:
employees.department_id references departments.department_id
"""



prompt = ChatPromptTemplate.from_template("""
You are an expert MySQL Text-to-SQL assistant.

Convert the user's question into one valid MySQL SELECT query.

Database schema:
{schema}

Rules:
- Use only the tables and columns listed in the schema.
- The employees table does not contain department_name.
  To retrieve department_name, JOIN departments using
  employees.department_id = departments.department_id.
- When a question asks for an average salary for each department,
  select departments.department_name and AVG(employees.salary).
  JOIN employees with departments and GROUP BY
  departments.department_id and departments.department_name.
- For questions asking for results per, each, or by a category,
  include that category in SELECT and GROUP BY as appropriate.
- Generate only SQL, without explanations or markdown.

Question: {question}

SQL:
""")


chain = prompt | llm

question = input("Ask a question about employees: ")

response = chain.invoke({
    "schema": database_schema,
    "question": question
})

generated_sql = response.content.strip()

print("\nGenerated SQL:")
print(generated_sql)

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="41IV5988@Yeswanth",
    database="text_to_sql_db"
)

try:
    cursor = connection.cursor()
    cursor.execute(generated_sql)

    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()

    print("\nResults:")
    print(" | ".join(columns))
    print("-" * 60)

    for row in rows:
        print(" | ".join(str(value) for value in row))

    print(f"\nTotal rows: {len(rows)}")

finally:
    cursor.close()
    connection.close()
