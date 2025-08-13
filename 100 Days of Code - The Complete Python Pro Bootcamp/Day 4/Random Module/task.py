import random
#print(random.random())
#print(random.randint(1,20))
#print(random.uniform(1,2))

#flipped_value=random.choice(['Heads', 'Tails'])
#print(flipped_value)

random_flipped_value=random.randint(0,1)
if random_flipped_value==0:
    print("Heads")
else:
    print("Tails")