from typing import ClassVar, List, Optional
from pydantic import Field
from clams_vocabulary.types.region.archetype import Region


class VideoObject(Region):
    _property_aliases: ClassVar[dict] = {
        'components': {'polygons', 'components'},
    }

    description: ClassVar[str] = (
        "A sequence of Polygons, where each Polygon is associated with a TimePoint. So a VideoObject is in effect a "
        "sequence of image objects at certain time points. The Polygons are listed in the <code>components</code> "
        "property."
    )
    alsoKnownAs: ClassVar[list[str]] = []

    polygons: Optional[List[str]] = Field(
        None,
        description="The Polygons that make up the object. <br><br> No longer encouraged to use, instead "
                    "<code>components</code> property should replace this property."
    )
