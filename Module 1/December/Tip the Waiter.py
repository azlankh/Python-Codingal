def total_calc(tip_perc, bill):
    total = bill*(1 + 0.01*tip_perc)
    total = round(total,2)
    print(f"Please Pay ${total}")

total_calc(1592, 100)