# Databricks notebook source
import os
import sys

project_root = os.path.abspath(os.path.join(os.getcwd(), "../.."))

if project_root not in sys.path:
    sys.path.append(project_root)

import urllib.request
import shutil
from datetime import datetime
from datetime import date, timezone
from dateutil.relativedelta import relativedelta
from modules.data_loader.file_downloader import download_file


# Obtains the year-month for 2 months prior to the current month in yyyy-MM format
today = datetime.strptime("2025-08-17", "%Y-%m-%d")

#two_months_ago = date.today() - relativedelta(months=2)
two_months_ago = today - relativedelta(months=2)
formatted_date = two_months_ago.strftime("%Y-%m")

# Define the local directory fir this date's data
dir_path = f"/Volumes/myctaxi/00_landing/data_sources/nyctaxi_yellow/{formatted_date}"

# Define the full path for the downloaded file
local_path = f"{dir_path}/yellow_tripdata_{formatted_date}.parquet"

try:
    # Check if the file already exists
    dbutils.fs.ls(local_path)

    # if the file already exists them set continue_downstream to no
    dbutils.jobs.taskValues.set(key="continue_downstream", value="no")
    print("File already downloaded, aborting downstream tasks")

except:
    try:
        # Construct the URL for the Parquet file corresponding to this month
        url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{formatted_date}.parquet"

        # Download the file
        download_file(url, dir_path, local_path)
        
        # Set continue_downstream to yes if the file was loaded
        dbutils.jobs.taskValues.set(key="continue_downstream", value="yes")
        print("File succesfully uploaded in current run")
    except Exception as e:
        # Set continue downstream to no if the file was not loaded
        dbutils.jobs.taskValues.set(key="continue_downstream", value="no")
        print(f"File download failed: {str(e)}")