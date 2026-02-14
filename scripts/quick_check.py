import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ishemalink.settings")

try:
    import django

    django.setup()
    print("Django loaded successfully")
except Exception as exc:
    print(f"Django setup failed: {exc}")
