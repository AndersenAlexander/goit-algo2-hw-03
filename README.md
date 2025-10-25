# Homework on the topic "Graphs and Trees"

Congratulations 🌞

The homework will consist of two independent tasks. You will practice using the
maximum flow algorithm to model logistics networks, analyzing optimal routes for
product flows and identifying network constraints. In addition, you will try to
compare the performance of the `OOBTree` and `dict` data structures for range
queries, determining the effectiveness of each in storing and accessing large
amounts of data.

Ready? Then let's get to work!

Good luck! 😎

## Task 1. Applying the maximum flow algorithm to product logistics

Develop a program to model a flow network for product logistics from warehouses
to stores using the maximum flow algorithm. Analyze the results and compare them
with theoretical knowledge.

### Task Description

Build a graph model representing the flow network in the following image:

![Results](./assets/image.png)

The links and capacities in the graph are as follows:

| From        | To          | Capacity (units) |
| ----------- | ----------- | ---------------- |
| Terminal 1  | Warehouse 1 | 25               |
| Terminal 1  | Warehouse 2 | 20               |
| Terminal 1  | Warehouse 3 | 15               |
| Terminal 2  | Warehouse 3 | 15               |
| Terminal 2  | Warehouse 4 | 30               |
| Terminal 2  | Warehouse 2 | 10               |
| Warehouse 1 | Store 1     | 15               |
| Warehouse 1 | Store 2     | 10               |
| Warehouse 1 | Store 3     | 20               |
| Warehouse 2 | Store 4     | 15               |
| Warehouse 2 | Store 5     | 10               |
| Warehouse 2 | Store 6     | 25               |
| Warehouse 3 | Store 7     | 20               |
| Warehouse 3 | Store 8     | 15               |
| Warehouse 3 | Store 9     | 10               |
| Warehouse 4 | Store 10    | 20               |
| Warehouse 4 | Store 11    | 10               |
| Warehouse 4 | Store 12    | 15               |
| Warehouse 4 | Store 13    | 5                |
| Warehouse 4 | Store 14    | 10               |

Apply the maximum flow algorithm to solve the problem. Write a program that
implements the Edmonds-Karp algorithm, or use an already implemented version to
find the maximum flow in the constructed graph. Analyze the result. Has the
optimal flow been achieved, and what does this mean for the network under
consideration?

Prepare a report with calculations and explanations. Explain which vertices and
edges were chosen, how they correspond to real elements of the logistics system.
Show a step-by-step calculation of the maximum flow and explain the logic of
each step.

### Technical conditions

1. Use the Edmonds-Karp algorithm to implement the maximum flow.

2. The graph construction must correspond to the given structure with 20
   vertices and specified throughputs.

### Acceptance criteria

📌Homework acceptance criteria are a prerequisite for consideration of the
homework by the mentor. If any of the criteria are not met, the homework is sent
by the mentor for revision without evaluation. If you “just need to clarify”😉
or you are “stuck” at some stage of execution — contact the mentor in Slack).

1. The program correctly calculates the maximum flow and returns accurate
   results.

2. The data is correctly added to the graph and corresponds to the given
   structure of the logistics network.

3. The explanations and analysis are clear and clearly reflect the logic of the
   algorithm.

4. The report includes an analysis of the obtained results.

The report with calculations and explanations should include a table with the
results of flows between terminals and stores of the following form:

| Terminal   | Store    | Actual Flow (units) |
| ---------- | -------- | ------------------- |
| Terminal 1 | Store 1  | X                   |
| Terminal 1 | Store 2  | Y                   |
| ...        | ...      | ...                 |
| Terminal 2 | Store 14 | Z                   |

The table shows the total values ​​of flows between terminals and stores, which
were calculated using the Edmonds-Karp algorithm. The data for each terminal and
store reflect the volume of goods that were actually delivered.

After receiving the table, answer the following questions:

1. Which terminals provide the largest flow of goods to stores?

2. Which routes have the lowest throughput and how does this affect the overall
   flow?

3. Which stores received the fewest goods and can their supply be increased by
   increasing the throughput of certain routes?

4. Are there bottlenecks that can be eliminated to improve the efficiency of the
   logistics network?

## Task 2. Comparison of efficiency

OOBTree and dictionary for range queries

Develop a program to store a large set of product data in two data structures —
`OOBTree` and `dict` — and compare their performance for performing range
queries.

### Task Description

1. Use the proposed `generated_items_data.csv` file to load product information.
   Each product includes a unique identifier `ID`, a name `Name`, a category
   `Category`, and a price `Price`.

2. Implement two structures for storing products. The first is `OOBTree` from
   the `BTrees` library, where the key is `ID` and the value is a dictionary
   with product attributes. The second is `dict` (a standard dictionary), where
   the key is also `ID` and the value is a similar dictionary with product
   attributes.

3. Create functions to add items to both structures: `add_item_to_tree` and
   `add_item_to_dict`.

4. Create functions to perform a range query where you need to find all items in
   a specified price range: `range_query_tree` and `range_query_dict`.

5. Measure the total execution time of the range query for each structure, using
   `timeit`.

6. For each structure, execute the range query 100 times to calculate the
   average execution time.

7. Output the total execution time of the range query for each structure,
   including how long it takes to execute 100 queries for `OOBTree` and `dict`.

### Specifications

1. Use only `OOBTree` and the standard dictionary `dict` for comparison.

2. Implement separate functions for adding an item to the structure:
   `add_item_to_tree`, `add_item_to_dict`.

3. Implement separate functions for range query: `range_query_tree`,
   `range_query_dict`.

4. Use the timeit library to accurately measure the performance of each
   structure.

5. Time measurement should be performed for 100 range queries for each
   structure.

### Acceptance criteria

1. The program correctly executes the range query and returns accurate results
   for both structures: `OOBTree` and `dict`.

2. Data is correctly added to each structure.

3. `OOBTree` uses the `items(min, max)` method for fast access to the range of
   values.

4. The `dict` dictionary implements the range query using linear search.

5. The comparative run time results for `OOBTree` and `dict` are correctly
   displayed.

6. OOBTree is expected to show better results for range queries due to the
   sorted data structure.

7. The output of the results includes the total range query execution time for
   each structure with the format:

```python
Total range_query time for OOBTree: X.XXXXXX seconds
Total range_query time for Dict: X.XXXXXX seconds
```

## Preparing and uploading the homework

1. Create a public repository `goit-algo2-hw-03`.

2. Complete the assignment and submit it to your repository.

3. Download the working files to your computer and attach them to the LMS in zip
   format. The archive name should be in the format `DZ3_NIB`.

4. Attach a link to the `goit-algo2-hw-03` repository and send it for
   verification.

## Submission format

- Attached repository files in `zip` format with the name `DZ3_NIB`.

- Link to the repository.

## Evaluation format

Pass/fail

### Result of the completed DZ

#### Task 1

![Results](./assets/print_screen_1.png)

#### Task 2

![Results](./assets/print_screen_2.png)
