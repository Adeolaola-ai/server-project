import json
import csv

def load_servers():
    try:
        with open("servers.json", "r") as file:
            servers = json.load(file)
        return servers

    except FileNotFoundError:
        print("Error: servers.json not found.")
        return []

def count_servers(servers):
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")

def check_owner_tags(servers):
    missing_owner = []

    for server in servers:
        if "owner" not in server["tags"]:
            missing_owner.append(server["name"])

    print(f"Missing owner tag: {', '.join(missing_owner)}")


def check_cpu(servers):
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    print(f"High CPU (80%+): {', '.join(server['name'] for server in high_cpu)}")

    return high_cpu

def save_report(high_cpu):
    fieldnames = ["name", "env", "status", "cpu"]

    with open("report.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for server in high_cpu:
            writer.writerow({field: server[field] for field in fieldnames})

    print("Report saved to report.csv")

servers = load_servers()
count_servers(servers)
check_owner_tags(servers)
high_cpu = check_cpu(servers)
save_report(high_cpu)
