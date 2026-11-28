from datetime import datetime
from pathlib import Path
import os
import sys

# def write_note(file_name):
#     note_file = Path(__file__).parent / file_name
#     with open(note_file, "a", encoding="utf-8") as f:
#         f.write(f"{datetime.now()} | hello\n")

# write_note("note.log")



def write_heart_beat(log_name):
    note_file = Path(__file__).parent/log_name
    with open(note_file , "a" , encoding= "utf-8") as f:
        f.write(
            f"{datetime.now():%Y-%m-%d %H:%M:%S}|alive| "
            f"python = {sys.executable} | cwd = {os.getcwd()} \n"
        )

write_heart_beat("hearbeat.log")