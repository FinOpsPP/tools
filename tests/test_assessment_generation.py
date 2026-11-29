"""Test composers"""
import json
import os
from unittest.mock import MagicMock

import yaml

from finopspp.commands import utils
from finopspp.commands.generate.helpers import specification_collector
from finopspp.commands.generate.composers.helpers import normalize


def test_normalize():
    """Test for the composer util 'normalize'"""
    ctx = MagicMock()
    profile = 'Example Profile'
    home_directory = os.path.expanduser('~')
    config_path = os.path.join(home_directory, '.finopspp', 'config.toml')
    utils.load_config(ctx, config_path)
    utils.profiles(testing=True)
    with open(utils.ProfilesMap[profile], 'r', encoding='utf-8') as yaml_file:
        profile_yaml = yaml.safe_load(
            yaml_file
        )
        profile_spec = profile_yaml['Specification']
        profile_spec['version'] = profile_yaml['Metadata']['Version']

    # pull in formatted domains data-dict
    # example specifications should only ever be in the Proposed status
    allowed_statuses = [
        'Proposed'
    ]
    variables = {}
    domains = specification_collector(
        profile, profile_spec, allowed_statuses, variables
    )
    assert domains

    data_path = os.path.join(os.getcwd(), 'tests/data/expected_example_domains.json')
    with open(data_path, mode='r', encoding='utf-8') as in_file:
        expected_domains = json.load(in_file)

    assert domains == expected_domains

    # now normalize the domains
    normalized_domains = normalize(domains)
    assert normalized_domains is not None

    data_path = os.path.join(os.getcwd(), 'tests/data/expected_example_dataframe.json')
    with open(data_path, mode='r', encoding='utf-8') as in_file:
        expected_dataframe = json.load(in_file)

    json_dataframe = json.loads(normalized_domains.to_json())
    assert json_dataframe == expected_dataframe
