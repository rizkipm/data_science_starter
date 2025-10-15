import matplotlib.pyplot as plt
import seaborn as sns

def correlation_heatmap(df):
    plt.figure(figsize=(8,6))
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.show()
