import csv
import timeit
from BTrees.OOBTree import OOBTree
from colorama import Fore, init

init(autoreset=True)

# Function to load item data from a CSV file
def load_items_data(filename):
    """
    Load items from a CSV file with columns: ID, Name, Category, Price.
    Returns a list of dicts with parsed types.
    """
    items = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            item = {
                "ID": int(row["ID"]),
                "Name": row["Name"],
                "Category": row["Category"],
                "Price": float(row["Price"]),
            }
            items.append(item)
    return items

# Function to add an item to OOBTree (keyed by (Price, ID) for unique, sorted range queries)
def add_item_to_tree(tree, item):
    """
    Insert an item into the OOBTree keyed by (Price, ID) so that
    price range queries are efficient and keys remain unique.
    """
    key = (item["Price"], item["ID"])
    tree.insert(key, item)

# Function to add an item to a plain dict (keyed by ID)
def add_item_to_dict(items_dict, item):
    items_dict[item["ID"]] = item

# Price range query for OOBTree
def range_query_tree(tree, min_price, max_price):
    """
    Return items whose Price is within [min_price, max_price] using the OOBTree index.
    The tree is keyed by (Price, ID); we query the lexicographic range.
    """
    # Build inclusive bounds for (Price, ID) using very small/large sentinels for the ID part
    low_key = (min_price, float("-inf"))
    high_key = (max_price, float("inf"))
    result = []
    for _, item in tree.items(low_key, high_key):
        # Redundant guard (safe if floats have precision issues)
        if min_price <= item["Price"] <= max_price:
            result.append(item)
    return result

# Price range query for dict (linear scan)
def range_query_dict(items_dict, min_price, max_price):
    result = []
    for item in items_dict.values():
        if min_price <= item["Price"] <= max_price:
            result.append(item)
    return result

# Main comparison function
def compare_structures(filename):
    """
    Load data, build both an OOBTree (indexed by price) and a dict (by ID),
    then measure time for repeated price range queries on each structure.
    """
    # Load data
    items = load_items_data(filename)

    # Build structures
    tree = OOBTree()
    items_dict = {}

    for item in items:
        add_item_to_tree(tree, item)
        add_item_to_dict(items_dict, item)

    # Query parameters
    min_price, max_price = 10, 100

    # Timed callables
    def time_range_query_tree():
        return range_query_tree(tree, min_price, max_price)

    def time_range_query_dict():
        return range_query_dict(items_dict, min_price, max_price)

    # Measure total time for 100 range queries
    oobtree_time = timeit.timeit(time_range_query_tree, number=100)
    dict_time = timeit.timeit(time_range_query_dict, number=100)

    # Report
    print(Fore.GREEN + f"Total range_query time for OOBTree: {oobtree_time:.6f} seconds")
    print(Fore.RED + f"Total range_query time for Dict:     {dict_time:.6f} seconds")
    if oobtree_time < dict_time:
        print(Fore.YELLOW + "OOBTree is faster than Dict for range queries!")
    else:
        print(Fore.YELLOW + "Dict is faster than OOBTree for range queries!")

if __name__ == "__main__":
    # Path to the data file
    filename = "generated_items_data.csv"

    # Run comparison
    compare_structures(filename)
