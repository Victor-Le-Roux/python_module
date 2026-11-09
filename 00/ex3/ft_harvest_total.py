def ft_harvest_total():
    nombres = [0, 0, 0]
    num_day = 1
    i = 0
    while(i < 3):
        nombres[i] = int(input(f"Day {num_day} harvest: "))
        num_day += 1
        i += 1
    print(f"Total harvest: {nombres[0]+ nombres[1] + nombres[2]}")
