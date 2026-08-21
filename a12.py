total_chores = 4
original_count = total_chores
print(f"you have {original_count} chores to finish today!\n")

completed_count = 0
chor_num = 1

while chor_num <= total_chores:
    if chor_num == 1: next_chore = "make your bed"
    elif chor_num == 2: next_chore ="feed the pet"
    elif chor_num == 3: next_chore = "take out trash"
    else:next_chore ="wash"

    answer = input(f"have you finished : {next_chore}? (yes/no):")

    if answer =="yes":
        completed_count +=1
        chor_num += 1
        print("goodm job") 
    else:
        print("do it now")


    print("chor remaning",total_chores - completed_count)
    print()

print("===all chors comp =====")
print("grate")


print("infinity loop")
test_value =0
safety_counter=0
while test_value <=0:
    print("the cordsnaver change")
    safety_counter+=1
    if safety_counter ==3:
        print ("(stoop!!!!!)")
        break
    print("\n=====chose comp=====")
    print("chors compl",original_count)
    print("chors complet",completed_count)
    print("chors remain",total_chores - completed_count)
    print("============================================================================")



