# medical diagnosis system

print("Medical Diagnosis Program\n")

def ask(q):
    a = input(q + " (yes/no) : ")
    if a.lower().strip() == "yes":
        return True
    else:
        return False

# I will collect symptoms here
fev = ask("Do you have fever")
cgh = ask("Are you coughing")
cold = ask("Do you have cold / running nose")
thrt = ask("Any throat pain?")
tired = ask("Feeling tired or weak?")
breath = ask("Any difficulty in breathing")
bodyp = ask("Body pain?")

# now the rules (simple, can be improved later)
illness = ""

# I’m just checking combos, nothing fancy
if fev and cgh and breath:
    illness = "Covid or lung infection"
elif fev and bodyp and tired and (not cold):
    illness = "Some viral fever or dengue maybe"
elif cold and cgh and (not fev):
    illness = "Common cold"
elif fev and cgh and thrt:
    illness = "Flu"
elif thrt and not fev:
    illness = "Throat infection"
else:
    illness = "Not sure. Symptoms don’t match."

print("\nBased on your answers, you might have:", illness)
print("Note: this is just a simple program, not a real diagnosis.")