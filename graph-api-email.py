# Databricks notebook source
# COMMAND ----------
#%run "/path/to/framework/install_libraries.py"
# COMMAND ----------
import adal
import json
import requests
import base64
import os
# COMMAND ----------
#tenantId = dbutils.secrets.get(scope = "scope", key = "TenantId")
# Authority
tenantId = dbutils.secrets.get(scope="<secret-scope>", key="<tenant-id-key>")
authority = "https://login.windows.net/" + tenantId


# Located in App Registrations from Azure Portal
resource_app_id_url = "https://graph.microsoft.com/"

## Service Principal Client ID
#service_principal_id = dbutils.secrets.get(scope = "scope", key = "client-id")
service_principal_id = dbutils.secrets.get(scope="<secret-scope>", key="<client-id-key>")
#scope="scope"
## Service Principal Secret
#service_principal_secret = dbutils.secrets.get(scope = "scope", key = "client-secret")
service_principal_secret = dbutils.secrets.get(scope="<secret-scope>", key="<client-secret-key>")

context = adal.AuthenticationContext(authority)
token = context.acquire_token_with_client_credentials(resource_app_id_url, service_principal_id, service_principal_secret)
access_token = token["accessToken"]

systemUserEmailId = "sender@example.com"
# COMMAND ----------
def SendEmail(file_paths, Subject, BodyContent, email_dl):
    attachments = []
    for file_path in file_paths:
        with open(file_path, "rb") as file:
            content = base64.b64encode(file.read()).decode("utf-8")
            filename = os.path.basename(file_path)
            attachments.append({
                "@odata.type": "#microsoft.graph.fileAttachment",
                "name": filename,
                "contentType": 'text/text',
                "contentBytes": content,
            })
    
    endpoint = f'https://graph.microsoft.com/v1.0/users/{systemUserEmailId}/sendMail'
    email_msg = {
        'Message': {
            'subject': Subject,
            'Body': {'ContentType': 'HTML', 'Content': BodyContent},
            'ToRecipients': [{'EmailAddress': {'Address': email}} for email in email_dl],
            "attachments": attachments,
        }
    }
    r = requests.post(endpoint, headers={'Authorization': 'Bearer ' + access_token}, json=email_msg)
    if r.ok:
        print('Sent email successfully')
    else:
        print(r.json())
# COMMAND ----------
#dbutils.widgets.remove('EMAIL_DLs')
#dbutils.widgets.text("EMAIL_DLs", "")
#email_ids = dbutils.widgets.get("EMAIL_DLs")
#email_dl = email_ids.split(",")
#print(email_dl)
# COMMAND ----------
#BodyContent = """<p>Hello Team,</p><p>PFA the report.</p><p>Note: This is a system generated mail </p><p>Regards</p>"""
#Subject  = "Automated Report"
#file_paths = []
#SendEmail(file_paths, Subject, BodyContent, email_dl)
