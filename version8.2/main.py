from tree_generator import TreeGenerator
from file_watch import FileWatch
import time

config_file_name = "oak.txt"
output_file_name = "test.bmp"

config_file_watch = FileWatch(config_file_name)
tree_gen = TreeGenerator()

while True:
    if config_file_watch.poll():
        print("generating tree...")
        time.sleep(0.5)
        if tree_gen.load_config(config_file_name) == False:
            continue
        seed = 12
        tree_gen.generate_attractors(seed)
        tree_gen.generate_branch_nodes()
        tree_gen.draw_tree()
        tree_gen.save_image(output_file_name)
        print("done")
