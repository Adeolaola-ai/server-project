Server Report

Project Overview

Server Report is a beginner Python project that reads server information from a JSON file and generates an inventory report.

It checks server status, identifies servers without owner tags, detects high CPU usage, and saves high-CPU servers into a CSV file.

Features

- Reads server information from "servers.json".
- Counts running and stopped servers.
- Identifies servers missing owner tags.
- Flags servers with CPU usage of 80% or higher.
- Exports high-CPU servers into "report.csv".
- Handles missing JSON files using "try/except".

Technologies Used

- Python
- JSON
- CSV

Project Files

- "inventory.py" – Main Python program.
- "servers.json" – Input server data.
- "report.csv" – Generated report.
- "README.md" – Project documentation.

How to Run

1. Make sure Python 3 is installed.
2. Open the project folder in your terminal.
3. Run:

python3 inventory.py

The program will read the server data and generate "report.csv".

What I Learned

This project helped me practise Python variables, lists, dictionaries, loops, conditionals, functions, JSON handling, CSV handling, and error handling.
