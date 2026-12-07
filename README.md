# E-Commerce Database System: Indexing and Query Performance Optimization

## Team Members

- Julie Nguyen
- Madhav Thankasala

## Project Overview

For our CS157B project, we decided to develop an E-Commerce Database System using Python and PostgreSQL. The main purpose behind this project is to have a full management system for customers, products, and order information while exploring different indexing methods to learn how it may optimize and improve database query performance. Our objective behind this project is to compare query execution times when it comes to utilizing indexes and without, along with understanding how query optimizaiton and indexing can improve database efficiency. 

## Project Features

Our project features these implementations, such as:

- View customers
- View products
- Search products by category
- View customer orders
- Calculate order totals
- View sales by category
- Create new orders
- Compare database query performance

## Technologies Used

- Python
- PostgreSQL
- Psycopg2
- Pandas
- Matplotlib
- Git and GitHub

## Database Design

Our database consists of four relational tables:

| Table | Description |
|---|---|
| customers | Stores customer information |
| products | Stores product information |
| orders | Stores customer orders |
| order_items | Stores individual products within each order |

### Database Relationships

- One customer can have many orders.
- One order can contain many order items.
- One product can appear in many order items.

### Entity-Relationship Diagram

![ER Diagram](report/er_diagram.png)

## Dataset

The database uses synthetically generated data to replicate a e-commerce business.

| Table | Number of Records |
|---|---:|
| Customers | 1,000 |
| Products | 500 |
| Orders | 100,000 |
| Order Items | 200,000 |
| Total | 301,500 |

These are actual counts that represent the original dataset before a user is able to create additional orders if needed.

## Advanced Database Concepts

The main database concepts that were investigated in this project include B-Tree indexing, Hash indexing, Query optimization, Query execution plans and Performance benchmarking. We addiitonally used 'EXPLAIN ANALYZE' from the PostgreSQL's command to view query execution plans to compare query performance across different indexing conditions.

## Installation Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/juliehnguyen01/DB157B_Final_Project.git
cd DB157B_Final_Project
```

### 2. Create a Python Environment

```bash
conda create -n ecommerce_db python=3.12
conda activate ecommerce_db
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Set Up PostgreSQL

Install PostgreSQL 17 and run the server.

Creating database:

```bash
psql -d postgres
```

```sql
CREATE DATABASE ecommerce_db;
```

To exit out of PostgreSQL:

```sql
\q
```

### 5. Setting up the Database Tables and Data

Run the following commands on a newly created, empty database:

```bash
psql -d ecommerce_db -f sql/schema.sql
psql -d ecommerce_db -f sql/sample_data.sql
psql -d ecommerce_db -f sql/views.sql
psql -d ecommerce_db -f sql/functions.sql
```
## Team Member Responsibilities

### Julie Nguyen

- Database design and schema development + Entity-Relationship diagram
- Sample data generation
- Primary and foreign key implementation
- SQL views and functions
- Python database connection

### Madhav Thankasala

- Indexing implementation
- Query optimization
- Performance benchmarking
- Query execution plan analysis
- Performance visualization

### Shared Responsibilities

- Project testing
- Final technical report
- Final presentation
- Project documentation

## Future Improvements

- Develop a GUI
- Enable users to update and cancel orders.
- Implement inventory management.
- Evaluate database performance by larger datasets.
- Explore additional query optimization techniques.