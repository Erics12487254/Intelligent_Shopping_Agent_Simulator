<div align="center">

# Intelligent_Shopping_Agent

**An intelligent customer simulation project developed for the [UniVerse Project](https://github.com/Erics12487254/UniVerse).**

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge&logo=python&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white) ![Pytest](https://img.shields.io/badge/Tested%20with-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white) ![Status](https://img.shields.io/badge/Status-Active%20Development-success?style=for-the-badge)

*Simulating realistic human shopping behavior within a dynamic market environment.*

[Purpose](#-purpose) • [How to Run](#-how-to-run) • [Architecture](#-architecture) • [Core Modules](#-core-modules) • [Features](#-current-features) • [Testing](#-testing) • [Roadmap](#-development-status--roadmap)

</div>

---

## Purpose

The purpose of this project is to develop an intelligent AI customer capable of simulating realistic human shopping behavior within a dynamic market environment.

* **Behavioral Exploration:** Examines how different customer personalities, budgets, preferences, and market conditions influence purchasing decisions.
* **Long-Term Objective:** Build adaptive customers capable of making decisions based on their environment and previous experiences.

> **Related Project:** [UniVerse](https://github.com/Erics12487254/UniVerse)

---

## How to Run

### Requirements

* **Python 3.11** or newer
* **pip**

### Installation

**1. Clone the repository**

```bash
git clone REPOSITORY_LINK
```

**2. Navigate to the project directory**

```bash
cd Intelligent_Shopping_Agent
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

*Windows PowerShell:*

```powershell
.venv\Scripts\Activate.ps1
```

*Windows Command Prompt:*

```cmd
.venv\Scripts\activate.bat
```

*macOS and Linux:*

```bash
source .venv/bin/activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
python main.py
```

### Main Menu

The database is initialized automatically when the application starts.

```text
=== Intelligent Shopping Agent ===
1. Product Management
2. Customer Management
3. Condition Management
4. Start Shopping
5. Exit
```

---

## Architecture

The project follows a modular architecture that separates persistent storage, customer representation, market logic, data generation, shopping simulations, and application operations.

<details> <summary><b> Click to expand full project directory tree</b></summary>

```text
Intelligent_Shopping_Agent/
│
├── database/
│   ├── __init__.py
│   ├── db.py
│   └── schema.sql
│
├── environment/
│   ├── __init__.py
│   ├── customer.py
│   ├── shopping_env.py
│   └── shopping_list_item.py
│
├── generators/
│   ├── __init__.py
│   ├── budget_generator.py
│   ├── personality_generator.py
│   └── shopping_list_generator.py
│
├── market/
│   ├── __init__.py
│   ├── product.py
│   ├── conditions.py
│   ├── market.py
│   ├── inventory.py
│   ├── membership.py
│   └── pricing.py
│
├── operations/
│   ├── __init__.py
│   ├── customer_operation.py
│   ├── product_operation.py
│   ├── condition_operation.py
│   └── shopping_operation.py
│
├── agent/                  # Reserved for future AI development
├── training/               # Reserved for future ML model training
├── experiments/            # Reserved for evaluation & comparisons
├── docs/
│
├── tests/
│   ├── conftest.py
│   ├── test_budget_generator.py
│   ├── test_customer.py
│   ├── test_customer_operations.py
│   ├── test_database.py
│   ├── test_market.py
│   ├── test_personality_generator.py
│   ├── test_product.py
│   ├── test_product_operations.py
│   ├── test_shopping_env.py
│   ├── test_shopping_list_generator.py
│   ├── test_shopping_list_item.py
│   └── test_shopping_operation.py
│
├── main.py
├── pytest.ini
├── requirements.txt
└── README.md
```

</details>

### Main Components

| Component | Responsibility |
| :--- | :--- |
|  **Database** | Stores customers, products, personalities, market conditions, condition targets, and parameters using SQLite. |
|  **Environment** | Represents customers and shopping-list items, evaluates purchases, and manages shopping budgets. |
|  **Generators** | Generates randomized budgets, customer personalities, shopping lists, and product quantities. |
|  **Market** | Manages products, active conditions, price calculations, and promotional information. |
|  **Operations** | Provides the interactive menus for customer, product, condition, and shopping management. |
|  **Agent** | *Reserved for future intelligent customer decision-making.* |
|  **Training** | *Reserved for future machine learning model training.* |
|  **Experiments** | *Reserved for evaluating customer behavior and comparing simulation results.* |
|  **Tests** | Verifies application functionality using pytest. |
|  **Main** | Initializes the database and manages the application menu. |

---

##  Core Modules

###  Database

Manages persistent information using SQLite:

* Database initialization using `schema.sql`
* Customer and product creation & retrieval
* Original and current product price storage
* Customer personality assignment
* Condition creation, retrieval, activation, and deactivation
* Condition target and parameter management
* Updating current product prices & migration of older price records

###  Environment

Represents the customer and shopping simulation.

* **Customer:** Holds Customer ID, Name, Personalities, Shopping list, Initial budget, and Remaining budget.
* **Shopping List Item:** Represents a product and requested quantity, supporting product ID, unit price, quantity, total price, paid quantity, free quantity, and BOGO promotional pricing.
* **Shopping Environment:** Evaluates shopping-list items against the customer's available budget, determines purchased vs. skipped items, and updates the remaining budget.

###  Generators

Creates randomized data for shopping simulations.

| Generator | Purpose |
| :--- | :--- |
| **Budget Generator** | Generates session budgets using a weighted distribution. |
| **Personality Generator** | Assigns three unique personalities from the personality catalogue. |
| **Shopping List Generator** | Selects available products and generates requested quantities. |

###  Market

Manages products and applies active market conditions.

* **Product:** Contains Product ID, Name, Category, Original price, Current price, Promotional labels, and BOGO info (when applicable).
* **Market:** Refreshes product information using active conditions (retrieves products/conditions, matches targets, calculates percentage discounts, updates prices, provides promo info, and identifies customer-specific conditions).

#### Market Conditions

| Condition | Description | Current Status |
| :--- | :--- | :--- |
| **Discount** | Reduces a product's current price by a percentage of its original price. |  Implemented |
| **BOGO** | Provides free units when the required purchase quantity is reached. |  Implemented |
| **Event** | Represents a market-wide event. |  Basic support |
| **Membership** | Represents a condition targeting specific customers. |  Eligibility & labels supported |

> **BOGO Calculation Example:** A product priced at **\$2.00** with a **Buy 2, Get 1 Free** offer produces the following totals:
>
> | Quantity | Paid Units | Free Units | Total |
> | :---: | :---: | :---: | :---: |
> | 1 | 1 | 0 | \$2.00 |
> | 2 | 2 | 0 | \$4.00 |
> | 3 | 2 | 1 | \$4.00 |
> | 4 | 3 | 1 | \$6.00 |
> | 5 | 4 | 1 | \$8.00 |
> | 6 | 4 | 2 | \$8.00 |

###  Operations

Provides the application's interactive workflows.

| Operation | Features |
| :--- | :--- |
| **Customer Management** | Create customers, view customer information, and select customers for shopping. |
| **Product Management** | Add products, validate product information, and display original and current prices. |
| **Condition Management** | Apply discounts and BOGO offers, view active conditions, and remove conditions. |
| **Shopping Operations** | Select a customer, refresh market prices, generate a shopping list, simulate purchases, and display results. |

---

##  Current Features

<details> <summary><b> Customer & Product Management</b></summary>

* **Customer Management:** Customer creation, persistent records, automatic assignment of three unique personalities, selection for shopping sessions, and info display.
* **Product Management:** Product creation, price validation, original & current price tracking, catalogue display, and supported categories (`Food`, `Drink`, `Snack`).

</details>

<details> <summary><b> Market Conditions & Rules</b></summary>

* Percentage-based product discounts & Buy X, Get Y Free promotions
* Active condition storage & deactivation
* Product-specific, customer-specific, and market-wide targeting
* Duplicate active discount/BOGO prevention for the same product
* Support for different condition types on the same product & market price refresh

| Combination | Allowed |
| :--- | :---: |
| Discount + Discount |  No |
| BOGO + BOGO |  No |
| Discount + BOGO |  Yes |
| Discount + Event |  Yes |
| BOGO + Event |  Yes |
| Multiple Market Events |  Yes |

*Removing a condition allows a new condition of the same type to be applied.*

</details>

<details> <summary><b> Shopping Simulation, Persistence & Testing</b></summary>

* **Shopping Simulation:** Randomized budgets, automatic shopping-list generation, randomized quantities, discounted pricing, BOGO calculations, budget-based purchasing, purchased/skipped lists, remaining budget calculation, and session summaries.
* **Data Persistence:** SQLite storage for customers, products, personalities, market conditions, parameters, targets, initialization, and price migrations.
* **Automated Testing:** Unit and integration testing using pytest across database, customer, product, market discount, eligibility, shopping environment, list generation, and session modules.

</details>

---

## Example Shopping Session

```text
========== Shopping Session ==========
Customer: Reka
Personalities: variety_seeker, cautious, planner
Initial Budget: $30.00

--- Shopping List ---
Potato Chips x1 - $4.90
Coca Cola x3 - $4.00
Sandwish x2 - $18.00

--- Purchased Products ---
Potato Chips x1 - $4.90
Coca Cola x3 - $4.00
Sandwish x2 - $18.00

--- Skipped Products ---
No products skipped.

Remaining Budget: $3.10
=======================================
```

*Note: Actual shopping results vary depending on randomized budgets, quantities, available products, and active conditions.*

---

## Testing

The project uses **pytest** to verify application behavior. Configuration is stored in `pytest.ini`, and database tests use temporary databases through pytest fixtures.

```bash
pytest                                  # Run all tests
pytest -v                               # Run with detailed output
pytest tests/test_market.py -v          # Run a specific test file
pytest tests/test_shopping_list_item.py -v  # Run BOGO tests
pytest -m smoke                         # Run smoke tests
pytest -m regression                    # Run regression tests
```

| Marker | Purpose |
| :--- | :--- |
| `smoke` | Verifies basic functionality. |
| `regression` | Verifies application behavior and edge cases. |
| `slow` | Identifies tests that require longer execution times. |

---

## Technologies

| Technology | Purpose |
| :--- | :--- |
| **Python** | Core application logic and shopping simulation. |
| **SQLite** | Persistent database storage. |
| **pytest** | Automated testing. |
| **SQL** | Database schema and data operations. |

---

## Development Status & Roadmap

The project is currently developing its market simulation and intelligent customer behavior foundations.

### Implemented

* \[x\] Customer & Product management
* \[x\] Personality, Budget, & Shopping-list generation
* \[x\] Market condition management (Percentage discounts & BOGO promotions)
* \[x\] Budget-based shopping simulation
* \[x\] Automated testing

### In Development

* \[ \] More detailed customer purchasing decisions
* \[ \] Expanded market events & membership benefits
* \[ \] Inventory-based availability
* \[ \] Improved shopping result explanations
* \[ \] Additional market and promotion test coverage

### Planned & Future Directions

* \[ \] **Intelligent Customer Agents:** Decision-making based on personality, budget, preferences, discounts, BOGO offers, and past experiences.
* \[ \] **Adaptive Behavior:** Adjusting behavior over time based on previous decisions and changing market conditions.
* \[ \] **Expanded Market Simulation:** Inventory availability, stock limits, events, membership benefits, dynamic pricing, and product popularity.
* \[ \] **Machine Learning:** Modeling and improving customer decisions.
* \[ \] **Experiments:** Evaluating how personalities and conditions affect spending, product selection, promo usage, budget management, and purchase frequency.
* \[ \] **UniVerse Integration:** Exploring integration with the broader UniVerse ecosystem as its architecture develops.

---

## Project Goal

> To explore how artificial intelligence can simulate realistic human purchasing behavior and develop intelligent customers capable of adapting to different market environments—establishing a modular and testable foundation for increasingly realistic shopping simulations.