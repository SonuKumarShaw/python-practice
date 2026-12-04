marks=[99,98,97,94,95,96,91,92,93]
for roll,marks in enumerate(marks):
    result="pass" if marks>=95 else "fail"
    print(f"Roll no{roll} -> {result}")