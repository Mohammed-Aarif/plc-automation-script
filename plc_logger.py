# PLC Data Logger
# Simulates reading data from a Siemens S7-1200

plc_ip = "192.168.1.1"
station_name = "JLR_L481_Inspection"

temperature = 23.5
pressure = 4.2
part_present = True

print(f"Connected to PLC: {plc_ip}")
print(f"Station: {station_name}")
print(f"Temperature: {temperature}C")
print(f"Pressure: {pressure} bar")
print(f"Part present: {part_present}")
# Alarm logging function
def log_alarm(code, description):
    print(f"ALARM {code}: {description}")

# Test alarm
if temperature > 30.0:
    log_alarm(101, "High temperature warning")
else:
    print("Temperature normal")