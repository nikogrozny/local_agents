import datetime
import os


def get_current_time():
    return datetime.datetime.now().isoformat()

def list_files(directory="."):
    return os.listdir(directory)

def read_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()
