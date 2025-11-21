persons=["anna" , "rolf" , "aster"]
ages_set=[23 , 43 , 41 ]


# person_age_string={
#    persons[i]:ages_set[i]
#    for i in range(len(persons))
# }
# print(person_age_string)

zip_file=list(zip(persons,ages_set))
# print(zip_file)



for num,person in enumerate(persons ,start=1):
    print(f"{num}.{person}")