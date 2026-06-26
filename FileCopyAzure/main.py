import os, uuid
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient, BlobClient, ContainerClient, PublicAccess, ContentSettings

load_dotenv()
connection_string = os.getenv('CONNECTION_STRING')

blob_service_client = BlobServiceClient.from_connection_string(connection_string)


container_name = "gallery"
container_client = blob_service_client.get_container_client(container_name)


path = "C://Users//Oleksii#//Desktop//programing//Azure//HW//FileCopyAzure//gallery"
dir_list = os.listdir(path)
# print(dir_list)


exist = container_client.exists()

if(bool(exist) == False):
   blob_service_client.create_container(container_name, public_access=PublicAccess.CONTAINER)
   container_client = blob_service_client.get_container_client(container_name)



names = container_client.list_blob_names()
for x in dir_list:
    if x not in names:  # Check if blob already exists
        # Construct proper file path
        file_path = os.path.join(path, x)
        # Upload blob with proper path
        with open(file_path, "rb") as data:
            container_client.upload_blob(
                x,
                data, 
                overwrite=True,
                content_settings=ContentSettings(
                    content_type="image/jpeg",
                    content_disposition='attachment; filename="6.jpg"'
                )
            )


