import pandas as pd
import numpy as np


def remove_duplicates(data):
    return data.drop_duplicates()


def cap_outliers_iqr(data, column):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1

    if IQR == 0:
        return data

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    data[column] = np.where(data[column] < lower, lower,
                            np.where(data[column] > upper, upper, data[column]))
    return data


def standardize_case(data, column):
    data[column] = data[column].str.lower()
    return data










def clean_data(input_path, output_path):
    """
    Full automated cleaning pipeline:
    - Load dataset
    - Remove duplicates
    - Cap outliers using IQR
    - Save cleaned dataset
    """
    
    import pandas as pd
    
    # Load data
    df = pd.read_csv(input_path)
    
    # Remove duplicates
    df = remove_duplicates(df)
    
    # Identify numerical columns
    numerical_cols = df.select_dtypes(include=['int64','float64']).columns
    
    # Apply outlier capping
    for col in numerical_cols:
        df = cap_outliers_iqr(df, col)
    
    # Save cleaned file
    df.to_csv(output_path, index=False)
    
    return df