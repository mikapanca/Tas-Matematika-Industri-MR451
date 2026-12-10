import numpy as np
import matplotlib.pyplot as plt

# Setup dark aesthetic
plt.style.use('dark_background')

def generate_artistic_hypocycloid(R, r, d, A, n, cycles=1, num_points=4000):
    theta = np.linspace(0, 2 * np.pi * cycles, num_points)
    M = 1 + A * np.cos(n * theta)
    ratio = (R - r) / r
    x = M * ((R - r) * np.cos(theta) + d * np.cos(ratio * theta))
    y = M * ((R - r) * np.sin(theta) - d * np.sin(ratio * theta))
    return x, y, theta

# 1 Bentuk Dasar + 3 Variasi Desain Kompleks & Artistik
designs = [
    {
        "title": "Bentuk Dasar (Pembanding)\nR=7, r=2, d=2, A=0, n=0",
        "params": (7, 2, 2.0, 0.0, 0, 2),
        "cmap": "Greys"
    },
    {
        "title": "Variasi 1: Rosette Batik Kawung\nR=12, r=5, d=4.8, A=0.35, n=12",
        "params": (12, 5, 4.8, 0.35, 12, 5),
        "cmap": "plasma"
    },
    {
        "title": "Variasi 2: Mandala Spiro-Star\nR=17, r=7, d=6.5, A=0.28, n=17",
        "params": (17, 7, 6.5, 0.28, 17, 7),
        "cmap": "cool"
    },
    {
        "title": "Variasi 3: Kristal Harmonik 3D-Illusion\nR=21, r=8, d=7.8, A=0.40, n=21",
        "params": (21, 8, 7.8, 0.40, 21, 8),
        "cmap": "spring"
    }
]

fig, axes = plt.subplots(1, 4, figsize=(20, 5.5), facecolor='#0b0f19')

for ax, item in zip(axes, designs):
    ax.set_facecolor('#0b0f19')
    x, y, theta = generate_artistic_hypocycloid(*item["params"])
    
    # Menggambar kurva berlapis untuk efek neon glow & gradasi
    ax.plot(x, y, color='white', alpha=0.12, linewidth=3.5)
    ax.scatter(x, y, c=theta, cmap=item["cmap"], s=1.2, alpha=0.85, edgecolors='none')
    
    ax.set_title(item["title"], fontsize=10, fontweight='bold', color='#e2e8f0', pad=12)
    ax.set_aspect('equal')
    ax.axis('off')

plt.tight_layout()
plt.savefig('preview_hypocycloid_artistik.png', dpi=250, facecolor='#0b0f19')
plt.show()
