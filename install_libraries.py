# Databricks notebook source
# COMMAND ----------
#%pip install adal
# COMMAND ----------
#%pip install cx_Oracle
# COMMAND ----------
#%pip install kubernetes
# COMMAND ----------
#%pip install msal
# COMMAND ----------
#%pip install numpy
# COMMAND ----------
#%pip install pandas
# COMMAND ----------
#%pip install pyodbc
# COMMAND ----------
#%pip install snowflake-connector-python
# COMMAND ----------
#%pip install --upgrade typing_extensions
# COMMAND ----------
#%pip install jellyfish
# COMMAND ----------
import sys

#generic
sys.path.append("/dbfs/FileStore/Libraries/PyPI/adal")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/cx_Oracle")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/kubernetes")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/msal")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/numpy")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/pandas")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/pyodbc")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/snowflake-connector-python")
sys.path.insert(0, "/dbfs/FileStore/Libraries/PyPI/jellyfish")
sys.path.append("/dbfs/FileStore/Libraries/PyPI/openpyxl")
