import re
from pyspark.sql import SparkSession

def clean_line(line: str):
    """
    Cleans a line of text, finding all words.
    This will be used inside our flatMap.
    """
    return re.findall(r'\b\w+\b', line.lower())

if __name__ == "__main__":
    
    # --- Installation ---
    # This script requires the 'pyspark' library:
    # pip install pyspark
    # --------------------

    print("Initializing Spark session...")
    
    # 1. Initialize a SparkSession
    # This is the entry point for any PySpark application.
    # .master("local[*]") tells Spark to run locally using all available cores.
    # .appName("WordCount") gives our application a name.
    spark = SparkSession.builder \
        .master("local[*]") \
        .appName("WordCount") \
        .getOrCreate()
        
    # Get the SparkContext (the 'sc') from the session.
    # The SparkContext is used for creating RDDs.
    sc = spark.sparkContext
    sc.setLogLevel("ERROR") # Hide INFO logs for a cleaner output

    # 2. Input Data
    # Create an RDD (Resilient Distributed Dataset) from the input data.
    # An RDD is a distributed collection of items.
    input_data = [
        "Hello world, this is a test.",
        "This test is a second line.",
        "Hello again, world."
    ]
    # .parallelize() distributes the local Python list into an RDD
    rdd = sc.parallelize(input_data)
    
    print("--- Input RDD ---")
    print(rdd.collect())
    print("-" * 30)

    # 3. MAP Phase
    # We use .flatMap() because each line (one item) maps to *many* words.
    # We then use .map() to transform each word into a (word, 1) tuple.
    
    # .flatMap(lambda line: re.findall(r'\b\w+\b', line.lower()))
    words_rdd = rdd.flatMap(clean_line)
    
    # This is the (key, value) pair emission
    # (e.g., "hello" -> ("hello", 1))
    word_pairs_rdd = words_rdd.map(lambda word: (word, 1))

    print("--- Map Phase Results (Unsorted Tuples) ---")
    print(word_pairs_rdd.collect())
    print("-" * 30)

    # 4. SHUFFLE and REDUCE Phase
    # Spark handles the "shuffle" (grouping) automatically.
    # .reduceByKey() groups all values for the same key and applies
    # a function to "reduce" them (in this case, summing them).
    
    # (lambda a, b: a + b) is the reducer logic.
    # For "hello", it sees [1, 1] and computes 1 + 1 = 2.
    word_counts_rdd = word_pairs_rdd.reduceByKey(lambda a, b: a + b)

    # 5. Collect and Print Results
    # .collect() brings the final distributed data back to the
    # driver program (this script) as a local Python list.
    final_counts = word_counts_rdd.collect()

    print("--- Reduce Phase Results (Final Counts) ---")
    # Sort for consistent output
    final_counts.sort(key=lambda x: x[0])
    for word, count in final_counts:
        print(f"{word}: {count}")
    print("-" * 30)

    # 6. Stop the SparkSession
    spark.stop()
    print("Spark session stopped.")
