from lib.storyboard import build_storyboard, naive_beats_from_transcript


def test_build_storyboard_naive():
    transcript = "Testosterone supports muscle mass. Sleep regulates hormones. Training improves health."
    beats = naive_beats_from_transcript(transcript, target_seconds=12.0)

    sb = build_storyboard(transcript, beats, profile="Quality", symbolic_ratio=0.5, aspect="16:9", enable_identity=True)

    assert sb.profile == "Quality"
    assert len(sb.shots) == len(beats)
    # Identity on every 4th shot starting at 0
    assert sb.shots[0].identity is True
    # Strategies should mix stills and svd_img2vid roughly
    strategies = set(s.visual_strategy for s in sb.shots)
    assert {"sdxl_still", "svd_img2vid"} & strategies
