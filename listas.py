def double(arr):
    final = []          
    for x in arr:               
        final.append(x * 2) 
    return final            

def maximum(arr):
    return max(arr)             

def average(arr):
    return sum(arr) / len(arr)  

def main():
    listas = [
        [3,10,3],
        [10,40,30],
        [8,3,10,11]
    ]

    for arr in listas:
        print(f"Lista original: {arr}")
        print(f"Doble: {double(arr)}")      
        print(f"Máximo: {maximum(arr)}")    
        print(f"Promedio: {average(arr)}") 


if __name__== "__main__":
    main()


