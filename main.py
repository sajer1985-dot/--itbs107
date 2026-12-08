total_attempts = 0
successful_attempts = 0
failed_attempts = 0

ip_counts = {}
user_fail_counts = {}

#بداية الكود هنا
with open("logs.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        parts = [p.strip() for p in line.split(",")]
        date, username, ip, status = parts

        total_attempts += 1
        ip_counts[ip] = ip_counts.get(ip, 0) + 1

        if status == "SUCCESS":
            successful_attempts += 1
        elif status == "FAIL":
            failed_attempts += 1
            user_fail_counts[username] = user_fail_counts.get(username, 0) + 1


most_repeated_ip = max(ip_counts, key=ip_counts.get) if ip_counts else "None"
suspicious_users = [user for user, count in user_fail_counts.items() if count >= 3]
unique_ip_count = len(ip_counts)

##print

print(f"Total Attempts: {total_attempts}")
print(f"Successful Attempts: {successful_attempts}")
print(f"Failed Attempts: {failed_attempts}")
print(f"Most Repeated IP: {most_repeated_ip}")
print(f"Suspicious Users: {', '.join(suspicious_users) if suspicious_users else 'None'}")
print(f"Unique IP Addresses: {unique_ip_count}")