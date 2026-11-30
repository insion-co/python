from insion.webhooks import verify_signature


def test_verify_signature():
    body = '{ "text": "café" }\n'.encode()
    secret = "insion-test-secret"
    signature = "69d1ca5242b23b5d44dde24760b429d2dfcec3d0801f7876eb28f4adbebe4727"

    assert verify_signature(body, signature, secret)
    assert verify_signature(body, None, secret, signature)
    assert verify_signature(body, "malformed", secret, signature)
    assert not verify_signature(body[:-1], signature, secret)
    assert not verify_signature(body, signature, "wrong-secret")
    assert not verify_signature(body, signature, "")
    assert not verify_signature(body, None, secret)
    assert not verify_signature(body, "z" * 64, secret)
