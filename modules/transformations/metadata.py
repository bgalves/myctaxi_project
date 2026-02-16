from pyspark.sql import DataFrame
from pyspark.sql.functions import current_timestamp

def add_processed_timestamp(df: DataFrame) -> DataFrame:
    """
    Adds a 'processed_timestamp' column to the DataFrame with the current timestamp.
    
    Parameters:
    df (DataFrame): Input DataFrame to which the timestamp column will be added.
    
    Returns:
    DataFrame: A new DataFrame with the 'processed_timestamp' column added.
    """
    return df.withColumn("processed_timestamp", current_timestamp())