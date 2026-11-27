from application.repositories.file import FileRepository
from application.repositories.one_time_access_token import OneTimeAccessTokenRepository
from application.repositories.user_action import UserActionRepository
from application.services.base import BaseService


class FileRepositoryMixin(BaseService):
    @property
    def file_repository(self):
        return self.repo_factory(FileRepository)


class UserActionRepositoryMixin(BaseService):
    @property
    def user_action_repository(self):
        return self.repo_factory(UserActionRepository)


class OneTimeAccessTokenRepositoryMixin(BaseService):
    @property
    def one_time_access_token_repository(self):
        return self.repo_factory(OneTimeAccessTokenRepository)
