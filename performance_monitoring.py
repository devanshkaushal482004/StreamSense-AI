import os

LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')

def analyze_performance():
    """Reads the prediction logs and calculates average response time."""
    log_file = os.path.join(LOG_DIR, 'predict.log')
    if not os.path.exists(log_file):
        print("No prediction logs found.")
        return
        
    times = []
    with open(log_file, 'r') as f:
        for line in f:
            if 'Time_ms:' in line:
                try:
                    time_str = line.split('Time_ms:')[1].strip()
                    times.append(float(time_str))
                except ValueError:
                    pass
                    
    if times:
        avg_time = sum(times) / len(times)
        print(f"Average prediction time: {avg_time:.2f} ms")
        print(f"Total predictions logged: {len(times)}")
    else:
        print("No valid time metrics found in the log.")

if __name__ == "__main__":
    analyze_performance()
