import datetime

def hello_world_today_is_friday():
    return f'Hello World! Today is {datetime.datetime.today().strftime("%A")} and it is Friday'
