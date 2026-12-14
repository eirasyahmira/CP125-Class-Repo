# Lab 04 Exercise 3: Tanks to Refill
def get_tanks_to_refill(tank_level,tank_capacity):
    below_capacity = []
    for tank in tank_level:
        if tank < tank_capacity:
            below_capasity.append(tank)
