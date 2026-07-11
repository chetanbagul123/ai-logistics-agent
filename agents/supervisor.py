from state import LogisticsState

def supervisor(state: LogisticsState):

    print("\nSupervisor Agent")

    if state["delay_hours"] > 12:
        print("Delay detected.")
    else:
        print("No action required.")

    return state