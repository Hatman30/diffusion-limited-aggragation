import numpy as np
import matplotlib.pyplot as plt


np.random.seed(1234)

#Setting up lattice
lattice_length = 121
lattice =(np.zeros((lattice_length, lattice_length), dtype=int))
centre = (int((lattice_length -1)/ 2), int((lattice_length -1)/ 2))
seed_fraction = 0.99
seed_length = int(lattice_length*seed_fraction)
seed_start = (lattice_length - seed_length) // 2
seed_end = seed_start + seed_length
lattice[lattice_length-1, seed_start:seed_end] = 1

#Setting up figure
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)




N = 1999
x_position = np.zeros(N)
y_position = np.zeros(N)
particles_in_aggregate = 1

#Initialisng injection boundary
max_boundary = 0
aggregate_radius = -(particles_in_aggregate) ** (1 / 6)
initial_radius = lattice_length - 10
injection_boundary = max(int(aggregate_radius+initial_radius), max_boundary)
print("Initial injection boundary:", injection_boundary)

#Function which injects a particle on the injection boundary
def injection(lattice_length, injection_boundary):
       x = np.random.randint(0, lattice_length)
       y = injection_boundary
       #print(f"Injected particle at ({x}, {y})")
       return x, y

#Defining constant
g = 2*10**12
m = 0.01
T = 300
k_B = 1.38*10**(-23)


#Function which makes the particle randomly walk with a bias proportional to the gravitational force acting on the particle
def walk(x, y, injection_boundary, centre, m, g):
    gravity_bias = m*g
    probabilities = [1, 1, 1, 1 + gravity_bias]
    total = np.sum(probabilities)
    probabilities = [p / total for p in probabilities]    
    #probabilities = [0.25 - gravity_bias / 3, 0.25 - gravity_bias / 3, 0.25 - gravity_bias / 3, 0.25 + gravity_bias]
    r = np.random.choice(["right", "up", "left", "down"], p=probabilities)
    #print('Probailites:', probabilities)

    if r == "right":  # Right
        x += 1
        #print('Particle moved right')
    elif r == "up":  # Up
        y -= 1
        #print('Particle moved up')
    elif r == "left":  # Left
        x -= 1
        #print('Particle moved left')
    elif r == "down":  # Down
        y += 1
        #print('Particle moved down')
       
 #   print(x,y)
    return x, y

   
#Function which detects if particle is adjacent to another particle and can therefore stick to it
def stick(x, y):
    global lattice
    adjacent_positions = [(x + 1, y), (x -1, y), (x, y + 1), (x,y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] <lattice_length and 0 <= pos[1] < lattice_length:
            if lattice[pos[1],pos[0]] == 1 :
                return True
    return False
   

#Function to count number of particles in heights
def count_N_in_heights(aggregate_positions, lattice_length):
    heights = np.arange(lattice_length -1, -1,- 5)
    counts = []

    for h in heights:
        count = sum(h <= y for _, y in aggregate_positions)
        counts.append(count)

    return heights, counts

aggregate_positions = set()

#For loop which simulates aggreggate
while particles_in_aggregate < N:
    x, y = injection(lattice_length, injection_boundary)
    if aggregate_positions:
        highest_point = min(y for _, y in aggregate_positions)
        injection_boundary = max(0, highest_point - 10)
        print("Injection Boundary updates to:", injection_boundary)
   
    while True:
        #If statements prevent paticle from leaving lattice
        if x > lattice_length -1  or x < 0:
            #print(f"Particle at ({x}, {y}) moved too far. Reinjecting...")
            x, y = injection(lattice_length, injection_boundary)
           
        if y > lattice_length - 1 or y < injection_boundary:
            #print(f"Particle at ({x}, {y}) moved too far. Reinjecting...")
            x, y = injection(lattice_length, injection_boundary)
           
        if stick(x, y):
            lattice[y, x] = 1
            aggregate_positions.add((x, y))
            particles_in_aggregate += 1
            print("Particles in aggregate:", particles_in_aggregate)
            
            break

        x, y = walk(x, y, injection_boundary, centre, m, g)

       
#Plottting figures
fig, ax = plt.subplots(1, 1, figsize = (7,7))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)
ax.imshow(lattice, cmap = 'Oranges')
ax.set_ylim([lattice_length, 0])
ax.set_xlabel('$x$', fontsize = 24)
ax.set_ylabel('$y$', fontsize = 24)
ax.set_title('D', fontsize = 24)
plt.show()

heights, counts = count_N_in_heights(aggregate_positions, lattice_length)
counts = np.flip(counts)

plt.figure(figsize =(7, 7))
plt.plot(heights, counts, marker = 'x', color = 'red', linestyle = 'None')
plt.xlim(0, lattice_length)
plt.ylim(0, 2100)
plt.xlabel('Height', fontsize = 24)
plt.ylabel('Number of Particles', fontsize = 24)
plt.title('D', fontsize = 24)
plt.show()