from application.repositories.file import FileRepository
from application.services.base import BaseService


class FileServiceMixin(BaseService):
    @property
    def file_service(self):
        from application.services.file import FileService

        return self.factory(FileService)

    @property
    def file_repository(self):
        return self.repo_factory(FileRepository)


class FileAccessServiceMixin(BaseService):
    @property
    def file_access_service(self):
        from application.services.file_access import FileAccessService

        return self.factory(FileAccessService)

    @property
    def file_repository(self):
        return self.repo_factory(FileRepository)


class S3ServiceMixin(BaseService):
    @property
    def s3_service(self):
        from application.services.s3 import S3Service

        return self.factory(S3Service)


class PDFServiceMixin(BaseService):
    @property
    def pdf_service(self):
        from application.services.pdf import PDFService

        return self.factory(PDFService)
