import os
import pytest

# Ensure Pydantic Settings parses these defaults during tests without ValidationError
os.environ["TRELLO_WEBHOOK_SECRET"] = "dummy_secret_for_tests"
os.environ["TRELLO_WEBHOOK_CALLBACK_URL"] = "http://testserver/api/webhooks/trello"

# Required settings have no defaults. Tests use obviously fake values, never real credentials.
for _name, _value in {
    "SUPABASE_URL": "https://test-project.supabase.co",
    "SUPABASE_KEY": "test-supabase-key",
    "SUPABASE_JWT_SECRET": "test-jwt-secret",
    "SECRET_KEY": "test-secret-key",
    "ENCRYPTION_KEY": "test-encryption-key",
}.items():
    os.environ.setdefault(_name, _value)
