from fastapi import APIRouter, Depends, Request, status

from application.api.dependencies.base import basic_required, bearer_required
from application.api.dependencies.service import get_service
from application.models import File
from application.schemas.file import FileRetrieveSchema, FileUpdateSchema
from application.services.file import FileService

file_router = APIRouter(dependencies=[Depends(bearer_required)])
file_srv_router = APIRouter(dependencies=[Depends(basic_required)])


@file_router.get(
    "/{uuid_}/metadata",
    description="This endpoint fetches the metadata for a file.",
    response_model=FileRetrieveSchema,
    status_code=status.HTTP_200_OK,
)
async def get_file_metadata(
    uuid_: str,
    request: Request,
    service: FileService = Depends(get_service(FileService)),
) -> File:
    return await service.get_file_metadata(uuid_, current_user=request.user)


@file_srv_router.patch(
    "/{uuid_}/metadata",
    description="This endpoint patches the metadata for a file.",
    response_model=FileRetrieveSchema,
    status_code=status.HTTP_200_OK,
)
async def patch_file_metadata(
    uuid_: str,
    update_data: FileUpdateSchema,
    request: Request,
    service: FileService = Depends(get_service(FileService)),
) -> File:
    return await service.patch_file_metadata(uuid_, update_data, current_user=request.user)
