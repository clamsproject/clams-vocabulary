from typing import ClassVar, List, Optional
from pydantic import Field
from clams_vocabulary.types.annotation.archetype import Annotation


class Region(Annotation):
    description: ClassVar[str] = (
        "An annotation over a region in primary data where primary data can be a text, an image, an audio stream or a "
        "video stream. A region is located either by its own anchor into the primary data (offsets, a time point or "
        "coordinates, as defined in the sub types) or by the other annotations that it is made of (the "
        "<code>components</code> property). Typically one of the sub types of this will be used."
    )
    alsoKnownAs: ClassVar[list[str]] = []

    timeUnit: Optional[str] = Field(
        None,
        description="Specifies which unit of time the measurement is based. Can be *seconds* or *milliseconds*, or "
                    "in case of annotations on a VideoDocument, *frames*. If not specified, *milliseconds* (in whole "
                    "numbers) is assumed. <br><br> [note] This property is only relevant for time-based annotations. "
                    "[/note]"
    )
    components: Optional[List[str]] = Field(
        None,
        description="IDs of the annotations that this annotation is made of (for example, the tokens of a sentence, "
                    "or the time points of a time frame). The list has all the parts, and the order of the list is "
                    "the order of the parts. Used as an alternative to the anchor properties of the type, so an "
                    "annotation has either its own anchor or <code>components</code>. <br><br> [note] This property "
                    "is only for the parts of a whole. To link a document to the annotations that it was derived "
                    "from, use the <code>origins</code> property of the document. [/note]"
    )
    representatives: Optional[List[str]] = Field(
        None,
        description="IDs of one or more annotations inside this region that represent the region as a whole (for "
                    "example, the time points with the best scores in a time frame, or the head token of a phrase). "
                    "When the annotation has <code>components</code>, these are usually some of them. The list does "
                    "not have all the parts, and how the annotations in it were picked is up to the app."
    )
