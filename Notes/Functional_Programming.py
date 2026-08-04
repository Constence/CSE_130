

#map function

def convert_f_to_c (f):
    c = (f - 32) * 5/9
    return c

def data_map (map_function, data):
    mapped_data = []
    for d in data: 
        mapped_data.append(map_function(d))
    return mapped_data

def main(): 
    temperatures = [-43, -23, 0 , 32, 85, 100, 212]

    cel_temps = data_map(convert_f_to_c, temperatures) # high order function
    print(cel_temps)

    cel_temps2 = list(map(convert_f_to_c, temperatures)) # built in map function
    print(cel_temps2)

    cel_temp3 = list(map(lambda f: (f - 32) * 5/9, temperatures)) # lambda function
    print(cel_temp3)

    #odd values 0 - 1000 
    odd_values = list(filter(lambda n : (n <1000 and n >0 and n%2==1), list(range(0,1000)))) #filer function 
    print(odd_values)
    
    #odd values 0 - 1000 
    odd_values_2 = list(filter(lambda n : n%2==1, list(range(0,1000)))) #filer function 
    print(odd_values_2)

main() 