import sqlite3
import pandas as pd
import re
import os

def convert_sql_to_sqlite(sql_file, sqlite_db):
    print(f"Converting {sql_file} to {sqlite_db}...")
    
    # Remove existing DB to start fresh
    if os.path.exists(sqlite_db):
        os.remove(sqlite_db)
        
    conn = sqlite3.connect(sqlite_db)
    cursor = conn.cursor()
    
    with open(sql_file, 'r', encoding='utf-8') as f:
        sql_content = f.read()

    # 1. Remove MySQL multi-line version comments /*! ... */
    sql_content = re.sub(r'/\*!.*?\*/;?', '', sql_content, flags=re.DOTALL)
    
    # 2. Remove MySQL standard multi-line comments /* ... */
    sql_content = re.sub(r'/\*.*?\*/;?', '', sql_content, flags=re.DOTALL)
    
    # 3. Remove LOCK/UNLOCK TABLES
    sql_content = re.sub(r'LOCK TABLES.*?;', '', sql_content, flags=re.IGNORECASE)
    sql_content = re.sub(r'UNLOCK TABLES;', '', sql_content, flags=re.IGNORECASE)
    
    # 4. Remove MySQL specific table options
    sql_content = re.sub(r'ENGINE=InnoDB.*?;', ';', sql_content, flags=re.IGNORECASE)
    sql_content = re.sub(r'DEFAULT CHARSET=.*?;', ';', sql_content, flags=re.IGNORECASE)
    sql_content = re.sub(r'CHARACTER SET .*? ', ' ', sql_content, flags=re.IGNORECASE)
    
    # 5. Remove DATABASE statements
    sql_content = re.sub(r'CREATE DATABASE.*?;', '', sql_content, flags=re.IGNORECASE)
    sql_content = re.sub(r'USE `.*?`;', '', sql_content, flags=re.IGNORECASE)

    # Split by semicolon to execute
    statements = sql_content.split(';')
    success_count = 0
    fail_count = 0
    
    for statement in statements:
        stmt = statement.strip()
        if not stmt:
            continue
            
        # Basic type mapping for SQLite
        stmt = stmt.replace('int(11)', 'INTEGER')
        stmt = stmt.replace('int ', 'INTEGER ')
        stmt = stmt.replace('varchar(45)', 'TEXT')
        stmt = stmt.replace('double', 'REAL')
        stmt = stmt.replace('\\r', '') # Clean up carriage returns in strings
        
        try:
            cursor.execute(stmt)
            success_count += 1
        except Exception as e:
            # Only print errors for potentially important statements (CREATE/INSERT)
            if stmt.upper().startswith(('CREATE', 'INSERT')):
                # print(f"Error in: {stmt[:50]}... -> {e}")
                pass
            fail_count += 1
                
    conn.commit()
    
    # Verify records
    tables = ['transactions', 'markets', 'customers', 'date']
    results = {}
    for table in tables:
        try:
            cursor.execute(f"SELECT count(*) FROM {table}")
            results[table] = cursor.fetchone()[0]
        except:
            results[table] = "Error (Table missing)"
            
    conn.close()
    print(f"Finished. Success: {success_count}, Fails: {fail_count}")
    print(f"Record Counts: {results}")

if __name__ == "__main__":
    convert_sql_to_sqlite('e:/diya analytics/db_dump.sql', 'e:/diya analytics/sales.db')
