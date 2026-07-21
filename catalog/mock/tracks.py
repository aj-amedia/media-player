# catalog/mock/tracks.py

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class Track:
    id: UUID
    musicbrainz_recording_id: str | None
    album_id: UUID | None
    title: str
    track_number: int
    duration: int  # seconds
    file_path: str


tracks_data = [
    Track(
        id=UUID("631f6d9d-3899-49ae-803f-9b6ba31d6b73"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Speak to Me",
        track_number=1,
        duration=90,
        file_path="Pink Floyd/The Dark Side of the Moon/01 - Speak to Me.flac",
    ),
    Track(
        id=UUID("4d7d1e8b-4d1a-4b6d-9d0a-95d31d4cf3c2"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Breathe (In the Air)",
        track_number=2,
        duration=163,
        file_path="Pink Floyd/The Dark Side of the Moon/02 - Breathe (In the Air).flac",
    ),
    Track(
        id=UUID("efd53bc8-f61d-4650-9e72-50ec7a1d1d81"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="On the Run",
        track_number=3,
        duration=216,
        file_path="Pink Floyd/The Dark Side of the Moon/03 - On the Run.flac",
    ),
    Track(
        id=UUID("d8cb4c85-bd4b-4685-8d5b-cf0eb4f8f638"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Time",
        track_number=4,
        duration=421,
        file_path="Pink Floyd/The Dark Side of the Moon/04 - Time.flac",
    ),
    Track(
        id=UUID("a583c88e-3e2c-4330-88fb-cb749f3d3b71"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="The Great Gig in the Sky",
        track_number=5,
        duration=276,
        file_path="Pink Floyd/The Dark Side of the Moon/05 - The Great Gig in the Sky.flac",
    ),
    Track(
        id=UUID("9d95dc1b-5b59-4f44-9b5d-8d4b23fd7b2c"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Money",
        track_number=6,
        duration=382,
        file_path="Pink Floyd/The Dark Side of the Moon/06 - Money.flac",
    ),
    Track(
        id=UUID("c44dbcf3-ef85-491d-bb2d-d82d03a73187"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Us and Them",
        track_number=7,
        duration=462,
        file_path="Pink Floyd/The Dark Side of the Moon/07 - Us and Them.flac",
    ),
    Track(
        id=UUID("a7a5a685-9546-4d7f-b9b4-7db29b27bcb5"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Any Colour You Like",
        track_number=8,
        duration=205,
        file_path="Pink Floyd/The Dark Side of the Moon/08 - Any Colour You Like.flac",
    ),
    Track(
        id=UUID("a922dca7-218f-4f0f-9b8d-7dfab853d5d2"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Brain Damage",
        track_number=9,
        duration=230,
        file_path="Pink Floyd/The Dark Side of the Moon/09 - Brain Damage.flac",
    ),
    Track(
        id=UUID("bd2a5db8-f24d-43e0-8c7b-f2dfb9b3e4d8"),
        musicbrainz_recording_id=None,
        album_id=None,
        title="Eclipse",
        track_number=10,
        duration=123,
        file_path="Pink Floyd/The Dark Side of the Moon/10 - Eclipse.flac",
    ),
]
