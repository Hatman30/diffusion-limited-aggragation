import numpy as np
import matplotlib.pyplot as plt


#np.random.seed(1234)

#Setting up lattice
lattice_length = 121
N = 999

lattice = (np.zeros((lattice_length, lattice_length), dtype=int))
centre = (int((lattice_length - 1) / 2), int((lattice_length - 1) / 2))
x_position = np.zeros(N)
y_position = np.zeros(N)
lattice[centre[1], centre[0]] = 1

particles_in_aggregate = 1
max_boundary = lattice_length // 2
aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
initial_radius = 10  # int(lattice_length/10)
injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)

#Function to create points
def create_points(N):
    positions = []
    for i in range(0,N):
        side = np.random.choice(['a', 'b', 'c', 'd'])
        if side == 'a':  
            x, y = np.random.randint(injection_boundary, lattice_length - injection_boundary), lattice_length - injection_boundary
        elif side == 'b':  
            x, y = np.random.randint(injection_boundary, lattice_length - injection_boundary), injection_boundary
        elif side == 'c':  
            x, y = lattice_length - injection_boundary, np.random.randint(injection_boundary, lattice_length - injection_boundary)
        elif side == 'd':  
            x, y = injection_boundary, np.random.randint(injection_boundary, lattice_length - injection_boundary)
        positions.append((x, y))
    return positions

#Function which makes the particle randomly walk
def walk(x, y, injection_boundary, centre):
    r = np.random.randint(0, 4)

    if r == 0:  
        x += 1
    elif r == 1:  
        y += 1
    elif r == 2:  
        x -= 1
    elif r == 3:
        y -= 1

    x_min = centre[0] - injection_boundary
    y_min = centre[1] - injection_boundary
    x = ((x - x_min) % (2 * injection_boundary)) + x_min
    y = ((y - y_min) % (2 * injection_boundary)) + y_min
    return x, y

#Function which detects if particle is adjacent to another particle and can therefor stick to it
def stick(x, y):
    global lattice
    adjacent_positions = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] < lattice_length and 0 <= pos[1] < lattice_length:
            #print(f"Checking adjacent position {pos} for ({x}, {y})")
            if lattice[pos[1], pos[0]] == 1:
                #print(f"Particle at ({x}, {y}) sticks because of adjacent {pos}")
                return True
    return False

#Function to count number of particles in radii with constant intervals
def count_N_in_r(aggregate_positions, centre, max_radius):
    counts = []
    radii = np.arange(1, int(0.7*max_radius))
    for r in radii:
        count = sum((x - centre[0])**2 + (y - centre[1])**2 <= r**2 for x, y in aggregate_positions)
        counts.append(count)
    return counts

#Function which simulates the aggregate and returns the number of particles for given radii
def simulate_aggregate(lattice_length, N):
    global lattice
    lattice = (np.zeros((lattice_length, lattice_length), dtype=int))
    centre = (int((lattice_length - 1) / 2), int((lattice_length - 1) / 2))
    lattice[centre] = 1
    particles_in_aggregate = 1
    max_boundary = lattice_length // 2
    aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
    initial_radius = 10  # int(lattice_length/10)
    injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)
    aggregate_positions = set()
    positions = create_points(N)
    #print(f"Initial positions: {positions[:10]}")

    for i in range(0, N):
        x, y = positions[i]  # initial_positions[i]

        while True:
            if stick(x, y):
                lattice[y, x] = 1
                aggregate_positions.add((x, y))
                particles_in_aggregate += 1
                print('Particles in aggregate', particles_in_aggregate)

                max_boundary = lattice_length // 2
                aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
                initial_radius = int(lattice_length/10)
                injection_boundary = min(
                    int(aggregate_radius+initial_radius), max_boundary)

                break

            x, y = walk(x, y, injection_boundary, centre)
    #print(f"Simulation {sim + 1}: {len(aggregate_positions)} particles in aggregate.")


    max_radius = int((lattice_length - 1) / 2)
    counts = count_N_in_r(aggregate_positions, centre, max_radius)
    #print(f"Counts: {counts}")
    return counts

#Setting up matrix of number of particle and radii values
log_r_all, log_N_all = [], [] 
num_simulations = 6
N_particles = N + 1
max_radius = lattice_length // 2
radii = np.arange(1, int(0.7*max_radius))


N_matrix = np.zeros((num_simulations, len(radii)))
 
#for loop to simulate multiple aggregates   
for sim in range(num_simulations):
    N_matrix[sim] = simulate_aggregate(lattice_length, N_particles)

#Averaging number of particles
N_averaged = np.mean(N_matrix, axis=0)
log_r = np.log(radii)
log_N = np.log(N_averaged)

N_std = np.std(N_matrix, axis=0) #Standard deviation
log_N_error = N_std / (N_averaged * np.log(10)) #Error bars

x_fit = np.linspace(0, 3.5, 10)
y_fit = 1.6*x_fit +1

#Plotting figures
plt.figure(figsize=(8, 6))
plt.plot(log_r, log_N, 'ko', markersize = 1, label='Average log(N) against log(r)')
plt.errorbar(log_r,log_N,yerr=log_N_error, \
             fmt='.', \
             color='k', \
             markersize=4 ,\
             capsize=3, \
             ecolor='k', \
             elinewidth=1 )
plt.plot(x_fit, y_fit, 'r', label='$y=1.6x$')
plt.xlabel('$\log(r)$', fontsize = 24)
plt.ylabel('$\log(N)$', fontsize = 24)
plt.legend()
plt.show()
    
    

