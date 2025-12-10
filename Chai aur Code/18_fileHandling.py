file = open('youtube.txt','w')
#method 1
try:
    file.write('chai aur code')
finally:
    file.close()

#method 2: isme file close krne ki zarurat nhi, with handles everything
with open('youtube.txt','w') as file:
    file.write('chai aur python')