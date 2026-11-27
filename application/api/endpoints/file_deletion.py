from fastapi import APIRouter, Depends, Request, status

from application.api.dependencies.base import basic_required, bearer_required
from application.api.dependencies.service import get_service
from application.services.file import FileService

file_deletion_router = APIRouter(dependencies=[Depends(bearer_required)])
file_deletion_srv_router = APIRouter(dependencies=[Depends(basic_required)])


@file_deletion_router.post(
    "/{uuid_}/mark-for-deletion",
    status_code=status.HTTP_204_NO_CONTENT,
    description="This endpoint marks a file for deletion.",
)
async def mark_file_for_deletion(
    uuid_: str,
    request: Request,
    service: FileService = Depends(get_service(FileService)),
) -> None:
    return await service.mark_for_deletion(uuid_=uuid_, current_user=request.user)


@file_deletion_srv_router.post(
    "/{uuid_}/mark-for-deletion",
    status_code=status.HTTP_204_NO_CONTENT,
    description="This endpoint marks a file for deletion.",
)
async def mark_file_for_deletion_srv(
    uuid_: str,
    request: Request,
    service: FileService = Depends(get_service(FileService)),
) -> None:
    return await service.mark_for_deletion(uuid_=uuid_, current_user=request.user)
