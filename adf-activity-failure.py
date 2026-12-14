# Databricks notebook source
# COMMAND ----------
# MAGIC %run "/path/to/framework/install_libraries.py"
# COMMAND ----------
# Databrick notebook source
from pyspark.sql import SparkSession
from pyspark.sql.types import * 
from pyspark.sql.functions import *
from pyspark.sql.window import *
# COMMAND ----------
# MAGIC %run "/path/to/framework/graph-api-email.py"
# COMMAND ----------
#dbutils.widgets.remove('email_dl')

dbutils.widgets.text("errorMsg", "")
dbutils.widgets.text("pipelineName", "")
dbutils.widgets.text("triggerTime", "")
dbutils.widgets.text("module_name", "")

dbutils.widgets.text("email_alert_dl", "")
# COMMAND ----------
error_msg = dbutils.widgets.get("errorMsg")
pipeline_name = dbutils.widgets.get("pipelineName")
trigger_time = dbutils.widgets.get("triggerTime")
module_name = dbutils.widgets.get("module_name")

email_ids = dbutils.widgets.get("email_alert_dl")
email_dl = email_ids.split(",")
# COMMAND ----------
BodyContent = """<p>Hello Team,</p>"""+"""<p>Pipeline Name: """ +pipeline_name+ """</p><p>Module Name: """+module_name+"""</p><p>Error: """+error_msg+"</p><p>Triggered at: "+trigger_time+"</p><p>Note: This is a system generated mail.</p><p>Regards</p>"
Subject  = "Warning: "+module_name+" job failed"
file_paths = []
SendEmail(file_paths, Subject, BodyContent, email_dl)

# print(BodyContent)
