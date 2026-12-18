def single_number_ii(nums):
    answer = 0
    for position in range(32):
        value = 2 ** position
        count = 0
        for num in nums:
            # Արդյո՞ք այս դիրքում գրված է 1։
            if num & value:
                count += 1

        # Երեք անգամ կրկնվող թվերից ստացված մեկերը բաժանվում են 3-ի։
        if count % 3 == 1:
            if position == 31:
                answer -= value  # Նշանի բիթի կշիռը բացասական է։
            else:
                answer += value
    return answer


if __name__ == "__main__":
    nums = [2, 2, 3, 2]
    print("Մեկ անգամ հանդիպող թիվը՝", single_number_ii(nums))
