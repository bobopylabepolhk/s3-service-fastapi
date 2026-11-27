from fastapi import APIRouter

from application.api.endpoints.file import file_router, file_srv_router
from application.api.endpoints.file_deletion import file_deletion_router, file_deletion_srv_router
from application.api.endpoints.file_download import file_download_router
from application.api.endpoints.file_upload import file_upload_router, file_upload_srv_router

router = APIRouter()

routers = [
    (file_download_router, "/files", "Download"),
    (file_upload_router, "/files", "Upload"),
    (file_upload_srv_router, "/files-srv", "Upload via Service Auth"),
    (file_deletion_router, "/files", "Mark for Deletion"),
    (file_deletion_srv_router, "/files-srv", "Mark for Deletion via Service Auth"),
    (file_router, "/files", "GET or PATCH file Metadata"),
    (file_srv_router, "/files-srv", "GET or PATCH file Metadata"),
]

for r, prefix, tag in routers:
    router.include_router(r, prefix=prefix, tags=[tag])
