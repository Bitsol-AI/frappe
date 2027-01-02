# Copyright (c) 2027, Frappe Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE
import os
from unittest.mock import patch

from frappe.build import get_node_env
from frappe.tests.utils import FrappeTestCase


@patch("frappe.build.get_safe_max_old_space_size", return_value=1500)
class TestNodeEnv(FrappeTestCase):
	def get_node_options(self, node_options):
		with patch.dict(os.environ, {"NODE_OPTIONS": node_options}):
			return get_node_env()["NODE_OPTIONS"]

	def test_default_limit(self, _):
		self.assertEqual(self.get_node_options(""), "--max_old_space_size=1500")
		with patch.dict(os.environ):
			os.environ.pop("NODE_OPTIONS", None)
			self.assertEqual(get_node_env()["NODE_OPTIONS"], "--max_old_space_size=1500")

	def test_limit_set_by_user_is_kept(self, _):
		for option in ("--max-old-space-size=3072", "--max_old_space_size=3072"):
			self.assertEqual(self.get_node_options(option), option)

	def test_other_options_are_kept(self, _):
		self.assertEqual(
			self.get_node_options("--trace-warnings"), "--trace-warnings --max_old_space_size=1500"
		)
