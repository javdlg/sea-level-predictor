import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    plt.figure(figsize=(10, 6))
    plt.scatter(x, y)

    # Create first line of best fit
    reg = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred = pd.Series(range(df['Year'].min(), 2051))
    y_pred = reg.intercept + reg.slope * x_pred
    plt.plot(x_pred, y_pred, 'r', label='Regression 1880-2051')

    # Create second line of best fit
    reg_recent = linregress(df[df['Year'] >= 2000]['Year'], df[df['Year'] >= 2000]['CSIRO Adjusted Sea Level'])
    x_recent_pred = pd.Series(range(2000, 2051))
    y_recent_pred = reg_recent.intercept + reg_recent.slope * x_recent_pred
    plt.plot(x_recent_pred, y_recent_pred, 'g', label='Regression 2000-2051')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    plt.grid(True)
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()