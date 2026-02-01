import ingredient
print("Welcome to MAKE A CAKE game! In this game you should create a perfect cake!")
cake_type = int(input("Choose a cake:\n1) Cupcake\n2) Birthday Cake\n3) Wedding Cake\n"))
target = 0
if cake_type == 1:
    target = 25
elif cake_type == 2:
    target = 35
elif cake_type == 3:
    target = 45
else:
    print("This is an invalid number.")
    exit()
total_sweetness = 0
user_choice_list = []

again = True
ruined = False
ingredients_list = list(ingredient.sweet_.keys())
while again:
    for i, key in enumerate(ingredients_list):
        print(i+1, key)
    user_choices = int(input("Choose your ingredient for your perfect cake (write numbers): " ))
    chosen_ingredient = ingredients_list[user_choices - 1]
    total_sweetness += ingredient.sweet_[chosen_ingredient]
    user_choice_list.append(chosen_ingredient)
    if total_sweetness > target:
        print("Too sweet! Cake ruined.")
        ruined = True
        break

    if total_sweetness == target:
        print("Perfect cake! Everyone loved it!")
        break

    again = input("Add another ingredient? (y/n): ")
    if again != "y":
        again = False

print(f"\nYou chose: {user_choice_list}")
print(f"Total sweetness: {total_sweetness}")

if not ruined and total_sweetness < target:
    print("Not sweet enough. Try again for a perfect cake!")