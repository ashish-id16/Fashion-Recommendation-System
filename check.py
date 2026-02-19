import pickle
import os
filenames = []

for file in os.listdir('images'):
    filenames.append(os.path.join('images',file))

pickle.dump(filenames,open('filenames.pkl','wb'))

# Print the last file added to the list
print(filenames[-1])
