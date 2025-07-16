def main():
    height, weight = map(float, input("Enter your High and Weight : ").split())
    bmi = weight / (height ** 2)

    if bmi < 18.50:
        print("Less Weight")
    elif 18.50 <= bmi < 23:
        print("Normal Weight")
    elif 23 <= bmi < 25:
        print("More than Normal Weight")
    elif 25 <= bmi < 30:
        print("Getting Fat")
    else:
        print("Fat")


if __name__ == "__main__":
    main()