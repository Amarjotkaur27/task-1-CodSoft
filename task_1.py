operation = []

def overview():
    print("\noverview the operations")
    print("A.add a task")
    print("B.update a task")
    print("C.mark the task")
    print("D.exit")

def add_operation():
    to_do_list = input("enter the task you want to create")
    operation.append({"to_do_list": to_do_list, "done": False})
    print("adding done.....")
    
def update_operation():
    view_operation()
    try:
        no = input("share the task number you want to update")
        if 1 <= no <= len(operation):
          new = input("enter a new update: ")
          operation[no - 1]["to_do_list"] ="new"
          print("updation completed....")
        else:
             print(" can not update, error")
    except:
        print("invalid")

def mark_operation():
    try:
        no = int(input("enter the task number you want to mark: "))
        if 1 <= no <= len(operation):
            operation[no - 1]["done"] = True
            print("task marked as completed....")
        else:
            print("invalid/error")
    except:
        print("invalid input")

while True:
    overview()
    desired_operation = input(" choose the operation ").upper()

    if desired_operation == "A":
        add_operation()

    elif desired_operation == "B":
        update_operation()
    
    elif desired_operation == "C":
         mark_operation()
    
    elif desired_operation == "D":
        print("exiting....")
        break
    else:
        print("exit ")
