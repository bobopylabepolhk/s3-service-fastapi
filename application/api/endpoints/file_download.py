from fastapi import APIRouter, Depends, Query, Request
from starlette.responses import StreamingResponse

from application.api.dependencies.base import bearer_or_cookie_required, bearer_required
from application.api.dependencies.service import get_service
from application.models import OneTimeAccessToken
from application.schemas.one_time_access_token import OneTimeAccessTokenRetrieveSchema
from application.services.file import FileService

file_download_router = APIRouter()


@file_download_router.get(
    "/public/{uuid_}",
    description="This endpoint downloads a PUBLIC file.",
    response_class=StreamingResponse,
)
async def download_public_file(
    uuid_: str,
    pages: list[int] | None = Query(None),
    service: FileService = Depends(get_service(FileService)),
) -> StreamingResponse:
    return await service.download_public_file(uuid_=uuid_, pages=pages)


@file_download_router.get(
    "/{uuid_}",
    description="This endpoint downloads a PRIVATE file.",
    response_class=StreamingResponse,
    dependencies=[Depends(bearer_or_cookie_required)],
)
async def download_private_file(
    uuid_: str,
    request: Request,
    pages: list[int] | None = Query(None),
    service: FileService = Depends(get_service(FileService)),
) -> StreamingResponse:
    return await service.download_private_file(uuid_=uuid_, current_user=request.user, pages=pages)


@file_download_router.post(
    "/{uuid_}/request-download",
    description="This endpoint requests a download for a PRIVATE file.",
    response_model=OneTimeAccessTokenRetrieveSchema,
    dependencies=[Depends(bearer_required)],
)
async def request_file_download(
    uuid_: str,
    request: Request,
    service: FileService = Depends(get_service(FileService)),
) -> OneTimeAccessToken:
    return await service.request_file_download(uuid_=uuid_, current_user=request.user)


@file_download_router.get(
    "/download-by-token/{token}",
    description="This endpoint downloads a PRIVATE file by token.",
    response_class=StreamingResponse,
)
async def download_file_by_token(
    token: str,
    pages: list[int] | None = Query(None),
    service: FileService = Depends(get_service(FileService)),
) -> StreamingResponse:
    return await service.download_file_by_token(token=token, pages=pages)
