import sys

if len(sys.argv) == 2:
    system_name = sys.argv[0]
    celsius = sys.argv[1]
else:
    system_name = sys.argv[0]
    celsius = "25"

fahrenheit = (float(celsius) * 9 / 5) + 32

print(f"Celsius Temperature : {celsius} °C")
print(f"Fahrenheit Temperature : {fahrenheit:.2f} °F")
