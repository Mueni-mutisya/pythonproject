# listdatastructures tz is 0, kenya 1, uganda 2, hence this  list is ordered amd has indexes that means it has numbers
# can duplicate(you can write Tanzania twice), it is mutable(changeable)
# use corner brackets
countries=["Tanzania","Kenya","Uganda"]
numbar=[1,2,3,4,5,6,7,8,9,10]
print(countries)
countries[1]="USA"
print(f"I come from {countries[1]}")
print(f"i love {numbar[0]}")


# tuple data structure-use normal bracket
# ordered, has indexes, it is unchangeable, no duplicate
# index(numbers) start from 0
fruits=("apple","banana","orange")
print(fruits)
print(f"i love eating {fruits[2]}")


# set data structures-curly braces
# unordered(positions keep changing)
# changeable
cars={"volvo","toyota","Nissan","mercedes"}
print(cars)


# dictionary
# has key(name) value(john) pair
students={"name":"John","course":"reactjs","age":23}
print(students)
print(f"student name:{students["name"]}")
print(f"student course:{students["course"]}")