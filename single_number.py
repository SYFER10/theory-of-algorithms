def single_number(nums):
    answer = 0
    for num in nums:
        # Նույն թվի երկու օրինակ իրար հետ XOR անելիս տալիս են 0։
        answer = answer ^ num
    return answer


if __name__ == "__main__":
    nums = [4, 1, 2, 1, 2]
    print("Մեկ անգամ հանդիպող թիվը՝", single_number(nums))
