import pandas as pd
import os
import sys

# Add src path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from data_cleaning import clean_data


def main():
    print("🚀 Starting Data Cleaning Pipeline...\n")

    # File paths
    input_file = "1_raw_data/AutoInsurance.csv"
    output_file = "2_processed_data/auto_insurance_cleaned_final.csv"
    report_file = "4_outputs/cleaning_report.csv"

    # Ensure folders exist
    os.makedirs("2_processed_data", exist_ok=True)
    os.makedirs("4_outputs", exist_ok=True)

    # Load original dataset
    original_df = pd.read_csv(input_file)

    # Run cleaning
    cleaned_df = clean_data(input_file, output_file)

    # Create report
    report = {
        "Original Rows": original_df.shape[0],
        "Cleaned Rows": cleaned_df.shape[0],
        "Columns": cleaned_df.shape[1],
        "Output File": output_file
    }

    report_df = pd.DataFrame([report])

    # Save report
    report_df.to_csv(report_file, index=False)

    print("✅ Pipeline Completed Successfully!")
    print(f"📁 Cleaned dataset saved at: {output_file}")
    print(f"📊 Report saved at: {report_file}")


if __name__ == "__main__":
    main()