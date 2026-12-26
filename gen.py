for i in range(256):
    #print(f"{round((i-16)*1.164):4},",end="") #y
    #print(f"{round((i-128)*1.596):4}, ",end="") #cbb
    #print(f"{round((i-128)*(- 0.392)):4}, ",end="") #cbg
    #print(f"{round((i-128)*2.017):4}, ",end="") #crr
    print(f"{round((i-128)*(- 0.813)):4}, ",end="") #crg
    if (i % 10)==9: print("")