def time_to_text(minutes_totales):
    if not isinstance(minutes_totales, int) or minutes_totales < 0:
        return

    heures = minutes_totales // 60
    minutes = minutes_totales % 60
    
    print(f"{heures} heures et {minutes} minutes")

time_to_text(125)
time_to_text(60)
time_to_text(45)
time_to_text(367)