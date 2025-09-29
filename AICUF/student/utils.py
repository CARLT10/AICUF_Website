from django.contrib.auth.tokens import PasswordResetTokenGenerator

class StudentPasswordResetTokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, student, timestamp):
        """
        Generates a hash based on the register_number, timestamp, and password.
        This ensures that tokens are invalidated when passwords change.
        """
        return f"{student.register_number}{timestamp}{student.password}"

# Create a reusable token generator instance
password_reset_token = StudentPasswordResetTokenGenerator()
