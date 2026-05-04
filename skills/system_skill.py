import os
import subprocess

def open_notepad():
    subprocess.Popen('notepad.exe')
    return "Opening Notepad."

def open_calculator():
    subprocess.Popen('calc.exe')
    return "Opening Calculator."

def lock_screen():
    os.system("rundll32.exe user32.dll,LockWorkStation")
    return "Locking the screen."

def open_cmd():
    subprocess.Popen('cmd.exe')
    return "Opening Command Prompt."

def open_explorer():
    subprocess.Popen('explorer.exe')
    return "Opening File Explorer."
