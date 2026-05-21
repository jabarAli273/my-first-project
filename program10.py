while True:
    print("\n1. Print Hello")
    print("2. Print Numbers")
    print("3. Exit")
    
    choice = input("Choice: ")
    
    if choice == '1':
        print("Hello")
    
    elif choice == '2':
        for i in range(1, 11):
            print(i)
            
    elif choice == '3':
        print("you are exit")
        break
        
    else:
        print("Wrong input")
