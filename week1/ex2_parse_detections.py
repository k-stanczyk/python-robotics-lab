def parse_detections(lines, min_conf=0.7):
    slownik = {}
    for line in lines:
        new_line = line.split(",")
        if len(new_line) != 4:
            continue
        try:
            conf = float(new_line[1])
            float(new_line[2])
            float(new_line[3])
        except ValueError:
            continue
        klasa = new_line[0].strip()
        if not klasa:
            continue
        if 0 <= conf <= 1.00 and conf >= min_conf:
            slownik[klasa] = slownik.get(klasa, 0) + 1
            
    return slownik

def main():
    logs = [
    "person,0.92,120,340",
    "car,0.45,50,80",
    "person,0.88,200,150",
    "broken_line_without_commas",
    "dog,abc,10,20",
    "dog,0.75,15,30",
    "car,1.50,10,10",
    ]
    assert parse_detections(logs) == {"person": 2, "dog": 1}
    assert parse_detections([]) == {}

    broken_only = [
        ",0.92,120,340",
        "dog,0.85,abc,20",
        "cat,-0.5,10,10",
        "car,1.01,10,10",
        "too,few,cols",
    ]
    assert parse_detections(broken_only) == {}

    edge_cases = [
        " person ,0.70, 10, 20",
        "bike,1.0,0,0",
        "bike,0.699,10,20",
    ]
    assert parse_detections(edge_cases, min_conf=0.7) == {"person": 1, "bike": 1}
    assert parse_detections(edge_cases, min_conf=0.5) == {"person": 1, "bike": 2}
    print("Zadanie 2: wszystkie testy przeszły!")
main()