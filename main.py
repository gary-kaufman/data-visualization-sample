import pandas as pd
import matplotlib.pyplot as plt

def plot_legendary_pokemon_by_type():
    # Create dataframe from CSV
    pokemon_df = pd.read_csv('data/pokemon.csv')

    # Filter out non-legendary Pokémon
    pokemon_df = pokemon_df[pokemon_df['Legendary'] == True]

    # Create primary type count series
    type_counts = pokemon_df['Type 1'].value_counts(ascending=True)

    # Create horizontal chart comparing the count of Type 1 values
    plt.barh(type_counts.index, type_counts.values)
    plt.title('# of Legendary Pokemon per Primary Type')
    plt.ylabel('Primary Type')
    plt.xlabel('# of Pokemon')
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    plot_legendary_pokemon_by_type()