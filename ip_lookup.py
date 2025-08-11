import requests
import csv

# List of IPs to check
ips = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]

# API endpoint (free)
api_url = "http://ip-api.com/json/"

# Output CSV file
output_file = "ip_info.csv"

# CSV Header
header = ["IP", "Status", "Country", "Region", "City", "ISP", "Private"]

with open(output_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(header)

    for ip in ips:
        # Check if private
        private = any([
            ip.startswith("10."),
            ip.startswith("192.168."),
            ip.startswith("172.") and 16 <= int(ip.split(".")[1]) <= 31
        ])

        # If private IP, skip API lookup
        if private:
            writer.writerow([ip, "Private IP", "-", "-", "-", "-", "Yes"])
            print(f"{ip} is a Private IP")
            continue

        # Lookup public IP
        try:
            response = requests.get(api_url + ip).json()
            if response["status"] == "success":
                writer.writerow([
                    ip,
                    "Public",
                    response["country"],
                    response["regionName"],
                    response["city"],
                    response["isp"],
                    "No"
                ])
                print(f"Checked {ip} - {response['country']}, {response['isp']}")
            else:
                writer.writerow([ip, "Error", "-", "-", "-", "-", "No"])
        except Exception as e:
            writer.writerow([ip, "Error", "-", "-", "-", "-", "No"])

print(f"\nIP information saved to {output_file}")
