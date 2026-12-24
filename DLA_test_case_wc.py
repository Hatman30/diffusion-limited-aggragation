import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1234)

lattice_length = 11
lattice = np.zeros((lattice_length, lattice_length), dtype=int)
centre = 5#(lattice_length//2)

#figure
fig, ax = plt.subplots(1, 1, figsize = (6,6))
ax.set_xlim(0, lattice_length)
ax.set_ylim(0, lattice_length)
#ax.grid(True)

N = 10
x_position = np.zeros(N)
y_position = np.zeros(N)
seedx, seedy = centre, centre
lattice[seedx, seedy] =  1
#ax.plot(seedx, seedy, 'ms', markersize = 65)
particles_in_aggregate = 1
initial_positions = [(0, 0), (0, 5), (0, 10), (10, 0), (10, 6), (10, 10), (2, 0), (6, 0), (3, 10), (6, 10)]

def boundary():
    side = np.random.choice(['a', 'b', 'c', 'd'])
    if side == 'a':
        x, y = np.random.randint(0, lattice_length), lattice_length 
    if side == 'b':
        x, y = np.random.randint(0, lattice_length), lattice_length - lattice_length
    if side == 'c':
        x, y = lattice_length - lattice_length, np.random.randint(0, lattice_length)
    if side == 'd':
        x, y = lattice_length, np.random.randint(0, lattice_length)
    return x, y
        
def walk(x, y):
    r = np.random.randint(0, 4)
    # if r == 0:
    #     x += 1 
    # if r == 1:
    #     y += 1
    # if r == 2:
    #     x -= 1
    # if r == 3:
    #     y -= 1
     
    # return x, y
    if r == 0:
        x = (x + 1) % lattice_length
    elif r == 1:
        y = (y + 1) % lattice_length  
    elif r == 2:
        x = (x - 1) % lattice_length  
    elif r == 3:
        y = (y - 1) % lattice_length  
    return x, y


# def constrain(val, min_val, max_val):
#     if val < min_val: return min_val
#     if val > max_val: return max_val
#     return val

# def check_boundary(x, y):
#     return (x < 0 or x >= lattice_length or y < 0 or y >= lattice_length)

def stick(x, y):
    adjacent_positions = [(x + 1, y), (x -1, y), (x, y + 1), (x,y - 1)]
    for pos in adjacent_positions:
        if 0 <= pos[0] <lattice_length and 0 <= pos[1] < lattice_length:
            if lattice[pos[1],pos[0]] == 1 :
                return True
    return False

    


for i in range(0, N):
    x, y = initial_positions[i]
    #x, y = boundary()
    while True:
        # x = constrain(x, 0, lattice_length)
        # y = constrain(y, 0, lattice_length)
        # if check_boundary(x, y):
        #     x, y = boundary()

        if stick(x, y):
            lattice[y, x] = 1
            particles_in_aggregate += 1
            break

        x, y = walk(x, y)

        
ax.imshow(lattice.T, cmap = 'Greens')
ax.set_ylim([lattice_length, 0])
number_text = f"Number of particles in aggregate {particles_in_aggregate:.0f}"
ax.text(8, 12, number_text, fontsize=14, color='black', ha='center')
plt.show()


        
        
    
    

