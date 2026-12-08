log_path = "sample_logs/auth.log"

with open(log_path, "r") as file:
    for line in file:
        print(line.strip())