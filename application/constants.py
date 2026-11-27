from enum import Enum

from application.config import settings

UNPROTECTED_PATHS = [
    "/docs",
    "/openapi.json",
]


class Driver(Enum):
    """PostgreSQL's drivers.

    Attributes:
        PSYCOPG2: psycopg2 driver (synchronous).
        ASYNCPG: asyncpg driver (asynchronous).
    """

    PSYCOPG2 = "+psycopg2"
    ASYNCPG = "+asyncpg"


def get_postgres_url(driver: Driver) -> str:
    """Construct the PostgreSQL URL from the driver and settings.

    Args:
        driver: the PostgreSQL driver.

    Returns:
        the PostgreSQL URL.
    """
    template = "postgresql{}://{}:{}@{}:{}/{}"
    return template.format(
        driver.value,
        settings.POSTGRES_USER,
        settings.POSTGRES_PASSWORD,
        settings.POSTGRES_HOST,
        settings.POSTGRES_PORT,
        settings.POSTGRES_DB,
    )


SYNC_POSTGRES_URL = get_postgres_url(Driver.PSYCOPG2)
ASYNC_POSTGRES_URL = get_postgres_url(Driver.ASYNCPG)


class S3Folder(Enum):
    """AWS S3 bucket sub-folders. Sorted from public -> private -> company private."""

    BLOG_ARTICLE_IMAGE = "blog-article-image"
    BLOG_ARTICLE_THUMBNAIL = "blog-article-thumbnail"

    HERO_ARTICLE_ATTACHMENT = "hero-article-attachment"
    HERO_ARTICLE_THUMBNAIL = "hero-article-thumbnail"

    ADVISER_REPORT_FILE = "adviser-report-file"
    ADVISER_REPORT_COVER = "adviser-report-cover"
    ADVISER_EXAMPLE_IMAGE = "adviser-example-image"
    ADVISER_REPORT_PAGE_SMALL = "adviser-report-page-small"
    ADVISER_REPORT_PAGE_LARGE = "adviser-report-page-large"

    STANDARD_IMAGE = "standard-image"
    SUPPLEMENTAL_GUIDANCE_IMAGE = "supplemental-guidance-image"

    COMPANY_AVATAR = "company-avatar"
    USER_AVATAR = "user-avatar"

    REPORT_ELEMENT_IMAGE = "report-element-image"
    REPORT_COVER = "report-cover"

    INVOICE = "invoice"
