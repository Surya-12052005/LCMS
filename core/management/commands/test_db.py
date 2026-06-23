# yourapp/management/commands/bench_db.py

from django.core.management.base import BaseCommand
from django.db import connection
import time


class Command(BaseCommand):
    help = 'Benchmark raw DB connection and query speed'

    def handle(self, *args, **options):
        # 1. Connection time
        connection.close()  # force a fresh connect
        t = time.time()
        connection.ensure_connection()
        conn_ms = (time.time() - t) * 1000
        self.stdout.write(f"Connection:       {conn_ms:.2f}ms")

        # 2. Trivial query (no table scan)
        t = time.time()
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        q1_ms = (time.time() - t) * 1000
        self.stdout.write(f"SELECT 1:         {q1_ms:.2f}ms")

        # 3. Session table lookup (what Django does on every request)
        t = time.time()
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT session_key FROM django_session WHERE session_key = %s",
                ["nonexistent"]
            )
            cursor.fetchone()
        q2_ms = (time.time() - t) * 1000
        self.stdout.write(f"Session lookup:   {q2_ms:.2f}ms")

        # 4. Auth user lookup
        t = time.time()
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM auth_user WHERE id = %s",
                [1]
            )
            cursor.fetchone()
        q3_ms = (time.time() - t) * 1000
        self.stdout.write(f"Auth user lookup: {q3_ms:.2f}ms")

        self.stdout.write(f"\nDB engine: {connection.vendor}")
        self.stdout.write(f"DB name:   {connection.settings_dict['NAME']}")