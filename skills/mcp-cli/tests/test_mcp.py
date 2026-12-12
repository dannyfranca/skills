import argparse
import importlib.util
import os
import unittest
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = Path(__file__).parents[1] / "scripts" / "mcp.py"
SPEC = importlib.util.spec_from_file_location("mcp_cli", MODULE_PATH)
mcp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mcp)


class EndpointUrlTests(unittest.TestCase):
    def test_accepts_any_https_host(self):
        self.assertEqual(
            mcp.endpoint_url("https://mcp.example.com/mcp/"),
            "https://mcp.example.com/mcp",
        )

    def test_rejects_plain_http(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            mcp.endpoint_url("http://mcp.example.com/mcp")

    def test_rejects_query(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            mcp.endpoint_url("https://mcp.example.com/mcp?token=x")

    def test_rejects_credentials_in_url(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            mcp.endpoint_url("https://user:pass@mcp.example.com/mcp")


class HeaderEnvTests(unittest.TestCase):
    def test_resolves_header_without_exposing_secret_in_mapping(self):
        mapping = mcp.parse_header_env("x-api-key=MCP_API_KEY")
        with patch.dict(os.environ, {"MCP_API_KEY": "secret"}, clear=False):
            self.assertEqual(mcp.resolve_headers([mapping]), {"x-api-key": "secret"})

    def test_rejects_transport_header_override(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            mcp.parse_header_env("Content-Type=MCP_API_KEY")

    def test_rejects_missing_environment_variable(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(mcp.MCPError, "MCP_API_KEY"):
                mcp.resolve_headers([("x-api-key", "MCP_API_KEY")])

    def test_rejects_newline_in_secret(self):
        with patch.dict(os.environ, {"MCP_API_KEY": "bad\nvalue"}, clear=False):
            with self.assertRaisesRegex(mcp.MCPError, "newline"):
                mcp.resolve_headers([("x-api-key", "MCP_API_KEY")])


if __name__ == "__main__":
    unittest.main()
