# Lists

fav_stacks = ['C#', 'JavaScript', 'Java']

if 'Python' not in fav_stacks:
    fav_stacks.append('Python')
print(fav_stacks)

# Dictionaries

my_profile = {
    'name': 'Kacper',
    'city': 'Warsaw',
    'favorite_os': 'Windows'
}

print(my_profile)

my_profile['knows_python'] = True

print(my_profile)

# For Loops

# for key, value in my_profile.items():
#     print(f'Klucz: {key}: ma przypisaną wartość: {value}')


# Functions

def display_profile(profile_data):
    for key, value in profile_data.items():
        print(f'Klucz: {key}: ma przypisaną wartość: {value}')

display_profile(my_profile)