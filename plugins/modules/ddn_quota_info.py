#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright 2026 Steve Fulmer
# Apache-2.0 (see LICENSE)
# GNU General Public License v3.0+
# (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Ansible module: ddn_quota_info."""

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r"""
---
module: ddn_quota_info
short_description: Retrieve quota information
description:
    - Retrieve user and group quota information.
version_added: "1.0.0"
author:
    - Steve Fulmer (@stevefulme1)
options:
    host:
        description: API host address.
        type: str
        required: true
    username:
        description: Authentication username.
        type: str
    password:
        description: Authentication password.
        type: str
    api_key:
        description: API key for authentication.
        type: str
    validate_certs:
        description: Whether to validate SSL certificates.
        type: bool
        default: true
    filesystem:
        description: The filesystem name.
        type: str
        required: true
    quota_type:
        description: Type of quota (user or group).
        type: str
        choices: [user, group]
    name:
        description: Name of the user or group to filter by.
        type: str
    limit:
        description:
          - Maximum number of results to return.
        type: int
        default: 100
    offset:
        description:
          - Number of results to skip for pagination.
        type: int
        default: 0
"""

EXAMPLES = r"""
- name: Get all quotas
  stevefulme1.ddn.ddn_quota_info:
    host: insight.example.com
    username: admin
    password: "{{ vault_pass }}"
    filesystem: scratch
"""

RETURN = r"""
quotas:
    description: List of quotas.
    returned: always
    type: list
"""

from ansible.module_utils.basic import AnsibleModule

try:
    from ansible_collections.stevefulme1.ddn.plugins.module_utils.api_client import ApiClient
    HAS_CLIENT = True
except ImportError:
    HAS_CLIENT = False


def main():
    module = AnsibleModule(
        argument_spec=dict(
            limit=dict(type='int', default=100),
            offset=dict(type='int', default=0),
            filesystem=dict(type="str", required=True),
            quota_type=dict(type="str", choices=["user", "group"]),
            name=dict(type="str"),
            host=dict(type="str", required=True),
            username=dict(type="str"),
            password=dict(type="str", no_log=True),
            api_key=dict(type="str", no_log=True),
            validate_certs=dict(type="bool", default=True),
        ),
        supports_check_mode=True,
    )

    if not HAS_CLIENT:
        module.fail_json(msg="Required Python libraries not found.")

    client = ApiClient(module)
    quotas = client.list("quota", module.params)
    module.exit_json(changed=False, quotas=quotas)


if __name__ == "__main__":
    main()
