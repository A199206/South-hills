class StreetLight:
    def __init__(self, light_id, street_name):
        self.light_id = light_id
        self.street_name = street_name
        self.is_broken = False
        self.brightness = 0

    def check_night(self, is_dark, motion):
        if self.is_broken:
            return f"❌ {self.light_id} - {self.street_name}: BROKEN! Needs fixing!"
        if is_dark:
            if motion:
                self.brightness = 100
            else:
                self.brightness = 40
            return f"💡 {self.light_id} - {self.street_name}: ON at {self.brightness}%"
        else:
            return f"🌞 {self.light_id} - {self.street_name}: OFF - daytime"

    def report_broken(self):
        self.is_broken = True
        return f"Report sent for {self.light_id} on {self.street_name} to City of Joburg."

lights = [
    StreetLight("SH-01", "Klipriver Drive"),
    StreetLight("SH-02", "South Hills Main Road"),
    StreetLight("SH-03", "Rissik Street"),
    StreetLight("SH-04", "Loch Street"),
]

print("=== SOUTH HILLS SMART STREET LIGHTS ===")
print("Helping to decrease crime by keeping streets lit\n")

choice = 0
while choice != 3:
    print("\n--- MENU ---")
    print("1. Check All Lights (Night Check)")
    print("2. Report a Broken Light")
    print("3. Exit")
    choice = int(input("Choose 1, 2 or 3: "))

    if choice == 1:
        print("\n--- NIGHT CHECK ---")
        for light in lights:
            print(light.check_night(is_dark=True, motion=True))

    elif choice == 2:
        print("\n--- REPORT BROKEN LIGHT ---")
        for light in lights:
            print(f"{light.light_id} - {light.street_name}")
        street = input("\nType the street name exactly: ")
        found = False
        for light in lights:
            if light.street_name.lower() == street.lower():
                print(light.report_broken())
                found = True
        if not found:
            print("Street not found. Try again.")

    elif choice == 3:
        print("Thank you! Stay safe South Hills.")
    else:
        print("Please choose 1, 2 or 3.")
