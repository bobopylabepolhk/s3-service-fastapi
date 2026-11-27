from fastapi import APIRouter, Depends, Form, Request, UploadFile, status

from application.api.dependencies.base import basic_required, bearer_required
from application.api.dependencies.restriction import S3FolderRestriction, get_perfectly_sized_file, get_restriction
from application.api.dependencies.service import get_service
from application.constants import S3Folder
from application.models import File
from application.schemas.file import FileRetrieveSchema
from application.services.file import FileService

file_upload_router = APIRouter(dependencies=[Depends(bearer_required)])
file_upload_srv_router = APIRouter(dependencies=[Depends(basic_required)])


@file_upload_router.post(
    "",
    response_model=FileRetrieveSchema,
    status_code=status.HTTP_201_CREATED,
    description="This endpoint uploads a new file.",
)
async def upload_file(
    request: Request,
    s3_folder: S3Folder = Form(...),
    alias: str | None = Form(None),
    file: UploadFile = Depends(get_perfectly_sized_file),
    restriction: S3FolderRestriction = Depends(get_restriction),
    service: FileService = Depends(get_service(FileService)),
) -> File:
    return await service.upload_file(
        s3_folder=s3_folder, alias=alias, file=file, restriction=restriction, current_user=request.user
    )


@file_upload_srv_router.post(
    "",
    response_model=FileRetrieveSchema,
    status_code=status.HTTP_201_CREATED,
    description="This endpoint uploads a new file.",
)
async def upload_file_srv(
    request: Request,
    s3_folder: S3Folder = Form(...),
    alias: str | None = Form(None),
    file: UploadFile = Depends(get_perfectly_sized_file),
    restriction: S3FolderRestriction = Depends(get_restriction),
    service: FileService = Depends(get_service(FileService)),
) -> File:
    return await service.upload_file(
        s3_folder=s3_folder, alias=alias, file=file, restriction=restriction, current_user=request.user
    )
