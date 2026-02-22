import re

with open('/home/subaru/.gemini/antigravity/playground/midnight-kilonova/config/settings/base.py', 'r') as f:
    content = f.read()

content = re.sub(
    r"'USER': env\('DB_USER'\),",
    r"'USER': env('DB_USER', default='postgres'),", content
)
content = re.sub(
    r"'PASSWORD': env\('DB_PASSWORD'\),",
    r"'PASSWORD': env('DB_PASSWORD', default=''),", content
)
content = re.sub(
    r"'HOST': env\('DB_HOST'\),",
    r"'HOST': env('DB_HOST', default='localhost'),", content
)
content = re.sub(
    r"'PORT': env\('DB_PORT'\),",
    r"'PORT': env('DB_PORT', default='5432'),", content
)

with open('/home/subaru/.gemini/antigravity/playground/midnight-kilonova/config/settings/base.py', 'w') as f:
    f.write(content)
