df = spark.table("employees")

result = (
        df
          .filter(F.col("salary") > 100000.0)
          .select("employee_id", "emp_name", "department", "salary")
          .orderBy(F.col("employee_id"))
)
