
from earthquake import create_report

print("================================")
print("       EARTHQUAKE WATCH")
print("================================")

while True:

    location = input("\nEnter location: ")

    try:
        magnitude = float(input("Enter magnitude: "))
        depth = float(input("Enter depth (km): "))

        if not 0 <= magnitude <= 10 or depth < 0:
            print("Invalid magnitude or depth!")
            continue

        report = create_report(location, magnitude, depth)

        print("\n====== EARTHQUAKE REPORT ======")

        for key, value in report.items():
            print(key, ":", value)

        if report["Status"] == "Major":
            print("DANGER! Follow official safety instructions.")

    except ValueError:
        print("Please enter valid numbers!")

    choice = input("\nCheck another record? (yes/no): ")

    if choice.lower() != "yes":
        print("Thank you for using Earthquake Watch!")
        break
