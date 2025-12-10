angka = [6,7,5,7,9,4,7,4,2,1,5,7,34,8,4,2,8,42,8,4,2,57,4,7,9,3,5,8]

def sort(angka):
    lts = angka.copy()
    sorted_angka = []
    a = 0
    lengt = len(lts)
    
    while a < lengt:     
        k = lts[0]
        index = 0
        for idx,i in enumerate(lts):          
            if i < k :
                k = i
                index = idx
    
        l = lts.pop(index)
        sorted_angka.append(l)
        a += 1

    return sorted_angka          
nomor_baaru = sort(angka)
print()
print(angka)
print()
print(nomor_baaru)
