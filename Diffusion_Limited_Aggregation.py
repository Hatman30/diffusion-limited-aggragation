import numpy as np
import matplotlib.pyplot as plt


np.random.seed(1234)

#Setting up lattice
lattice_length = 121 
lattice =(np.zeros((lattice_length, lattice_length), dtype=int))
centre = (int((lattice_length -1)/ 2), int((lattice_length -1)/ 2))

#Setting up figure
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)


N = 999
x_position = np.zeros(N)
y_position = np.zeros(N)
lattice[centre] =  1
particles_in_aggregate = 1
initial_positions = [(0, 0), (0, 5), (0, 10), (10, 0), (10, 6), (10, 10), (2, 0), (6, 0), (3, 10), (6, 10)]

#Initilising injection boundary
max_boundary = lattice_length //2
aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
initial_radius = 10
injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)

#Function to create points
def create_points(N):
    positions = []
    for i in range(N):
        side = np.random.choice(['a', 'b', 'c', 'd'])
        if side == 'a':  # Top boundary
            x, y = np.random.randint(injection_boundary, lattice_length - injection_boundary), lattice_length - injection_boundary
        elif side == 'b':  # Bottom boundary
            x, y = np.random.randint(injection_boundary, lattice_length - injection_boundary), injection_boundary
        elif side == 'c':  # Right boundary
            x, y = lattice_length - injection_boundary, np.random.randint(injection_boundary, lattice_length - injection_boundary)
        elif side == 'd':  # Left boundary
            x, y = injection_boundary, np.random.randint(injection_boundary, lattice_length - injection_boundary)
        positions.append((x, y))
    return positions

        
#Function which makes the particle randomly walk
def walk(x, y, injection_boundary, centre):
    r = np.random.randint(0, 4)

    if r == 0:  # Right
        x += 1
    elif r == 1:  # Up
        y += 1
    elif r == 2:  # Left
        x -= 1
    elif r == 3:  # Down
        y -= 1

    x_min = centre[0] - injection_boundary
    y_min = centre[1] - injection_boundary
    x = ((x - x_min) % (2 * injection_boundary)) + x_min
    y = ((y - y_min) % (2 * injection_boundary)) + y_min
    return x, y

#Function which detects if particle is adjacent to another particle and can therefor stick to it
def stick(x, y):
    adjacent_positions = [(x + 1, y), (x -1, y), (x, y + 1), (x,y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] <lattice_length and 0 <= pos[1] < lattice_length:
            if lattice[pos[1],pos[0]] == 1 :
                return True
    return False
   
#Function to count number of particles in radii with constant intervals
def count_N_in_r(aggregate_positions, centre, max_radius):
    counts = []
    radii = np.arange(1, max_radius + 1)
    for r in radii:
        count = sum((x - centre[0])**2 + (y - centre[1])**2 <= r**2 for x, y in aggregate_positions)
        counts.append(count)
    return radii, counts

    
    
aggregate_positions = set()
positions = create_points(N)

#For loop which simulates aggreggate
for i in range(0, N):
    x, y = positions[i]#initial_positions[i]
   
    while True:
        if stick(x, y):
            lattice[y, x] = 1
            aggregate_positions.add((x, y))
            particles_in_aggregate += 1
            print('Particles in the aggregate', particles_in_aggregate)
            
            max_boundary = lattice_length //2
            aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
            initial_radius = int(lattice_length/10)
            injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)
            
            break

        x, y = walk(x, y, injection_boundary, centre)


#Plotting aggregate lattice
ax.imshow(lattice.T, cmap = 'Greens')
ax.set_ylim([lattice_length, 0])
ax.set_xlabel('$x$', fontsize = 24)
ax.set_ylabel('$y$', fontsize = 24)
#number_text = f"Number of particles in aggregate {particles_in_aggregate:.0f}"
#ax.text(8, 12, number_text, fontsize=14, color='black', ha='center')
plt.show()

    

