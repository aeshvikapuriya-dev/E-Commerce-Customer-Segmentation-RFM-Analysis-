import matplotlib.pyplot as plt

def plot_rfm(rfm):
    rfm['Monetary'].hist()
    plt.title("Monetary Distribution")
    plt.show()