import array

members = ["Ava", "Luis", "Noor", "Imani", "Ethan"]
print("Original members:", members)

members.append("Kai")
print("Updated members:", members)

for member in members:
    print(f"Member: {member} is checked in.")

meeting_info = ("Wednesday", "3:00 PM", "Room B12")
print(f"The club meets on {meeting_info[0]} at {meeting_info[1]} in {meeting_info[2]}.")

club_profile = {
    "name": "Python Study Circle",
    "president": "Noor",
    "member_count": 5,
    "campus": "Main Campus"
}
print("Club name:", club_profile["name"])
print("President:", club_profile["president"])
print("Member count:", club_profile["member_count"])
print("Campus:", club_profile["campus"])

club_profile["member_count"] = len(members)
print("Updated member count:", club_profile["member_count"])

supply_counts = array.array('i', [12, 8, 5, 20, 14])
print("Original supply counts:", supply_counts)

supply_counts.append(9)
print("Updated supply counts:", supply_counts)