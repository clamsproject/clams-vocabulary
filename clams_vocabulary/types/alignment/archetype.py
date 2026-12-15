from typing import ClassVar, Optional
from pydantic import Field
from clams_vocabulary.types.thing.archetype import Thing


class Alignment(Thing):
    description: ClassVar[str] = (
        "An alignment between two regions, two documents or a region and a document. Typically one of the regions or "
        "documents is a text span or text document and the other an image or audio segment or document. While there is "
        "no enforced directionality we tend to consider the text region or document as the target of the alignment. "
        "<br><br> "
        "[note] An alignment is a link between two modalities. For a document that was derived from other "
        "documents or annotations of the same modality (for example, a summary of a text document), use the "
        "<code>origins</code> property of the document, and for the parts that an annotation is made of, use "
        "the <code>components</code> property of the annotation. [/note]"
    )
    alsoKnownAs: ClassVar[list[str]] = []

    sourceType: Optional[str] = Field(
        None,
        description="The type of the source of the alignment."
    )
    targetType: Optional[str] = Field(
        None,
        description="The type of the target of the alignment."
    )

    source: str = Field(..., description="The first of the aligned regions or documents.")
    target: str = Field(..., description="The second of the aligned regions or documents.")
