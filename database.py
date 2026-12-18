import sqlite3

def create_database():

    connection=sqlite3.connect("datalens.db")

    connection.execute("PRAGMA foreign_keys = ON")

    cursor=connection.cursor()

    cursor.execute("""
CREATE TABLE IF NOT EXISTS Datasets(
    dataset_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_name TEXT NOT NULL,
    total_rows INTEGER,
    total_columns INTEGER
)
""")

    cursor.execute("""
CREATE TABLE IF NOT EXISTS Analysis(
    analysis_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_id INTEGER,
    missing_values INTEGER,
    duplicate_rows INTEGER,
    quality_status TEXT,
    FOREIGN KEY (dataset_id) REFERENCES Datasets(dataset_id)
)
""")

    cursor.execute("""
CREATE TABLE IF NOT EXISTS Column_details(
    column_id INTEGER PRIMARY KEY AUTOINCREMENT,
    dataset_id INTEGER,
    column_name TEXT,
    data_type TEXT,
    missing_count INTEGER,
    FOREIGN KEY (dataset_id) REFERENCES Datasets(dataset_id)
)
""")

    connection.commit()
    connection.close()

def save_dataset(dataset_name,total_rows,total_columns):  
    connection=sqlite3.connect("datalens.db")
    cursor=connection.cursor()

    cursor.execute("""
        INSERT INTO Datasets(dataset_name,total_rows,total_columns)
        values(?, ? , ?)
""", (dataset_name,total_rows,total_columns))

    connection.commit()

    dataset_id=cursor.lastrowid
    connection.close()
    return dataset_id

def save_analysis(dataset_id,missing_values,duplicate_rows):
    connection=sqlite3.connect("datalens.db")
    cursor=connection.cursor()

    cursor.execute("""
        INSERT INTO Analysis(dataset_id,missing_values,duplicate_rows)
        values(?, ? ,?)
""",(dataset_id,int(missing_values),int(duplicate_rows)))

    connection.commit()
    connection.close()


def update_quality_status(dataset_id,quality_status):
    connection=sqlite3.connect("datalens.db")
    cursor=connection.cursor()

    cursor.execute("""
        UPDATE Analysis 
        SET quality_status=?
        WHERE dataset_id=?  
""",(quality_status,dataset_id))    
    connection.commit()
    connection.close()


def save_column_detail(dataset_id,missing_by_column,data_types):
    connection=sqlite3.connect("datalens.db")
    cursor=connection.cursor()

    for column_name in missing_by_column.index:
        column_data_type=str(data_types[column_name])
        missing_count=int(missing_by_column[column_name])  

        cursor.execute("""
            INSERT INTO Column_details
            (dataset_id,column_name,data_type,missing_count)
            VALUES(?,?,?,?)
          """,(dataset_id,column_name,column_data_type,missing_count))

    connection.commit()
    connection.close()


def view_details():
    connection=sqlite3.connect("datalens.db")
    cursor=connection.cursor()

    cursor.execute("SELECT * FROM Datasets")
    print("Datasets:")
    print(cursor.fetchall())

    cursor.execute("SELECT * FROM Analysis")
    print("Analysis:")
    print(cursor.fetchall())

    cursor.execute("SELECT * FROM Column_details")
    print("Column details: ")
    print(cursor.fetchall())    

    connection.close()


if __name__== "__main__" :
    create_database()

    print("DataLens database and tables created successfully!")