import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1234)

#Setting up lattice
lattice_length = 11
lattice = np.zeros((lattice_length, lattice_length), dtype=int)
centre = 5

#Setting up figure
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)


N = 10
x_position = np.zeros(N)
y_position = np.zeros(N)
seedx, seedy = centre, centre
lattice[seedx, seedy] =  1
particles_in_aggregate = 1
initial_positions = [(0, 0), (0, 5), (0, 10), (10, 0), (10, 6), (10, 10), (2, 0), (6, 0), (3, 10), (6, 10)]


#Function which makes the particle randomly walk
def walk(x, y):
    r = np.random.randint(0, 4)

    if r == 0:
        x = (x + 1) % lattice_length
    elif r == 1:
        y = (y + 1) % lattice_length  
    elif r == 2:
        x = (x - 1) % lattice_length  
    elif r == 3:
        y = (y - 1) % lattice_length  
    return x, y

#Function which detects if particle is adjacent to another particle and can therefore stick to it
def stick(x, y):
    adjacent_positions = [(x + 1, y), (x -1, y), (x, y + 1), (x,y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] <lattice_length and 0 <= pos[1] < lattice_length:
            if lattice[pos[1],pos[0]] == 1 :
                return True
    return False

    

#For loop which simulates aggreggate
for i in range(0, N):
    x, y = initial_positions[i]

    while True:
        if stick(x, y):
            lattice[y, x] = 1
            particles_in_aggregate += 1
            break

        x, y = walk(x, y)

#Plotting figure        
ax.imshow(lattice.T, cmap = 'Greens')
ax.set_ylim([lattice_length, 0])
ax.set_xlabel('$y$', fontsize = 24)
ax.set_ylabel('$x$', fontsize = 24)
# number_text = f"Number of particles in aggregate {particles_in_aggregate:.0f}"
# ax.text(8, 12, number_text, fontsize=14, color='black', ha='center')
plt.show()


        
        
    
    

