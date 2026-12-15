from typing import ClassVar, List, Optional
from pydantic import Field
from clams_vocabulary.types.region.archetype import Region


class Interval(Region):
    _property_aliases: ClassVar[dict] = {
        'components': {'targets', 'components'},
    }

    description: ClassVar[str] = (
        "An annotation over an interval of linear primary data, either a text, a video or audio stream. An Interval "
        "may be defined by pointing directly into primary data (by using start and end offsets) or by linking to one "
        "or more other Annotations with the <code>components</code> property. In the second case, the interval "
        "starts at the smallest start and ends at the largest end of its components. This annotation type is "
        "intended to be an abstract type and typically one of the sub types will be used."
    )
    alsoKnownAs: ClassVar[list[str]] = []

    start: Optional[int] = Field(
        None,
        description="The starting offset in the primary data. This point is inclusive. For time intervals, the unit "
                    "is determined by the *timeUnit* property. For text intervals, the unit is Unicode code "
                    "point."
    )
    end: Optional[int] = Field(
        None,
        description="The ending offset in the primary data. This point is exclusive. For time intervals, the unit is "
                    "determined by the *timeUnit* property. For text intervals, the unit is Unicode code point."
    )
    targets: Optional[List[str]] = Field(
        None,
        description="IDs of a sequence of annotations covering the region of primary data referred to by this "
                    "annotation. <br><br> No longer encouraged to use, instead <code>components</code> property "
                    "should replace this property."
    )
