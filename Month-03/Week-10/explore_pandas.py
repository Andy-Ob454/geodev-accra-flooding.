import pandas as pd

pop = pd.read_csv("Month-03/Week-10/raw/ward_population.csv")

print(pop.head(7)) #this will print the first 7 rows of the dataframe

print("Shape:", pop.shape) #this will print the shape of the dataframe

print("Columns:", list(pop.columns)) #this will print the column names of the 

print(pop.dtypes) #this will print the data types of each column in the dataframe
print(pop["population_2024"].describe()) #this will print the summary statistics of the population_2024 column