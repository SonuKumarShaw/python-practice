def Display_students(name):
    
    for roll,name in enumerate(name,start=1):
        status="topper" if roll==1 else"Students"
        print(f"roll no{roll}  {name}-> {status}")
    