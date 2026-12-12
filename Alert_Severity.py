severity = "  medium  "
alert_name = "SSH Brute Force"
ip_address = "192.0.2.20"

severity2 = "HIGH"
alert_name2 = "Mimikatz detected"
ip_address2 = "192.0.2.23"

severity3 = "  Low   "
alert_name3 = "Suspicious activity"
ip_address3 = "192.0.2.25"

clean_severity = severity.strip().upper()
clean_severity2 = severity2.strip().upper()
clean_severity3 = severity3.strip().upper()

print(f"[{clean_severity}] {alert_name} from {ip_address}")
print(f"[{clean_severity2}] {alert_name2} from {ip_address2}")
print(f"[{clean_severity3}] {alert_name3} from {ip_address3}")