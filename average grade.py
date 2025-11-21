# Student={
# "name":"Rolf Smith",
# "Grade":[70 ,88 ,90,99] 

# }

def Average(Student):
    Grade=Student["Grade"]
    Average=sum(Grade)/len(Grade)
    # print(Average)
    return Average
    
# Average(Student)
print(
Average({
"name":"Rolf Smith",
"Grade":[70 ,88 ,90,99] 

})
)