import matplotlib.pyplot as plt
import matplotlib.animation as animation
import pandas as pd

# 1. Load the data
file_path = 'three_body_nopy.csv'
data = pd.read_csv(file_path, header=None)

# Adjust 'SKIP_FRAMES' to speed up the playback.
# 100 means we plot every 100th frame.
SKIP_FRAMES = 10
df = data.iloc[88000::SKIP_FRAMES]

# 2. Setup the figure
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(df[[1, 3, 5]].min().min() - 10, df[[1, 3, 5]].max().max() + 10)
ax.set_ylim(df[[2, 4, 6]].min().min() - 10, df[[2, 4, 6]].max().max() + 10)
ax.set_xlabel('X Position')
ax.set_ylabel('Y Position')
ax.set_title('3-Body Simulation')

# Initialize plot elements for the 3 bodies
# We create 3 points (dots) and 3 lines (trails)
colors = ['red', 'blue', 'green']
particles = [ax.plot([], [], 'o', color=colors[i], markersize=8)[0] for i in range(3)]
trails = [ax.plot([], [], '-', color=colors[i], alpha=0.5)[0] for i in range(3)]

# Buffer for trails
trail_len = 500
trail_x = [[], [], []]
trail_y = [[], [], []]

def update(frame):
    # Current row of data
    row = df.iloc[frame]
    
    # Update positions
    for i in range(3):
        x = row[1 + i*2]
        y = row[2 + i*2]
        
        # Update current point
        particles[i].set_data([x], [y])
        
        # Update trails
        trail_x[i].append(x)
        trail_y[i].append(y)
        if len(trail_x[i]) > trail_len:
            trail_x[i].pop(0)
            trail_y[i].pop(0)
        trails[i].set_data(trail_x[i], trail_y[i])
        
    return particles + trails

# 3. Create Animation
ani = animation.FuncAnimation(
    fig, update, frames=len(df), interval=20, blit=True
)
for i in range(10):
    print(i)

plt.show()