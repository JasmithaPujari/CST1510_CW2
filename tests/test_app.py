import sqlite3

import pandas as pd

from app_model.records import add_record, count_records, delete_record
from app_model.schema import create_user_table
from app_model.users import generate_hash, is_valid_hash, register_user


def make_users_db():
    conn = sqlite3.connect(":memory:")   # temporary database, not your real one
    create_user_table(conn)
    return conn


def make_records_db():
    conn = sqlite3.connect(":memory:")
    df = pd.DataFrame({"country": ["Testland"], "household_kg_per_person": [50.0]})
    df.to_sql("records", conn, index=False)
    return conn


def test_correct_password_passes():
    hashed = generate_hash("password123")
    assert is_valid_hash("password123", hashed)


def test_wrong_password_fails():
    hashed = generate_hash("password123")
    assert not is_valid_hash("wrongpassword", hashed)


def test_hash_is_not_the_password():
    assert generate_hash("password123") != "password123"


def test_short_password_rejected():
    ok, message = register_user(make_users_db(), "sam", "123")
    assert not ok


def test_empty_username_rejected():
    ok, message = register_user(make_users_db(), "", "password123")
    assert not ok


def test_taken_username_rejected():
    conn = make_users_db()
    register_user(conn, "sam", "password123")
    ok, message = register_user(conn, "sam", "password123")
    assert not ok


def test_added_record_is_counted():
    conn = make_records_db()
    add_record(conn, {"country": "Newland", "household_kg_per_person": 70.0})
    assert count_records(conn) == 2


def test_delete_missing_row_returns_zero():
    assert delete_record(make_records_db(), 999) == 0
