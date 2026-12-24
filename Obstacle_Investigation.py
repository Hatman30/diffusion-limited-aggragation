import numpy as np
import matplotlib.pyplot as plt


#np.random.seed(1234)
#Setting up lattice
lattice_length = 121
lattice =(np.zeros((lattice_length, lattice_length), dtype=int))
centre = (int((lattice_length -1)/ 2), int((lattice_length -1)/ 2))

obstacle_fraction = 0.10 #The fraction of the lattice points which will be considered obstacles
num_obstacles = int(obstacle_fraction*lattice_length**2)  
obstacle_positions = set()
while len(obstacle_positions) < num_obstacles:
    x, y = np.random.randint(0, lattice_length, size=  2)
    obstacle_positions.add((x, y))
    
for x, y in obstacle_positions:
    lattice[y, x] = - 1

#Setting up figure
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)


N = 999
x_position = np.zeros(N)
y_position = np.zeros(N)
lattice[centre] =  1
particles_in_aggregate = 1


#Initilising injection boundary
initial_radius = 10
injection_boundary = initial_radius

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
        newx, newy = x+1, y
    elif r == 1:  # Up
        newx, newy = x, y-1
    elif r == 2:  # Left
        newx, newy = x-1, y
    elif r == 3:  # Down
        newx, newy = x, y+1

    x_min = centre[0] - injection_boundary
    y_min = centre[1] - injection_boundary
    newx = ((newx - x_min) % (2 * injection_boundary)) + x_min
    newy = ((newy - y_min) % (2 * injection_boundary)) + y_min
    
    #If statement to ensure particle doesn't move inside obsticle
    if (newx, newy) in obstacle_positions:
        return x, y
    
    return newx, newy


#Function which detects if particle is adjacent to another particle and can therefor stick to it
def stick(x, y):
    adjacent_positions = [(x + 1, y), (x -1, y), (x, y + 1), (x,y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] <lattice_length and 0 <= pos[1] < lattice_length:
            if lattice[pos[1],pos[0]] == 1 :
                return True
    return False
   
#Function to count number of particles in radii with intervals
def count_N_in_r(aggregate_positions, centre, max_radius):
    counts = []
    radii = np.arange(1, int(0.7*max_radius))
    for r in radii:
        count = sum((x - centre[0])**2 + (y - centre[1])**2 <= r**2 for x, y in aggregate_positions)
        counts.append(count)
    return counts

    

aggregate_positions = set()
positions = create_points(N)

#Function which simulates the aggregate and returns the number of particles for given radii
def simulate_aggregate(lattice_length, N, obstacle_fraction):
    global lattice, injection_boundary
    lattice_length = 121
    lattice =(np.zeros((lattice_length, lattice_length), dtype=int))
    centre = (int((lattice_length -1)/ 2), int((lattice_length -1)/ 2))
    lattice[centre] =  1


    num_obstacles = int(obstacle_fraction*lattice_length**2)  #Change coefficent here as well
    obstacle_positions = set()
    while len(obstacle_positions) < num_obstacles:
        x, y = np.random.randint(0, lattice_length, size=  2)
        obstacle_positions.add((x, y))
        
    for x, y in obstacle_positions:
        lattice[y, x] = - 1
        
    particles_in_aggregate = 1
    
    initial_radius = 10  
    injection_boundary = initial_radius
    
    aggregate_positions = set()
    positions = create_points(N)
    
    max_steps = 5000
    for i in range(0, N):
        x, y = positions[i]#initial_positions[i]
        steps = 0
        while True:
            if stick(x, y):
                lattice[y, x] = 1
                aggregate_positions.add((x, y))
                particles_in_aggregate += 1
                print('Particles in the aggregate', particles_in_aggregate)
                
                max_boundary = lattice_length //2
                max_distance = max(np.sqrt((x - centre[0])**2 + (y - centre[1])**2) for x, y in aggregate_positions)
                injection_boundary = min(int(max_distance)+initial_radius, max_boundary)
                print('Injection boundary updated to',injection_boundary)
                
                break
    
            x, y = walk(x, y, injection_boundary, centre)
            steps += 1
            print('steps', steps)
            
            #Step counter incase particle gets stuck between obstacles
            if steps >= max_steps:
                steps = 0
                break
            
    max_radius = int((lattice_length - 1) / 2)
    counts = count_N_in_r(aggregate_positions, centre, max_radius)
    #print(f"Counts: {counts}")
    return counts

#Setting up matrix of number of particle and radii values
num_simulations = 10
N_particles = N
max_radius = lattice_length // 2
radii = np.arange(1, int(0.7*max_radius))
N_matrix = np.zeros((num_simulations, len(radii)))

#for loop to simulate multiple aggregates
for sim in range(num_simulations):
    N_matrix[sim] = simulate_aggregate(lattice_length, N_particles, obstacle_fraction)
  
#Averaging number of particles
N_averaged = np.mean(N_matrix, axis=0)
log_r = np.log(radii)
log_N = np.log(N_averaged)

N_std = np.std(N_matrix, axis=0) #Standard deviation
log_N_error = N_std / (N_averaged * np.log(10)) #Error bars

#Figures
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)
ax.imshow(lattice.T, cmap = 'Spectral')
ax.set_ylim([lattice_length, 0])
ax.set_xlabel('$x$', fontsize = 24)
ax.set_ylabel('$y$', fontsize = 24)
ax.set_title('C', fontsize = 24)
plt.show()

plt.figure(figsize=(6, 6))
plt.plot(log_r, log_N, 'ko', markersize = 1, label='Average log(N) against log(r)')
plt.errorbar(log_r,log_N,yerr=log_N_error, \
             fmt='.', \
             color='k', \
             markersize=4 ,\
             capsize=3, \
             ecolor='k', \
             elinewidth=1 )
x_fit = np.linspace(-0.1, 3.3, 100)
m= 1.6 #pm0.02
c= 1.15
y_fit = m*x_fit+c
plt.plot(x_fit, y_fit, 'r', label='$y=1.6x$')
plt.xlabel('$\log(r)$', fontsize = 24)
plt.ylabel('$\log(N)$', fontsize = 24)
plt.legend()
plt.show()
    

