# Databricks notebook source
# COMMAND ----------
# MAGIC %md 
# MAGIC ## This notebook enables Logging functionality in Azure SQL
# MAGIC 
# MAGIC Please ensure that appropriate comments are added for every change made throughout the notebook
# COMMAND ----------
from pyspark.sql import SparkSession
from pyspark.sql.types import * 
from pyspark.sql.functions import *
from datetime import date,datetime
# COMMAND ----------
# MAGIC %run "/path/to/framework/jdbc-azsql-connection.py"
# COMMAND ----------
jdbc_connection_obj = jdbcConnection()
# COMMAND ----------
class logging:
        
    def log(self,module_id,module_name,status, log_text, row_count, log_date):
        success_list = StructType([StructField("module_id", StringType(), True),
                                  StructField("module_name", StringType(), True),
                                  StructField("status", StringType(), True),
                                  StructField("log_text", StringType(), True),
                                  StructField("row_count",IntegerType(), True),
                                  StructField("log_date", StringType(), True)
                                  ])
        successList = [(module_id,module_name,status, log_text, row_count, log_date)]
        successlistDF = spark.createDataFrame(successList, success_list)
        current_date = str(date.today())
        current_timestamp = str(datetime.strftime(datetime.now(),"%Y%m%d%H%M%S"))
        display(successlistDF)
        jdbc_connection_obj.set_table(successlistDF,'[dbo].[log_table]','append')
        return
# COMMAND ----------
schema = StructType([StructField("module_id", StringType(), True),
                                  StructField("module_name", StringType(), True),
                                  StructField("status", StringType(), True),
                                  StructField("log_text", StringType(), True),
                                  StructField("row_count",IntegerType(), True),
                                  StructField("log_date", StringType(), True)
                                  ])
# COMMAND ----------
#obj1 = logging()
#obj1.log('10','provider_classification','Success', 'Logging object creation - Successful',1,datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
