word="Deepak"
for i, ch in enumerate(word,start=2):
    print(i,ch)


    # enumerate with set
fruits={"Ram","Rama","Deepak","Kumar"}

for i, ch in enumerate(fruits,start=1):
    print(i,ch)
    # enumeration with tuples
a= ['aaa','bbb','ccc']
b=enumerate(a)
next(b)
next_val=next(b)
print(next_val)

a = ['aaa','bbb','ccc','aaa','aaa']

character_map = {}
for i,v in enumerate(a):
    character_map.setdefault(v, []).append(i)

print(character_map)

characters = ["Krillin","Goku","Goku","Gohan","Piccolo",
              "Krillin","Goku","Vegeta","Gohan","Piccolo",
              "Piccolo","Goku","Vegeta","Goku","Piccolo"]

character_map = {c: [] for c in set(characters)}

for i,c in enumerate(characters):
    character_map[c].append(i)

print(character_map)


