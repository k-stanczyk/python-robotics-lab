def summarize_errors(log_lines):
    slownik = {}
    for line in log_lines:
        new_line = line.split(":",1)
        if len(new_line) != 2:
            continue
        new_line1 = new_line[0].split()
        if len(new_line1) != 2:
            continue
        device = new_line1[1].strip()
        if not device:
            continue
        typ = new_line1[0].strip("[]")
        if typ in ("ERROR", "WARNING"):
            if device not in slownik:
                slownik[device] = {"ERROR": 0, "WARNING": 0}
            slownik[device][typ] +=1
    return slownik

def main():
    log_lines = [
    "[ERROR] camera_1: frame timeout",
    "[INFO] lidar: scan ok",
    "[WARNING] camera_1: low fps",
    "corrupted_log_without_format",
    "[ERROR] lidar: connection lost",
    "[ERROR] camera_1: dropped frame",
    "[WARNING] motor_left: high temp",
    "[DEBUG] imu: calibrated",
    "[ERROR] : missing device name",
    ]
    assert summarize_errors(log_lines) == {
        "camera_1": {"ERROR": 2, "WARNING": 1},
        "lidar": {"ERROR": 1, "WARNING": 0},
        "motor_left": {"ERROR": 0, "WARNING": 1},
    }
    assert summarize_errors([]) == {}

    no_errors = [
        "[INFO] lidar: ok",
        "[DEBUG] imu: ok",
        "random text",
        "[ERROR] : no device",
    ]
    assert summarize_errors(no_errors) == {}

    colon_in_msg = [
        "[ERROR] gps: time 12:30:00 lost fix",
        "[WARNING] gps: retry 1:2",
    ]
    assert summarize_errors(colon_in_msg) == {
        "gps": {"ERROR": 1, "WARNING": 1}
    }
    print("Zadanie 3: wszystkie testy przeszły!")
main()