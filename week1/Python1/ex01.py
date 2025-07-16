def main():
    print("*** Rabbit & Turtle ***")
    distance, rabbit_velocity, turtle_velocity, fly_velocity = map(float, input("Enter Input : ").split())
    time_before_meeting = - (distance) / (rabbit_velocity - turtle_velocity)
    total_distance = time_before_meeting * fly_velocity
    print(f"{total_distance:.2f}")


if __name__ == "__main__":
    main()