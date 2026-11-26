# GridWatch — BIT3360: Advanced Databases Project

**Institution:** Zambia University College of Technology  
**Course:** BIT3360: Advanced Databases  

## Group Members
* Katongo Mulenga — `2300061`
* Howard Phiri — `2410167`
* James Kazembe — `2410097`
* Bulambo Moobola — `2300065`

## Project Overview
GridWatch is a database-driven prototype designed to manage, monitor, and query system/grid records efficiently using relational database design principles, indexing, and structured queries.

## Repository Structure
* `database/` — SQL schema creation scripts (`DDL`), seed data (`DML`), and analytical queries.
* `sample_data/` — Sample JSON datasets exported from the database tables.
* `src/` — Application prototype source code connecting to the database.

## Tech Stack
* **Database:** MySQL / PostgreSQL *(keep the one you used)*
* **Application:** Python 3

## Setup & How to Run
1. **Create the Database:** Run the scripts inside `database/` in your database client to create the documents and load sample records.
2. **Configure Environment:** Copy `src/.env.example` to `src/.env` and enter your local database credentials.
3. **Install Dependencies & Run Prototype:**
   ```bash
   cd src
   pip install -r requirements.txt
   python app.py
