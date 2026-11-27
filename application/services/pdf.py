import io

from botocore.response import StreamingBody
from PyPDF2 import PdfReader, PdfWriter

from application.mixins.services import PDFServiceMixin


class PDFService(PDFServiceMixin):
    async def try_sub_document(
        self, streaming_body: StreamingBody, ext: str, pages: list[int] | None = None
    ) -> StreamingBody:
        """Try to create a sub document from the given pages.

        Args:
            streaming_body: The file.
            ext: The file extension.
            pages: The pages to include in the sub document.

        Returns:
            The sub document if successful, otherwise the original document.
        """
        if pages is not None and len(pages) > 0 and ext == "pdf":
            return await self._make_sub_pdf(streaming_body, pages)

        return streaming_body

    @staticmethod
    async def _make_sub_pdf(streaming_body: StreamingBody, pages: list[int]) -> StreamingBody:
        """Create a sub PDF document from the given pages.

        Args:
            streaming_body: The PDF file.
            pages: The pages to include in the sub document.

        Returns:
            The sub PDF document.
        """
        reader = PdfReader(io.BytesIO(streaming_body.read()))
        writer = PdfWriter()

        for page_number in pages:
            writer.add_page(reader.pages[page_number - 1])

        output = io.BytesIO()
        writer.write(output)
        output.seek(0)

        return StreamingBody(output, len(output.getvalue()))
