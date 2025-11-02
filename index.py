def sum_cal():
    try:
        a=int(input("n-1:"))
        b=int(input("n-2:"))
        op=input("(+,-,/,*):")

        if op == "+":
            result = a+b
        elif op == "-":
            result = a-b
        elif op == "*":
            result = a*b 
        elif op == "/":
            result = a/b
        else :
            raise ValueError("Error=!")
            
        print(f":{result}")

    except Exception as e:
               
        print("error:", e )

    finally:
        print("okey")

sum_cal()