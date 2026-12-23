import logging
from unittest.mock import MagicMock

import pytest

from lerobot.robots.openarm_follower import OpenArmFollower, OpenArmFollowerConfig, openarm_follower


@pytest.mark.parametrize(
    ("kwargs", "warns"),
    [({}, True), ({"side": "right"}, False), ({"joint_limits": {"joint_1": (-30.0, 30.0)}}, False)],
)
def test_warns_only_when_the_arm_is_left_with_the_tiny_default_limits(
    kwargs, warns, tmp_path, monkeypatch, caplog
):
    # No CAN traffic is involved, so this runs without python-can.
    monkeypatch.setattr(openarm_follower, "DamiaoMotorsBus", MagicMock())
    config = OpenArmFollowerConfig(port="can0", calibration_dir=tmp_path, **kwargs)

    with caplog.at_level(logging.WARNING):
        OpenArmFollower(config)

    assert ("will barely move" in caplog.text) is warns
