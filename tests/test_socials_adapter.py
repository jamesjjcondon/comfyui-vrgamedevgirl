import textwrap
from pathlib import Path

from lib.socials_adapter import parse_ass_to_beats


def test_parse_ass_to_beats(tmp_path: Path):
    sample_ass = textwrap.dedent(
        """
        [Script Info]
        Title: Test
        ScriptType: v4.00+

        [V4+ Styles]
        Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
        Style: Default,Arial,20,&H00FFFFFF,&H0000FFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,10,10,10,1

        [Events]
        Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
        Dialogue: 0,0:00:00.00,0:00:02.50,Default,,0,0,0,,First line here
        Dialogue: 0,0:00:02.50,0:00:05.00,Default,,0,0,0,,Second line here
        """
    ).strip()

    ass_path = tmp_path / "sample.ass"
    ass_path.write_text(sample_ass, encoding="utf-8")

    beats = parse_ass_to_beats(ass_path)
    assert len(beats) == 2
    assert beats[0]["start"] == 0.0
    assert beats[0]["end"] == 2.5
    assert beats[0]["text"] == "First line here"
    assert beats[1]["start"] == 2.5
    assert beats[1]["end"] == 5.0
