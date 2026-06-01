# DN5.0-Upskilling

# Cognizant Digital Nurture 5.0 — Upskilling Solutions

Solutions for the DN 5.0 Upskilling program covering ANSI SQL (MySQL) and Python 3.

## Repository Structure

```
DN5.0-Upskilling/
├── README.md
├── Module_1_SQL/
│   └── Module_1_ANSI_SQL_MySQL.sql
└── Module_2_Python/
    ├── README.md
    ├── basic/          ← Q01–Q40 (Basic concepts)
    └── realtime/       ← Q41–Q55 (Real-time simulations)
```

---

## Module 1 — ANSI SQL using MySQL

**File:** `Module_1_SQL/Module_1_ANSI_SQL_MySQL.sql`

Contains:
- Schema creation for 6 tables: Users, Events, Sessions, Registrations, Feedback, Resources
- Sample data insertion
- 25 exercise queries covering JOINs, aggregations, subqueries, window logic, and more

**Run it:**
```bash
mysql -u root -p < Module_1_SQL/Module_1_ANSI_SQL_MySQL.sql
```

---

## Module 2 — Python 3

**Folder:** `Module_2_Python/`

### basic/ — Q01 to Q40
Covers: Data types, variables, math operations, user input, control flow, loops,
functions, file I/O, error handling, lists, dictionaries, tuples, sets, and OOP.

### realtime/ — Q41 to Q55
Covers: Employee management (JSON), data analysis pipeline, config manager,
CSV processor, expense tracker, API handler, calculator, shopping cart,
temperature converter, backup utility, URL shortener, gradebook, task scheduler,
inventory manager, and budget planner.

**Run any file:**
```bash
python Module_2_Python/basic/q01_hello_world.py
python Module_2_Python/realtime/q41_employee_management.py
```

**Optional dependencies:**
```bash
pip install requests tabulate matplotlib
```

---

## How to Clone & Run

```bash
git clone https://github.com/YOUR_USERNAME/DN5.0-Upskilling.git
cd DN5.0-Upskilling
python Module_2_Python/basic/q01_hello_world.py
```

---

*Submitted as part of Cognizant Digital Nurture 5.0 Upskilling Program.*