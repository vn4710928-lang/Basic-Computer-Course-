# 17 — Databases & SQL Fundamentals

## Database concepts
A database stores organized information. A Database Management System (DBMS) defines, queries, updates and protects that data. Relational databases organize information into tables of rows and columns.

## Relational terminology
- Table: collection of related records.
- Row: one record.
- Column: one attribute.
- Primary key: unique row identifier.
- Foreign key: reference to a key in another table.
- Constraint: rule protecting data quality.
- Index: structure that can speed up selected queries at storage/write cost.

## SQL categories
DDL defines structures (CREATE, ALTER, DROP); DML changes records (INSERT, UPDATE, DELETE); SELECT queries data; DCL manages privileges; TCL controls transactions. Exact support differs by database product.

## Example schema
~~~sql
CREATE TABLE students (
  student_id INTEGER PRIMARY KEY,
  full_name VARCHAR(100) NOT NULL,
  city VARCHAR(60)
);

CREATE TABLE results (
  result_id INTEGER PRIMARY KEY,
  student_id INTEGER NOT NULL,
  subject VARCHAR(60) NOT NULL,
  marks INTEGER CHECK (marks BETWEEN 0 AND 100),
  FOREIGN KEY (student_id) REFERENCES students(student_id)
);
~~~

## Query examples
~~~sql
SELECT full_name, city
FROM students
WHERE city = 'Delhi'
ORDER BY full_name;

SELECT student_id, AVG(marks) AS average_marks
FROM results
GROUP BY student_id
HAVING AVG(marks) >= 40;
~~~

## Joins and transactions
INNER JOIN returns matching rows. LEFT JOIN preserves every left-side row and includes matching right-side values when available. A transaction groups operations into a logical unit. ACID describes atomicity, consistency, isolation and durability.

## Security and quality
Use parameterized queries, least-privilege accounts, backups and updates. Never concatenate untrusted input into SQL. Do not store plaintext passwords; production systems need established identity practices and well-reviewed password hashing.

## Lab
Create student and marks tables with fictional records. Query students by city, calculate averages, join tables and explain primary/foreign keys.

Reference: [PostgreSQL Documentation](https://www.postgresql.org/docs/).
