import numpy as np
import matplotlib.pyplot as plt


#np.random.seed(1234)

lattice_length = 121
N = 1499

#Setting up lattice
lattice = (np.zeros((lattice_length, lattice_length), dtype=int))
centre = (int((lattice_length - 1) / 2), int((lattice_length - 1) / 2))
x_position = np.zeros(N)
y_position = np.zeros(N)
lattice[centre[1], centre[0]] = 1

particles_in_aggregate = 1

#Initialisng injection boundary
max_boundary = lattice_length // 2
aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
initial_radius = 10  # int(lattice_length/10)
injection_boundary = min(int(aggregate_radius+initial_radius), max_boundary)

#Function which injects a particle on the injection boundary
def injection(lattice_length, injection_boundary):
        side = np.random.choice(['a', 'b', 'c', 'd'])
        if side == 'a':  
           x = np.random.randint(0, lattice_length)
           y = np.random.randint(lattice_length - injection_boundary, lattice_length)
        elif side == 'b':  
            x = np.random.randint(0, lattice_length)
            y = np.random.randint(0, injection_boundary)
        elif side == 'c':  
            x = np.random.randint(lattice_length - injection_boundary, lattice_length)
            y = np.random.randint(0, lattice_length)
        elif side == 'd':  
            x = np.random.randint(0, injection_boundary)
            y = np.random.randint(0, lattice_length)
        return x, y

#Function which makes the particle move with ballistic motion
def walk(x, y, dx, dy):
    x += dx
    y += dy
    return x, y

#Function which detects if particle is adjacent to another particle and can therefore stick to it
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
    
    particles_in_aggregate = 1
    max_boundary = lattice_length // 2
    aggregate_positions = set([centre])  

    aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
    initial_radius = 10  
    injection_boundary = min(int(aggregate_radius + initial_radius), max_boundary)

    while particles_in_aggregate < N:
        x, y = injection(lattice_length, injection_boundary)
        dx, dy = np.random.choice([-1, 1]), np.random.choice([-1, 1])
        #print(f"Injected particle at ({x}, {y}). Injection boundary: {injection_boundary}")

        while True:
            if stick(x, y):
                lattice[y, x] = 1
                aggregate_positions.add((x, y))
                particles_in_aggregate += 1
                print(f"Particle stuck at ({x}, {y}). Total particles in aggregate: {particles_in_aggregate}")
                
                aggregate_radius = (particles_in_aggregate) ** (1 / 1.6)
                injection_boundary = min(int(aggregate_radius + initial_radius), max_boundary)
                #print(f"Updated injection boundary: {injection_boundary}")
                break
            
            if not (0 <= x < lattice_length and 0 <= y < lattice_length):
                #print(f"Particle at ({x}, {y}) went out of bounds. Reinjecting.")
                x, y = injection(lattice_length, injection_boundary)

            x, y = walk(x, y, dx, dy)

    max_radius = int((lattice_length - 1) / 2)
    counts = count_N_in_r(aggregate_positions, centre, max_radius)
    return counts


log_r_all, log_N_all = [], [] 
num_simulations = 6
N_particles = N + 1
max_radius = lattice_length // 2
radii = np.arange(1, int(0.7*max_radius))

#Matrix to hold values of counts and radii
N_matrix = np.zeros((num_simulations, len(radii)))

#for loop to simulate multiple aggregates   
for sim in range(num_simulations):
    N_matrix[sim] = simulate_aggregate(lattice_length, N_particles)


#Setting up matrix of number of particle and radii values
N_averaged = np.mean(N_matrix, axis=0)
log_r = np.log(radii)
log_N = np.log(N_averaged)

N_std = np.std(N_matrix, axis=0)
log_N_error = N_std / (N_averaged * np.log(10))

#Linear fit values
x_fit = np.linspace(0, 3.5, 10)
y_fit = 1.9*x_fit 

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
plt.plot(x_fit, y_fit, 'r', label='$y=1.9x$')
plt.xlabel('$\log(r)$', fontsize = 24)
plt.ylabel('$\log(N)$', fontsize = 24)
plt.legend()
plt.show()

fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)
ax.imshow(lattice.T, cmap = 'Purples')
ax.set_ylim([lattice_length, 0])
ax.set_xlabel('$x$', fontsize = 24)
ax.set_ylabel('$y$', fontsize = 24)

plt.show()
    
    

