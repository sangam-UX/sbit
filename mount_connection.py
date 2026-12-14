# Databricks notebook source
# COMMAND ----------
# MAGIC %md 
# MAGIC ## To create mount connection to ADLS Gen2 storage
# MAGIC 
# MAGIC Please ensure proper comments are added for every modification made throughout the notebook
# COMMAND ----------
from pyspark.sql import SparkSession
from pyspark.sql.types import * 
from pyspark.sql.functions import *
from pyspark.sql.window import *

from datetime import date,datetime
# COMMAND ----------
adlsAccountName = "<storage-account-name>"

# Define folder paths and containers
folder_paths_containers = ["container-1", "container-2", "container-3"]

# Application (Client) ID
applicationId = dbutils.secrets.get(scope="<secret-scope>", key="<client-id-key>")

# Application (Client) Secret Key
authenticationKey = dbutils.secrets.get(scope="<secret-scope>", key="<client-secret-key>")

# Directory (Tenant) ID
tenandId = dbutils.secrets.get(scope="<secret-scope>", key="<tenant-id-key>")

endpoint = "https://login.microsoftonline.com/" + tenandId + "/oauth2/token"

# Mount each folder
for container_name in folder_paths_containers:
    mount_point="/mnt/" + container_name + "/"
    if mount_point not in [mnt.mountPoint for mnt in dbutils.fs.mounts()]:
        dbutils.fs.mount(
            source="abfss://{}@{}.dfs.core.windows.net/".format(container_name, adlsAccountName),
            mount_point=mount_point,
            extra_configs = {"fs.azure.account.auth.type": "OAuth",
                             "fs.azure.account.oauth.provider.type": "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
                             "fs.azure.account.oauth2.client.id": applicationId,
                             "fs.azure.account.oauth2.client.secret": authenticationKey,
                             "fs.azure.account.oauth2.client.endpoint": endpoint}
            )

    
# COMMAND ----------
#dbutils.fs.mounts()
