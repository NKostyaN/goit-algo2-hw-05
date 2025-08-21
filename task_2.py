import json
import time
from datasketch import HyperLogLog


def get_ips_from_file(file_path: str):
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                data = json.loads(line)
                ip = data.get("remote_addr")
                if ip:
                    yield ip
            except json.JSONDecodeError:
                continue


def count_exact(ips):
    start_time = time.time()
    result = len(set(ips))
    end_time = time.time()
    exact_time = end_time - start_time
    return result, exact_time


def count_hyperll(ips):
    hll = HyperLogLog(p=14)
    start_time = time.time()
    for ip in ips:
        hll.update(ip.encode("utf-8"))
    end_time = time.time()
    hyperll_time = end_time - start_time
    return int(hll.count()), hyperll_time


ip_list = list(get_ips_from_file("lms-stage-access.log"))

exact_count, exact_time = count_exact(ip_list)
hyperll_count, hyperll_time = count_hyperll(ip_list)

print("Результати порівняння:")
print(f"{'':<25}{'Точний підрахунок':<20}{'HyperLogLog'}")
print(f"{'Унікальні елементи':<25}{exact_count:>17}{hyperll_count:>14}")
print(
    f"{'Час виконання (сек.)':<25}{round(exact_time, 6):>17}{round(hyperll_time, 6):>14}"
)
