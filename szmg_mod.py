# beadandó elekzdése

import datetime
import statistics
import os

def szmg_format_datetime():
    now = datetime.datetime.now()
    return now.strftime("%m/%d/%Y %H:%M:%S")

def szmg_compute_mean(numbers):
    if not  numbers:
        return None
    return statistics.mean(numbers)

def szmg_save_to_file_szmg(data, filename="szmg_output.txt"):
    directory = os.path.expanduser("~")
    path = os.path.join(directory, filename)
    with open(path, "a" , encoding="utf-8") as f:
        f.write(data + "\n")
    return path

class SZMGPerson :
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def szmg_greeting(self):
        return f"Szia, {self.name}, {self.age} éves)"
