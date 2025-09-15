import matplotlib.pyplot as plt

def update_bars(bars, arr):
    for bar, val in zip(bars, arr):
        bar.set_height(val)
    plt.pause(0.05)