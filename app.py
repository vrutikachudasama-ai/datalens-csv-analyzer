
import streamlit as st
import pandas as pd

from database import (
    create_database,
    save_dataset,
    save_analysis,
    save_column_detail,
    update_quality_status
)

from data_loader import load_dataset

from data_analyzer import (
    check_missing_values,
    check_duplicate_rows,
    check_data_quality,
    check_column_details
)


# Create database if it does not exist
create_database()


# Page configuration
st.set_page_config(
    page_title="DataLens",
    page_icon="📊",
    layout="wide"
)


# Application heading
st.title("📊 DataLens")
st.write("CSV Data Analysis and Quality Checker")

st.divider()


# Dataset upload
st.header("Upload Your Dataset")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)


# Analyze button
if uploaded_file is not None:

    if st.button("Analyze Dataset"):

        with st.spinner("Analyzing your dataset..."):

            # Load dataset
            (
                dataset,
                total_rows,
                total_columns,
                missing_values,
                duplicate_rows,
                missing_by_column,
                data_types
            ) = load_dataset(uploaded_file)

            # Save dataset in database
            dataset_id = save_dataset(
                uploaded_file.name,
                total_rows,
                total_columns
            )

            # Analyze data quality
            missing_status = check_missing_values(missing_values)

            duplicate_status = check_duplicate_rows(duplicate_rows)

            quality_status = check_data_quality(
                missing_values,
                duplicate_rows
            )

            column_quality = check_column_details(missing_by_column)

            # Save analysis in database
            save_analysis(
                dataset_id,
                missing_values,
                duplicate_rows
            )

            update_quality_status(
                dataset_id,
                quality_status
            )

            save_column_detail(
                dataset_id,
                missing_by_column,
                data_types
            )

            # Store results for display
            st.session_state["analysis_results"] = {
                "dataset": dataset,
                "total_rows": total_rows,
                "total_columns": total_columns,
                "missing_values": missing_values,
                "duplicate_rows": duplicate_rows,
                "missing_status": missing_status,
                "duplicate_status": duplicate_status,
                "quality_status": quality_status,
                "missing_by_column": missing_by_column,
                "data_types": data_types,
                "column_quality": column_quality
            }

            st.success("Dataset analyzed and saved successfully!")


# Display analysis results
if "analysis_results" in st.session_state:

    results = st.session_state["analysis_results"]

    st.divider()

    st.header("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rows", results["total_rows"])

    col2.metric("Total Columns", results["total_columns"])

    col3.metric("Missing Values", int(results["missing_values"]))

    col4.metric("Duplicate Rows", int(results["duplicate_rows"]))


    # Dataset preview
    st.divider()

    st.header("Dataset Preview")

    st.dataframe(
        results["dataset"],
        use_container_width=True
    )


    # Overall quality
    st.divider()

    st.header("Data Quality Assessment")

    st.write("Missing Values:", results["missing_status"])

    st.write("Duplicate Rows:", results["duplicate_status"])

    if results["quality_status"] == "Good Quality":
        st.success("Overall Quality: Good Quality")
    else:
        st.warning("Overall Quality: Needs Improvement")


    # Column-wise analysis
    st.divider()

    st.header("Column-wise Quality Analysis")

    column_report = pd.DataFrame({
        "Column Name": results["missing_by_column"].index,
        "Data Type": results["data_types"].astype(str).values,
        "Missing Values": results["missing_by_column"].values,
        "Quality Status": list(results["column_quality"].values())
    })

    st.dataframe(
        column_report,
        use_container_width=True
    )


    # Missing values chart
    st.divider()

    st.header("Missing Values Visualization")

    st.bar_chart(
        results["missing_by_column"],
        x_label="Columns",
        y_label="Missing Values"
    )


    # Download analysis
    st.divider()

    st.header("Download Analysis")

    csv_report = column_report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Column Analysis",
        data=csv_report,
        file_name="datalens_analysis.csv",
        mime="text/csv"
    )
