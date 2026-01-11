#!/usr/bin/env python
"""
Security check script for Django project
"""

import os
import sys
import django
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "shoprader_engine.settings")
django.setup()

from django.conf import settings


def check_security():
    issues = []

    # Check DEBUG mode
    if settings.DEBUG:
        issues.append("⚠️  DEBUG mode is enabled (disable in production)")

    # Check secret key
    if settings.SECRET_KEY == "your-secret-key-here":
        issues.append("❌ DEFAULT SECRET KEY - Change immediately!")

    # Check SSL settings
    if not settings.SECURE_SSL_REDIRECT:
        issues.append("⚠️  SECURE_SSL_REDIRECT is False")

    # Check allowed hosts
    if not settings.ALLOWED_HOSTS:
        issues.append("❌ ALLOWED_HOSTS is empty")

    # Check CORS
    if settings.CORS_ALLOW_ALL_ORIGINS:
        issues.append("❌ CORS_ALLOW_ALL_ORIGINS is True (security risk)")

    # Check password validators
    if not settings.AUTH_PASSWORD_VALIDATORS:
        issues.append("⚠️  No password validators configured")

    # Output results
    if issues:
        print("🔴 SECURITY ISSUES FOUND:")
        for issue in issues:
            print(f"  {issue}")
        return False
    else:
        print("✅ All security checks passed!")
        return True


if __name__ == "__main__":
    check_security()
