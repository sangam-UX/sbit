# Databricks notebook source
# MAGIC %md
# MAGIC
# MAGIC # Establishing connection to AzSQL using JDBC
# MAGIC
# MAGIC Please ensure that appropriate comments are added for every change made throughout the notebook

# COMMAND ----------

class jdbcConnection:
  def __init__(self):
    self.jdbcHostname = "<server-name>.database.windows.net"
    self.jdbcDatabase = "<database-name>"
    self.jdbcPort = 1433
    self.driver = "com.microsoft.sqlserver.jdbc.SQLServerDriver"
    self.url = "jdbc:sqlserver://{0}:{1};database={2}".format(self.jdbcHostname, self.jdbcPort, self.jdbcDatabase)
    self.properties = {
      "authentication": "ActiveDirectoryMSI"
    }
    
  def query_table(self, query):
    return spark.read.jdbc(url=self.url, table=f"({query}) as custom_query", properties=self.properties)
  
  def get_table(self, tablename):
    return spark.read.jdbc(url=self.url, table=tablename, properties=self.properties)

  def set_table(self, dataframe, tablename, mode):
    dataframe.write.option("truncate","true").jdbc(url=self.url,table=tablename, properties=self.properties,mode=mode)


# COMMAND ----------

#jdbc_obj = jdbcConnection()
#config_table = jdbc_obj.get_table("[dbo].[config_table]")
