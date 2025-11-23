import time
from multiprocessing import Pool

def calc_cube(n):
    time.sleep(0.5)
    return n * n * n 

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
    start_time = time.time()

    with Pool(processes=12) as pool:
        cubes = pool.map(calc_cube, numbers)

    end_time = time.time()
    print(f"Cubes: {cubes}")
    print(f"Time Taken: {end_time - start_time:.3f} seconds")