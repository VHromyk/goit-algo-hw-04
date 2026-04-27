from pathlib import Path
from task1 import copy_files
from task2 import draw_koch_snowflake
from task3 import main
import random

if __name__ == "__main__":
    input_dir = Path("../")
    output_dir = Path("test")

    copy_files(input_dir, output_dir)

    draw_koch_snowflake(4)

    small_list = [random.randint(0, 100) for _ in range(100)]
    medium_list = [random.randint(0, 100) for _ in range(1000)]
    large_list = [random.randint(0, 100) for _ in range(10000)]

    main(small_list)
    main(medium_list)
    main(large_list)
