# Databricks notebook source
# COMMAND ----------
# MAGIC %md 
# MAGIC ## To delete the log file of last month (from today)
# MAGIC 
# MAGIC Please ensure proper comments are added for every modification made throughout the notebook
# COMMAND ----------
import datetime 
import dateutil.relativedelta
from datetime import date
from pyspark.sql import SparkSession
# COMMAND ----------
class LogDataDeletion:

    def __init__(self,path):
        self.path = path
    
    def delete_prev_month_logdata(self):
        now = date.today()
        last_month = now + dateutil.relativedelta.relativedelta(months=-1)
        file_path = self.path+str(last_month)
        print(file_path)
        res = self.file_exists(file_path)
        print(res)
        if(res):
            dbutils.fs.rm(file_path,True)
            print('deleted logfile '+file_path)
        else:
            print('logfile '+file_path+' not present')
       
    def file_exists(self,path):
        try:
            dbutils.fs.ls(path)
            return True
        except Exception as e:
            if 'java.io.FileNotFoundException' in str(e):
                return False
            else:
                raise
# COMMAND ----------
# Sample code to embed this functionality 
# logdel_obj = LogDataDeletion('/mnt/<container>/LOGData/') #logging path here, e.g. /mnt/<container>/LOGData/
# logdel_obj.delete_prev_month_logdata()
