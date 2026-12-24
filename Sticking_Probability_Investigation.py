import numpy as np
import matplotlib.pyplot as plt


np.random.seed(1234)

#Setting up lattice
lattice_length = 121
lattice =(np.zeros((lattice_length, lattice_length), dtype=int))
centre = (int((lattice_length -1)/ 2), int((lattice_length -1)/ 2))



N = 14999
x_position = np.zeros(N)
y_position = np.zeros(N)
lattice[centre] =  1
particles_in_aggregate = 1
initial_positions = [(0, 0), (0, 5), (0, 10), (10, 0), (10, 6), (10, 10), (2, 0), (6, 0), (3, 10), (6, 10)]

#Initilising injection boundary
max_boundary = lattice_length //2
aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
initial_radius = 10#int(lattice_length/10)
injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)

#Defining constants in sticking probability equation. Can be changed
l = 7
A = 12
B = 0.3
C = 0.01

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

#Function to calculate the local curvature at a given point
def calculate_local_curvature(x, y, lattice, l):
    x_min = max(0, x - l // 2)
    x_max = min(lattice_length, x + l // 2 + 1)
    y_min = max(0, y - l // 2)
    y_max = min(lattice_length, y + l // 2 + 1)

    N_l = np.sum(lattice[y_min:y_max, x_min:x_max])
    return N_l / (l**2)

#Function which detects if particle is adjacent to another particle and can therefore stick to it
#with the addition of a  sticking probability which is a function of local curvature
def stick(x, y, l, A, B, C):
    adjacent_positions = [(x + 1, y), (x -1, y), (x, y + 1), (x,y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] <lattice_length and 0 <= pos[1] < lattice_length:
            if lattice[pos[1],pos[0]] == 1 :
                n_l = calculate_local_curvature(x, y, lattice, l)
                n_p = (l - 1) / (2 * l)
                sticking_probability = A * (n_l - n_p) + B
                sticking_probability = min(max(sticking_probability, C), 1)
                #print(f"Position ({x}, {y}) -> n_I: {n_l:.4f}, P(n_l): {sticking_probability:.4f}")
                if np.random.rand() < sticking_probability:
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

#Function to find surface sites (sites which have less than 4 neighbours)
def get_surface_sites(lattice):
    surface_sites = (np.zeros((lattice_length, lattice_length), dtype=int))
    for y in range(1, lattice.shape[0] - 1):  
        for x in range(1, lattice.shape[1] - 1):
            if lattice[y, x] == 1:  
                neighbors = [
                    lattice[y - 1, x],  
                    lattice[y + 1, x],  
                    lattice[y, x - 1],  
                    lattice[y, x + 1],                  ]
                if sum(neighbors) < 4:
                    surface_sites[y,x] = 1
    return surface_sites

    
aggregate_positions = set()
positions = create_points(N)


#For loop which simulates aggreggate
for i in range(0, N):
    x, y = positions[i]#initial_positions[i]
   
    while True:
        if stick(x, y, l, A, B, C):
            lattice[y, x] = 1
            aggregate_positions.add((x, y))
            particles_in_aggregate += 1
            print(f"Prticles in aggregate {particles_in_aggregate:.1f}")
            
            max_boundary = lattice_length //2
            aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
            initial_radius = int(lattice_length/10)
            injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)
            
            break

        x, y = walk(x, y, injection_boundary, centre)

#Plotting figures
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)
surface_sites = get_surface_sites(lattice)
ax.imshow(surface_sites.T, cmap = 'Blues')
ax.set_ylim([lattice_length, 0])
ax.set_xlabel('$x$', fontsize = 24)
ax.set_ylabel('$y$', fontsize = 24)
ax.set_title('$C$', fontsize = 24)
plt.show()



