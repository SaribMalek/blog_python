from django.db.backends.mysql.base import DatabaseWrapper as MySQLDatabaseWrapper


class DatabaseWrapper(MySQLDatabaseWrapper):
    # Django 5 requires MySQL 8+, but this project runs on WAMP MySQL 5.7.
    # We bypass the version guard for local development compatibility.
    def check_database_version_supported(self):
        return None
