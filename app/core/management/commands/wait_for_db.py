"""
Django command to wait for the db to be available.
"""
import time

from django.core.management.base import BaseCommand
from django.db import connection
from django.db.utils import OperationalError
from psycopg2 import OperationalError as Psychopg2OpError


class Command(BaseCommand):
    def handle(self, *args, **options):
        self.stdout.write("Waiting for db to be available.")
        db_up = False

        while not db_up:
            try:
                # Actually try to connect and execute a query
                with connection.cursor() as cursor:
                    cursor.execute("SELECT 1")
                    cursor.fetchone()
                db_up = True
            except (Psychopg2OpError, OperationalError) as e:
                self.stdout.write(
                    f"Database unavailable, waiting 1 second... ({e})"
                )
                time.sleep(1)

        self.stdout.write(self.style.SUCCESS('Database available!'))
