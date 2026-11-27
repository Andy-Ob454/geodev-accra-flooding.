import pandas as pd

pop = pd.read_csv("Month-03/Week-10/raw/ward_population.csv")

big = pop[pop["population_2024"] > 35000] #this will filter the dataframe to only include rows where the population_2024 is greater than 35,000
print(big)
print("wards over  35,000:", len(big)) #this will print the number of rows in the filtered dataframe

ranked = pop.sort_values ("population_2024", ascending=False)
print(ranked.head(3)) #this will print the first 3 rows of the dataframe sorted by population_2024 in descending order

pop["population_thousands"] = pop["population_2024"] / 1000 #this will create a new column in the dataframe called population_thousands which is the population_2024 divided by 1000
print(pop.head(3)) #this will print the first 3 rows of the dataframe with the new column added
print("Total population:", pop["population_2024"].sum()) #this will print the total population by summing the population_2024 column
