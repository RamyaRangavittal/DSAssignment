#write operation
with open("d:/report.txt","w") as file:
    file.write("Test case1-Passed\n")
    file.write("Test case2-Failed\n")
    file.write("Test case3-Passed\n")

#Append operation
with open("d:/report.txt","a") as file:
    file.write("Test case4-Passed\n")
    file.write("Test case5-Failed\n")
   
#Read operation
print("File content :")
passed_count=0
failed_count=0
total_tests=0

with open("d:/report.txt","r") as file:
    for line in file:
       # line=line.strip()
       # print(line)
        total_tests+=1
        if "passed" in line:
            passed_count+=1
        elif "failed" in line:
            failed_count+=1

print("\n Test summart")
print("Total test :", total_tests)
print("Passed:", passed_count)
print("Failed :", failed_count)
