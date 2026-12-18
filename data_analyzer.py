def check_missing_values(missing_values):
    if missing_values==0:
        return "No Missing Values"

    else:
        return "Missing Values Found"


def check_duplicate_rows(duplicate_rows):
    if duplicate_rows==0:
        return "No Duplicate Rows"

    else:
        return "Duplicate Rows Found"    

def check_data_quality(missing_values,duplicate_rows):
    if missing_values==0 and duplicate_rows==0:
        return "Good quality"

    else:
        return "Needs Improvement"  

def check_column_details(missing_by_column):
    column_quality={}

    for column_name in missing_by_column.index:
        missing_count=int(missing_by_column[column_name])

        if missing_count==0:
            column_quality[column_name]="Good"
        else:
            column_quality[column_name]="Needs Improvement"   


    return column_quality               