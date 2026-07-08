import time
import random
import csv

from AVLTree.AVLTree import AVLTree 

def run_experiment(n, is_avl, is_random, num_trials=1):
    total_height = 0
    total_rotations = 0
    total_height_changes = 0
    total_search_time = 0
    total_time_ms = 0

    for _ in range(num_trials):
        tree = AVLTree(is_avl)
        
        if is_random:
            keys = list(range(1, n + 1))
            random.shuffle(keys)
        else:
            keys = range(1, n + 1)
            
        run_search_time = 0
        run_rotations = 0
        run_height_changes = 0

        start_time = time.perf_counter()
        for key in keys:
            _, s_time, rots, h_changes = tree.insert(key, str(key))
            run_search_time += s_time
            run_rotations += rots
            run_height_changes += h_changes
        end_time = time.perf_counter()
        
        total_time_ms += (end_time - start_time) * 1000
        total_search_time += run_search_time
        total_rotations += run_rotations
        total_height_changes += run_height_changes
        total_height += tree.get_height()

    return {
        "n": n,
        "height": total_height / num_trials,
        "rotations": total_rotations / num_trials,
        "height_changes": total_height_changes / num_trials,
        "ops_time": (total_search_time + total_rotations + total_height_changes) / num_trials,
        "time_ms": total_time_ms / num_trials
    }

def main():
    filename = "avl_bst_experiments.csv"
    
    fieldnames = [
        "Experiment", "n (Tree Size)", "Tree Height", 
        "Total Rotations", "Total Height Changes", 
        "Running Time (Operations)", "Running Time (ms)"
    ]
    
    exp_names = {
        1: "Exp 1: Sorted BST",
        2: "Exp 2: Sorted AVL",
        3: "Exp 3: Random BST (Avg of 20)",
        4: "Exp 4: Random AVL (Avg of 20)"
    }
    
    print(f"Running experiments and saving results directly to '{filename}'...")
    
    with open(filename, mode='w', newline='', encoding='utf-8') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        
        for i in range(1, 11):
            n = 300 * (2 ** i)
            print(f" Processing i={i} (n={n})...")
            
            # Run all 4 experiments
            res1 = {
                "n": n,
                "height": 0,
                "rotations": 0,
                "height_changes": 0,
                "ops_time": 0,
                "time_ms": 0
            }
            #run_experiment(n, is_avl=False, is_random=False, num_trials=1)
            res2 = run_experiment(n, is_avl=True, is_random=False, num_trials=1)
            res3 = run_experiment(n, is_avl=False, is_random=True, num_trials=20)
            res4 = run_experiment(n, is_avl=True, is_random=True, num_trials=20)
            
            # Map metrics to file format
            for exp_id, data in [(1, res1), (2, res2), (3, res3), (4, res4)]:
                writer.writerow({
                    "Experiment": exp_names[exp_id],
                    "n (Tree Size)": data["n"],
                    "Tree Height": round(data["height"], 2),
                    "Total Rotations": round(data["rotations"], 2),
                    "Total Height Changes": round(data["height_changes"], 2),
                    "Running Time (Operations)": round(data["ops_time"], 2),
                    "Running Time (ms)": round(data["time_ms"], 2)
                })
                
    print(f"\nSuccess! Open '{filename}' with Excel or Google Sheets to inspect the final graphs and data.")

if __name__ == "__main__":
    import sys
    sys.setrecursionlimit(500000)
    main()