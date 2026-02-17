from pydantic import BaseModel


class PageShort(BaseModel):
    url: str
    title: str

class PageContent(BaseModel):
    html: str
