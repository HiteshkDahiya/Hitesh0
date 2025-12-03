def to_do_app():
        to_do_list = ["wake up at 6'o clock","make breakfast at 7'o clock","go to office at 8'o clock","do the lunch at 1:30","go to the music class 6'o clock","go to sports(football) at 7:30'o clock","make dinner at 9:30'o clock","sleep 11'o clock"]

        for i,x in enumerate(to_do_list,start=1):
            print(f"{i}.{x}")

        max = len(to_do_list)
        task_done = int(input("\ntask no. you catched:\n"))
        if task_done not in range(1,max+1):
            raise Exception("input does not match with task no.")
        
        not_done_list = []
        while True:
            not_done = input('Write your work You missed or write "done" if you already updated \n')
            if not_done == 'done':
                break
            try:
                if int(not_done) not in range(1,task_done+1):
                    print("task not_done is exceeds done task no.")
                else:
                    not_done_list.append(int(not_done))
            except:
                print("input error")
            

        with open("to_do.txt","w") as td:
            i = 1
            td.write(f"**Task that you have completed:\n")
            for x in range(1,task_done+1):
                if x in not_done_list:
                    continue
                else:
                    td.write(f"{i}.{to_do_list[x-1]} \n")
                    i += 1
        
            if not not_done_list:
                td.write(f"\n**Work you misssed \n All Done")
            else:
                td.write("\n**Work you misssed \n")
                j = 1
                for y in not_done_list:
                    td.write(f"{j}.{to_do_list[y-1]}\n")
                    j += 1
            
            k = 1
            td.write("\n**Upcoming Task are:\n")
            for z in range(task_done,max):
                td.write(f"{k}.{to_do_list[z]}\n")
                k += 1

        with open("to_do.txt",'r') as td:
            data = td.readlines()
        print(f"{'-'*10}List is below:")
        for x in data:
            print(x)


to_do_app()










