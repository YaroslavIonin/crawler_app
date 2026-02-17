from pydantic import BaseModel


class PageContent(BaseModel):
    html: str
