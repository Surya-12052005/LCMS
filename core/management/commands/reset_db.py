from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import connection

class Command(BaseCommand):
    help = 'Completely resets the PostgreSQL database and runs migrations.'

    def handle(self, *args, **options):
        self.stdout.write("Dropping and recreating public schema...")
        
        with connection.cursor() as cursor:
            cursor.execute("DROP SCHEMA public CASCADE;")
            cursor.execute("CREATE SCHEMA public;")
            cursor.execute("GRANT ALL ON SCHEMA public TO public;")

        self.stdout.write("Running migrations...")
        call_command('migrate', interactive=False)
        
        self.stdout.write(self.style.SUCCESS("Database reset complete!"))
