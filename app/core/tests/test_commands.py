"""
Test Management Commands
"""

from unittest.mock import patch, MagicMock

from psycopg2 import OperationalError as Psycopg2Error

from django.core.management import call_command
from django.db.utils import OperationalError
from django.test import SimpleTestCase


@patch("core.management.commands.wait_for_db.connection")
class CommandTests(SimpleTestCase):
    """Test Commands"""

    def test_wait_for_db(self, patched_connection):
        """Test waiting for database if it is ready."""
        patched_connection.cursor.return_value. \
            __enter__.return_value.execute.return_value = None
        patched_connection.cursor.return_value. \
            __enter__.return_value.fetchone.return_value = [1]

        call_command("wait_for_db")

        patched_connection.cursor.assert_called_once()

    @patch("time.sleep")
    def test_wait_for_db_delay(self, patched_sleep, patched_connection):
        """Test waiting for database when getting OperationalError."""
        # Create mock cursor that raises errors first, then succeeds
        mock_cursor = MagicMock()
        mock_cursor.execute.side_effect = [
            Psycopg2Error] * 2 + [OperationalError] * 3 + [None]
        mock_cursor.fetchone.return_value = [1]

        patched_connection.cursor.return_value. \
            __enter__.return_value = mock_cursor

        call_command("wait_for_db")

        self.assertEqual(patched_connection.cursor.call_count, 6)
        patched_connection.cursor.assert_called()
