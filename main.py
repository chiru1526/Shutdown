#SHUTDOWN PROGRAM
def shutdown():
    print("1=YES")
    print("2=NO")
    ans=int(input("Do you want to Shutdown the system? "))
    if ans==1:
        print("SHUTING DOWN")
    elif ans==2:
        print("CONTINUING...")
    else:
        print("Invalid Answer.,try again")
shutdown()