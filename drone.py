import math

class Drone:
    def __init__(self, drone_id, x, z):
        self.id = drone_id
        self.x = x
        self.z = z

    def move_towards(self, target_x, target_z, step=0.1):
        self.x += step * (target_x - self.x)
        self.z += step * (target_z - self.z)

    def position(self):
        return (round(self.x, 2), round(self.z, 2))


# Create master drones
master1 = Drone(1, 0, 0)
master2 = Drone(2, 10, 0)

# Target points
target1 = (20, 20)
target2 = (-20, 20)

# Create slave drones (5 for each master)
slaves1 = [Drone(i + 1, master1.x + i, master1.z - i) for i in range(5)]
slaves2 = [Drone(i + 6, master2.x - i, master2.z - i) for i in range(5)]

# Simulation loop
for step in range(20):
    master1.move_towards(*target1)
    master2.move_towards(*target2)

    # Move slaves with fixed offsets
    for i in range(5):
        slaves1[i].move_towards(master1.x + i, master1.z - i)
        slaves2[i].move_towards(master2.x - i, master2.z - i)

    print(f"Step {step + 1}")
    print("Master 1:", master1.position())
    print("Master 2:", master2.position())
    print("Slaves of Master 1:", [d.position() for d in slaves1])
    print("Slaves of Master 2:", [d.position() for d in slaves2])
    print("-" * 50)
