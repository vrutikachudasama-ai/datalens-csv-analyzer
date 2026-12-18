import sqlite3

connection=sqlite3.connect("datalens.db")

print("DataLens database connected successfully!")

connection.close()




from database import create_database,save_dataset,save_analysis,save_column_detail,view_details,update_quality_status
from data_loader import load_dataset
from data_analyzer import check_missing_values,check_duplicate_rows,check_data_quality,check_column_details

create_database()

dataset,total_rows,total_columns,missing_values,duplicate_rows,missing_by_column,data_types=load_dataset("data/students.csv")

dataset_name="students.csv"

dataset_id=save_dataset(dataset_name,total_rows,total_columns)

save_analysis(dataset_id,missing_values,duplicate_rows)
print("Analysis saved successfully!")

missing_status=check_missing_values(missing_values)
duplicate_status=check_duplicate_rows(duplicate_rows)
quality_status=check_data_quality(missing_values,duplicate_rows)

print("Missing Status: ",missing_status)
print("Duplicate status: ",duplicate_status)
print("Overall Quality: ",quality_status)

update_quality_status(dataset_id,quality_status)
print("Quality status saved successfully!")

save_column_detail(dataset_id,missing_by_column,data_types)
print("Column details saved successfully!")

column_quality=check_column_details(missing_by_column)
print("Column Quantity: ")
for column_name,quality_status in column_quality.items():
    print(column_name, ": ", quality_status)

print("Dataset saved successfully!")
print("Dataset ID: ",dataset_id)

view_details()
