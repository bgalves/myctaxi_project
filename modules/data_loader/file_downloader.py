import urllib.request
import os
import shutil


def download_file(url: str, dir_path: str, local_path: str):
    """
    Docstring for download_file
    
    :param url: Description
    :type url: str
    :param dir_path: Description
    :type dir_path: str
    :param local_path: Description
    :type local_path: str
    """

    os.makedirs(os.path.dirname(dir_path), exist_ok=True)

    with urllib.request.urlopen(url) as response, open(local_path, 'wb') as out_file:
        shutil.copyfileobj(response, out_file)