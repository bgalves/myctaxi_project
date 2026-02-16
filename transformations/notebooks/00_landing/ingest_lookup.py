# Databricks notebook source
import os
import sys

project_root = os.path.abspath(os.path.join(os.getcwd(), "../.."))

if project_root not in sys.path:
    sys.path.append(project_root)

import urllib.request
import shutil
from modules.data_loader.file_downloader import download_file

try:
    # Target URL of the public csv file to download
    url = "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"

    # Open a connection to the remote URL and fetch the Parquet file as a stream
    response = urllib.request.urlopen(url)

    # Create the destination directory for storing the downloaded Parquet file
    dir_path = "/Volumes/myctaxi/00_landing/data_sources/lookup"
    os.makedirs(dir_path, exist_ok=True) 

    # Define the full local path (including filename) where the file will be saved
    local_path = f"{dir_path}/taxi_zone_lookup.csv"

    # Download the file
    download_file(url, dir_path, local_path)

    dbutils.jobs.taskValues.set(key="continue_downstream", value="yes")
    print(f"File succesfully uplaoded")

except Exception as e:
    dbutils.jobs.taskValues.set(key="continue_downstream", value="no")
    print(f"File download failed: {str(e)}")
