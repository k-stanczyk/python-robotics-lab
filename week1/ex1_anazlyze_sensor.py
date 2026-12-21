def analyze_sensor(readings):
    rejected =[]
    tab_suma=[]
    for read in readings:
        if read is not None:
            if read >= 0 and read <=400:
                tab_suma.append(read)
            else:
                rejected.append(read)
        else:
            rejected.append(read)
    if not tab_suma:
        return {
                 'min': None,
                 'max': None,
                 'avg': None,
                 'rejected': len(rejected)
            }
    avg = round(sum(tab_suma) / len(tab_suma), 2)
    mini = min(tab_suma)
    maxi = max(tab_suma)
        
    return {
         'min': mini,
         'max': maxi,
         'avg': avg,
         'rejected': len(rejected)
    }

def main():
     
     data = [120, -5, 450, None, 80, 0, 200.5, 401]
     pusta = []
     l1 = [-5, None, 500]
     l2 = [-5, 120 , 200]
     print(analyze_sensor(data))
     print(analyze_sensor(pusta))
     print(analyze_sensor(l1))
     print(analyze_sensor(l2))
     assert analyze_sensor([120, -5, 450, None, 80, 0, 200.5, 401]) == {
    "min": 0, "max": 200.5, "avg": 100.12, "rejected": 4
    }
     assert analyze_sensor([]) == {
        "min": None, "max": None, "avg": None, "rejected": 0
    }
     assert analyze_sensor([-5, None, 401, 500]) == {
        "min": None, "max": None, "avg": None, "rejected": 4
    }
     assert analyze_sensor([0, 400]) == {
        "min": 0, "max": 400, "avg": 200.0, "rejected": 0
    }
     assert analyze_sensor([-10, 120, 200]) == {
        "min": 120, "max": 200, "avg": 160.0, "rejected": 1
    }
     print("Zadanie 1: wszystkie testy przeszły!")
main()

     


