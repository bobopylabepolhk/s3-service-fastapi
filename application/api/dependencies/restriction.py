import math
from dataclasses import dataclass
from typing import Literal

from fastapi import Depends, Form, UploadFile

from application.constants import S3Folder
from application.exceptions.file import FileTooLargeException
from application.exceptions.s3 import InvalidS3FolderException


def _construct_permission_name(action: Literal["upload", "mark-for-deletion"], s3_folder: S3Folder) -> str:
    """Construct the permission string for the folder.

    Args:
        action: The action to perform.
        s3_folder: The folder to upload the file to.

    Returns:
        The permission name string.
    """
    return f"file.{action}.{s3_folder.value}"


@dataclass
class S3FolderRestriction:
    """Restrictions for the S3 folder.

    Attributes:
        s3_folder: The folder to upload the file to.
        max_file_size: The maximum file size allowed.
        upload_permissions: The permissions required to upload a file.
        delete_permissions: The permissions required to delete a file.
        is_public: Whether the file is public.
        use_company_id: Whether the belongs to a company.
        use_alias: Whether the file has an alias (the filename is important at download time and cannot be a UUID).
    """

    s3_folder: S3Folder
    max_file_size: int
    upload_permissions: frozenset[str] = frozenset()
    delete_permissions: frozenset[str] = frozenset()
    is_public: bool = False
    use_company_id: bool = True
    use_alias: bool = False

    def __post_init__(self) -> None:
        """Post init method to set the permissions.

        Returns:
            None.
        """
        self.upload_permissions = frozenset([_construct_permission_name("upload", self.s3_folder)])
        self.delete_permissions = frozenset([_construct_permission_name("mark-for-deletion", self.s3_folder)])


# This list defines the configuration of the filesystem.
s3_folder_restrictions_list = [
    S3FolderRestriction(
        s3_folder=S3Folder.BLOG_ARTICLE_IMAGE,
        max_file_size=1024 * 1024 * 1.5,
        is_public=True,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.BLOG_ARTICLE_THUMBNAIL,
        max_file_size=1024 * 1024 * 1.5,
        is_public=True,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.HERO_ARTICLE_ATTACHMENT,
        max_file_size=math.inf,
        is_public=True,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.HERO_ARTICLE_THUMBNAIL,
        max_file_size=1024 * 1024 * 1.5,
        is_public=True,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.ADVISER_REPORT_FILE,
        max_file_size=math.inf,
        is_public=False,
        use_company_id=False,
        use_alias=True,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.ADVISER_REPORT_COVER,
        max_file_size=1024 * 1024 * 0.5,
        is_public=False,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.ADVISER_EXAMPLE_IMAGE,
        max_file_size=1024 * 1024 * 5.0,
        is_public=False,
        use_company_id=False,
        use_alias=True,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.ADVISER_REPORT_PAGE_SMALL,
        max_file_size=math.inf,
        is_public=False,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.ADVISER_REPORT_PAGE_LARGE,
        max_file_size=math.inf,
        is_public=False,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.STANDARD_IMAGE,
        max_file_size=1024 * 1024 * 0.1,
        is_public=False,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.SUPPLEMENTAL_GUIDANCE_IMAGE,
        max_file_size=1024 * 1024 * 1.5,
        is_public=False,
        use_company_id=False,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.COMPANY_AVATAR,
        max_file_size=1024 * 1024 * 2,
        is_public=False,
        use_company_id=True,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.USER_AVATAR,
        max_file_size=1024 * 1024 * 2,
        is_public=False,
        use_company_id=True,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.REPORT_ELEMENT_IMAGE,
        max_file_size=math.inf,
        is_public=False,
        use_company_id=True,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.REPORT_COVER,
        max_file_size=math.inf,
        is_public=False,
        use_company_id=True,
    ),
    S3FolderRestriction(
        s3_folder=S3Folder.INVOICE,
        max_file_size=math.inf,
        is_public=False,
        use_company_id=True,
    ),
]

folder_to_restriction = {restriction.s3_folder: restriction for restriction in s3_folder_restrictions_list}


def get_restriction(s3_folder: S3Folder = Form(...)) -> S3FolderRestriction:
    """Get the restriction for the folder.

    Args:
        s3_folder: The folder to upload the file to.

    Returns:
        The restriction for the folder.

    Raises:
        InvalidS3FolderException: If the folder is not in the dict.
    """
    try:
        return folder_to_restriction[s3_folder]
    except KeyError:
        raise InvalidS3FolderException(s3_folder)


def get_perfectly_sized_file(
    file: UploadFile, restriction: S3FolderRestriction = Depends(get_restriction)
) -> UploadFile:
    """Get the file as bytes and check if it is too large.

    Args:
        file: The file from binary form data.
        restriction: The restriction for the folder.

    Returns:
        The file as bytes.

    Raises:
        FileTooLargeException: If the file is too large.
    """
    if file.size > restriction.max_file_size:
        raise FileTooLargeException(restriction.max_file_size)

    return file
