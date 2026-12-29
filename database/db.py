
import sqlite3
import json

from pathlib import Path
from contextlib import closing


DATABASE_PATH = Path(__file__).parent / "shopping.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


class Database:

    CATEGORY_PREFIXES = {
        "drink": "D_",
        "snack": "S_",
        "food": "F_"
    }

    def get_connection(self):
        connection = sqlite3.connect(DATABASE_PATH)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    # DATABASE INITIALIZATION

    def initialize_database(self):
        with closing(self.get_connection()) as connection:
            with connection:
                with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
                    connection.executescript(file.read())

                self._migrate_products_table(connection)

    def _migrate_products_table(self, connection):
        columns = {
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(products)"
            ).fetchall()
        }

        if "price" not in columns:
            return

        if "original_price" not in columns:
            connection.execute(
                """
                ALTER TABLE products
                ADD COLUMN original_price DECIMAL(6, 2)
                NOT NULL DEFAULT 0
                """
            )

        if "current_price" not in columns:
            connection.execute(
                """
                ALTER TABLE products
                ADD COLUMN current_price DECIMAL(6, 2)
                NOT NULL DEFAULT 0
                """
            )

        connection.execute(
            """
            UPDATE products
            SET original_price = price,
                current_price = price
            WHERE original_price = 0
              AND current_price = 0
            """
        )

    def initialize_personalities(self):
        from generators.personality_generator import PERSONALITIES

        with closing(self.get_connection()) as connection:
            with connection:
                for personality_name in PERSONALITIES:
                    connection.execute(
                        """
                        INSERT OR IGNORE INTO personalities
                        (personality_name)
                        VALUES (?)
                        """,
                        (personality_name,)
                    )

    # ID GENERATION

    def generate_id(self, connection, table, id_column):
        query = f"""
            SELECT MAX({id_column})
            FROM {table}
        """

        result = connection.execute(query).fetchone()[0]

        return 1 if result is None else result + 1

    # CUSTOMER OPERATIONS

    def generate_customer(self, name):
        with closing(self.get_connection()) as connection:
            connection.execute("BEGIN IMMEDIATE")

            customer_id = self.generate_id(
                connection, "customers", "customer_id"
            )

            connection.execute(
                """
                INSERT INTO customers
                (customer_id, customer_name)
                VALUES (?, ?)
                """,
                (customer_id, name)
            )

            connection.commit()

        return customer_id

    def get_customer(self):
        with closing(self.get_connection()) as connection:
            return connection.execute(
                """
                SELECT customer_id, customer_name
                FROM customers
                """
            ).fetchall()

    # PRODUCT OPERATIONS

    def generate_product(self, name, category, price):
        category = category.lower()

        if category not in self.CATEGORY_PREFIXES:
            raise ValueError(
                f"Unknown product category: {category}"
            )

        if price < 0:
            raise ValueError("Product price cannot be negative.")

        with closing(self.get_connection()) as connection:
            connection.execute("BEGIN IMMEDIATE")

            product_id = self.generate_id(
                connection, "products", "product_id"
            )

            connection.execute(
                """
                INSERT INTO products
                (
                    product_id,
                    product_name,
                    category,
                    original_price,
                    current_price
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (product_id, name, category, price, price)
            )

            connection.commit()

        return product_id

    def get_product(self):
        with closing(self.get_connection()) as connection:
            return connection.execute(
                """
                SELECT
                    product_id,
                    product_name,
                    category,
                    original_price,
                    current_price
                FROM products
                """
            ).fetchall()

    def update_current_price(self, product_id, current_price):
        if current_price < 0:
            raise ValueError("Current price cannot be negative.")

        with closing(self.get_connection()) as connection:
            with connection:
                connection.execute(
                    """
                    UPDATE products
                    SET current_price = ?
                    WHERE product_id = ?
                    """,
                    (current_price, product_id)
                )

    # PERSONALITY OPERATIONS

    def assign_customer_personalities(
        self, customer_id, personalities
    ):
        with closing(self.get_connection()) as connection:
            with connection:
                for personality_name in personalities:
                    connection.execute(
                        """
                        INSERT INTO customer_personalities
                        (customer_id, personality_id)
                        VALUES (
                            ?,
                            (
                                SELECT personality_id
                                FROM personalities
                                WHERE personality_name = ?
                            )
                        )
                        """,
                        (customer_id, personality_name)
                    )

    def get_customer_personalities(self, customer_id):
        with closing(self.get_connection()) as connection:
            return connection.execute(
                """
                SELECT personalities.personality_name
                FROM customer_personalities
                JOIN personalities
                    ON customer_personalities.personality_id =
                       personalities.personality_id
                WHERE customer_personalities.customer_id = ?
                """,
                (customer_id,)
            ).fetchall()

    # CONDITION OPERATIONS

    def create_condition(
        self,
        condition_type,
        scope,
        parameters,
        targets=None
    ):
        scope = scope.lower()
        condition_type = condition_type.lower()

        if scope not in ("product", "market", "customer"):
            raise ValueError("Invalid condition scope.")

        targets = targets or []

        if scope == "product" and not targets:
            raise ValueError("Product conditions need product IDs.")

        if scope == "customer" and not targets:
            raise ValueError("Customer conditions need customer IDs.")

        if scope == "market" and targets:
            raise ValueError("Market conditions do not need target IDs.")

        with closing(self.get_connection()) as connection:
            connection.execute("BEGIN IMMEDIATE")

            result = connection.execute(
                """
                SELECT condition_type_id
                FROM condition_types
                WHERE type_name = ?
                """,
                (condition_type,)
            ).fetchone()

            if result is None:
                raise ValueError(
                    f"Unknown condition type: {condition_type}"
                )

            condition_type_id = result[0]

            if scope == "product" and condition_type in ("discount", "bogo"):
                for product_id in targets:
                    existing = connection.execute(
                        """
                        SELECT 1
                        FROM conditions
                        JOIN condition_targets
                            ON conditions.condition_id = condition_targets.condition_id
                        WHERE conditions.condition_type_id = ?
                        AND conditions.scope = 'product'
                        AND conditions.is_active = 1
                        AND condition_targets.target_type = 'product'
                        AND condition_targets.product_id = ?
                    LIMIT 1
                    """,
                    (condition_type_id, product_id)
                ).fetchone()

                if existing:
                    raise ValueError(
                        f"An active {condition_type} already exists "
                        f"for product {product_id}."
                    )

            cursor = connection.execute(
                """
                INSERT INTO conditions
                (condition_type_id, scope)
                VALUES (?, ?)
                """,
                (condition_type_id, scope)
            )

            condition_id = cursor.lastrowid

            if scope == "market":
                connection.execute(
                    """
                    INSERT INTO condition_targets
                    (condition_id, target_type)
                    VALUES (?, 'market')
                    """,
                    (condition_id,)
                )

            else:
                target_column = (
                    "product_id"
                    if scope == "product"
                    else "customer_id"
                )

                for target_id in targets:
                    connection.execute(
                        f"""
                        INSERT INTO condition_targets
                        (condition_id, target_type, {target_column})
                        VALUES (?, ?, ?)
                        """,
                        (condition_id, scope, target_id)
                    )

            for parameter_name, parameter_value in parameters.items():
                connection.execute(
                    """
                    INSERT INTO condition_parameters
                    (
                        condition_id,
                        parameter_name,
                        parameter_value,
                        value_type
                    )
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        condition_id,
                        parameter_name,
                        json.dumps(parameter_value),
                        type(parameter_value).__name__
                    )
                )

            connection.commit()

        return condition_id

    def get_conditions(self, active_only=False):
        with closing(self.get_connection()) as connection:
            query = """
                SELECT
                    conditions.condition_id,
                    condition_types.type_name,
                    conditions.scope,
                    conditions.is_active,
                    conditions.created_at
                FROM conditions
                JOIN condition_types
                    ON conditions.condition_type_id =
                       condition_types.condition_type_id
            """

            if active_only:
                query += " WHERE conditions.is_active = 1"

            rows = connection.execute(query).fetchall()

            results = []

            for row in rows:
                condition_id = row[0]

                targets = connection.execute(
                    """
                    SELECT target_type, product_id, customer_id
                    FROM condition_targets
                    WHERE condition_id = ?
                    """,
                    (condition_id,)
                ).fetchall()

                parameter_rows = connection.execute(
                    """
                    SELECT
                        parameter_name,
                        parameter_value,
                        value_type
                    FROM condition_parameters
                    WHERE condition_id = ?
                    """,
                    (condition_id,)
                ).fetchall()

                parameters = {
                    name: json.loads(value)
                    for name, value, value_type in parameter_rows
                }

                results.append({
                    "condition_id": condition_id,
                    "condition_type": row[1],
                    "scope": row[2],
                    "is_active": bool(row[3]),
                    "created_at": row[4],
                    "targets": targets,
                    "parameters": parameters
                })

            return results

    def deactivate_condition(self, condition_id):
        with closing(self.get_connection()) as connection:
            with connection:
                connection.execute(
                    """
                    UPDATE conditions
                    SET is_active = 0
                    WHERE condition_id = ?
                    """,
                    (condition_id,)
                )
