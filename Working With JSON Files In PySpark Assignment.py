#First, I must import the necessary items.
from pyspark.sql import SparkSession

#Next, I create my SparkSession and set my app name to something relevant to the assignment.
spark = SparkSession.builder.appName("WorkingWithJSONFilesInPySparkAssignment").getOrCreate()

# Path to my multi-line JSON file
file_path = "C:/Revature/WorkingWithJSONFilesInPySparkAssignment/employees.json"

# Read multi-line JSON using .read.json()
df = spark.read.option("multiLine", True).json(file_path)

# Print the schema of the DataFrame
print("This is the schema of the DataFrame:")
df.printSchema()
print()

# Show the original data
print("This is what the original DataFrame looks like, without any data being cleaned up yet:")
df.show(truncate=False)
print()

replacedSalary_df = df.na.fill({"salary": 40000})

print("Processed Data (with filled missing values):")
replacedSalary_df.show()


replacedSalary_df.write.mode("overwrite").json("C:/Revature/WorkingWithJSONFilesInPySparkAssignment/employees_cleaned.json")
