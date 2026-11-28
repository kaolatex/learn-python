def uninvited_guests(invited, attendees):
    return attendees - invited

print(uninvited_guests({"Mom", "Dad"}, {"Mom", "Dad", "Stranger"}))
print(uninvited_guests({"A", "B"}, {"A"}))
