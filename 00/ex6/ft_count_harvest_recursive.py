def ft_count_harvest_recursive(harvest_day=0, total_day=None):
    if total_day is None:
        total_day = int(input("Days until harvest: "))
    if harvest_day > total_day-1:
        print("Harvest time!")
        return
    print(f"Day {harvest_day+1}")
    ft_count_harvest_recursive(harvest_day + 1, total_day)
