def salary(sal):
    try:
        if sal<0:
            raise ValueError("cannot be 0")
        else:
            print(sal)
            bonus=sal*0.10
            print("total",sal+bonus)
    except ValueError as e:
        print(e)