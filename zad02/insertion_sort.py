
def insertion_sort(lista):
    l= len(lista) 
    for x in range(1,l):
        y=x-1
        klucz = lista[x] 
        while y >= 0 and klucz < lista[y]:
            lista[y+1] = lista[y]
            y -= 1
        lista[y+1]=klucz
    return lista
        

print(insertion_sort([5,4,6,17,28,13]))
