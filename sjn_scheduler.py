import os
import copy

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(student_name):
    print("FL-M5: ACT2 - SJN")
    print(f"{student_name}\n")

def validate_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            val = int(input(prompt))
            if min_val is not None and val < min_val:
                print(f"  Invalid! Value must be >= {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"  Invalid! Value must be <= {max_val}.")
                continue
            return val
        except ValueError:
            print("  Invalid! Please enter a whole number.")

def draw_given_table(processes):
    col_w = 8
    print("Given:")
    print(f"{'Process':<14}" + "".join(p["name"].center(col_w) for p in processes))
    print(f"{'Arrival Time':<14}" + "".join(str(p["at"]).center(col_w) for p in processes))
    print(f"{'Burst Time':<14}" + "".join(str(p["bt"]).center(col_w) for p in processes))

def draw_timeline(segments):
    col_w = 8
    print("Timeline starts at Time 0")
    print(f"{'Process':<22}" + "".join(seg["name"].center(col_w) for seg in segments))
    print(f"{'Time Completed':<22}" + "".join(str(seg["end"]).center(col_w) for seg in segments))

def build_timeline(processes):
    procs = copy.deepcopy(processes)
    n = len(procs)
    finished = set()
    time = min(p["at"] for p in procs)
    done = 0
    segments = []
    results = {}

    while done < n:
        available = [p for p in procs if p["at"] <= time and p["id"] not in finished]

        if not available:
            next_at = min(p["at"] for p in procs if p["id"] not in finished)
            segments.append({"name": "IDLE", "start": time, "end": next_at})
            time = next_at
            continue

        available.sort(key=lambda p: (p["bt"], p["at"], p["id"]))
        chosen = available[0]

        end = time + chosen["bt"]
        segments.append({"name": chosen["name"], "start": time, "end": end})

        results[chosen["id"]] = {
            "ct": end,
            "tat": end - chosen["at"],
            "wt": end - chosen["at"] - chosen["bt"]
        }

        finished.add(chosen["id"])
        time = end
        done += 1

    return segments, results

def main():
    clear_screen()

    student_name = "Ryan Paul J. Palacios"

    print_header(student_name)

    n = validate_int("Enter number of processes: ", min_val=1)

    arrival_times = []
    for i in range(1, n + 1):
        at = validate_int(f"Enter Arrival Time for P{i}: ", min_val=0)
        arrival_times.append(at)

    print()

    burst_times = []
    for i in range(1, n + 1):
        bt = validate_int(f"Enter Burst time for P{i}: ", min_val=1)
        burst_times.append(bt)

    print()
    input("Press 'Enter' key to continue...")

    processes = [
        {"id": i+1, "name": f"P{i+1}", "at": arrival_times[i], "bt": burst_times[i]}
        for i in range(n)
    ]

    segments, results = build_timeline(processes)

    clear_screen()
    print_header(student_name)
    draw_given_table(processes)
    print()
    input("Press 'Enter' key to continue...")

    for step in range(len(segments)):
        clear_screen()
        print_header(student_name)
        draw_given_table(processes)
        print()
        draw_timeline(segments[:step + 1])
        print()
        input("Press 'Enter' key to continue...")

    avg_tat = sum(r["tat"] for r in results.values()) / n
    avg_wt  = sum(r["wt"]  for r in results.values()) / n

    clear_screen()
    print_header(student_name)
    draw_given_table(processes)
    print()
    draw_timeline(segments)
    print()
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")
    print()
    print("...Program finished with exit code 0")
    input("Press ENTER to exit console.")

if __name__ == "__main__":
    main()