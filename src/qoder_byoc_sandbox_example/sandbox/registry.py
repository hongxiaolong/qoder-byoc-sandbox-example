# SPDX-License-Identifier: Apache-2.0
"""ACR API transport and Analysis image pull mode."""


def uses_public_registry(registry):
    return registry.get("edition") in {"personal", "economy"}


def registry_rpc(client, action, query):
    from alibabacloud_tea_openapi.models import Params, OpenApiRequest
    from alibabacloud_tea_openapi.utils import Utils
    from alibabacloud_tea_util.models import RuntimeOptions

    # The generic client expects map[string]string here, just like the
    # generated product SDK's Utils.query(...) request conversion. Passing
    # integer pagination values directly fails during request signing.
    return client.call_api(
        Params(
            action=action,
            version="2018-12-01",
            protocol="HTTPS",
            pathname="/",
            method="POST",
            auth_type="AK",
            style="RPC",
            req_body_type="formData",
            body_type="json",
        ),
        OpenApiRequest(query=Utils.query(query)),
        RuntimeOptions(read_timeout=20000, connect_timeout=10000),
    )["body"]
