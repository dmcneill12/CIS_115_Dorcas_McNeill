def kinetic_energy(mass, velocity):
    KE = 0.5 * mass * velocity ** 2
    return KE

mass = float(input("Enter the mass : "))
velocity = float(input("Enter the velocity : "))


KE = kinetic_energy(mass, velocity)
print(f"The kinetic energy of the object is {KE:.2f} joules.")
