import pandas as pd

def load_dataset(file_path):

    dataset=pd.read_csv(file_path)

    total_rows=dataset.shape[0]
    total_columns=dataset.shape[1]

    missing_values=dataset.isnull().sum().sum()
    missing_by_column=dataset.isnull().sum()

    duplicate_rows=dataset.duplicated().sum()
    data_types=dataset.dtypes

    return dataset,total_rows,total_columns,missing_values,duplicate_rows,missing_by_column,data_types

if __name__=="__main__":
    dataset,total_rows,total_columns,missing_values,duplicate_rows,missing_by_column,data_types=load_dataset("data/students.csv")
    print("Dataset:")
    print(dataset)

    print("Total Rows: ", total_rows)
    print("Total Columns: ",total_columns)
    print("Missing Values: ",missing_values)
    print("Duplicate Rows: ",duplicate_rows)
    print("Missing by column: ")
    print(missing_by_column)
    print("Data Types: ")
    print(data_types)



    print(dataset)