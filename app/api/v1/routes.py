import os
from fastapi import APIRouter

router = APIRouter(prefix="/v1", tags=["v1"])
# Default description used when README parsing falls back
DEFAULT_V1_INFO_DESCRIPTION = "cobalt-pilot-146 information endpoint"



# Read description from README.md for /v1/info endpoint
_README_PATH = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'README.md')
with open(_README_PATH, 'r') as f:
    _readme_content = f.read()
# Extract the description line (the line after "Current version" and before the blockquote)
# README structure: title, blank, "Current version: ...", blank, description, blockquote, maintainer
_lines = _readme_content.splitlines()
DESCRIPTION = ""
in_description = False
for line in _lines:
    stripped = line.strip()
    if stripped.startswith('Current version'):
        in_description = True
        continue
    if stripped.startswith('>'):
        in_description = False
        continue
    if in_description and stripped:
        DESCRIPTION = stripped
        break
if not DESCRIPTION:
    DESCRIPTION = DEFAULT_V1_INFO_DESCRIPTION


@router.get("/status")
async def status():
    """Check API status"""
    return {"status": "ok", "version": "v1"}


@router.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy", "service": "cobalt-pilot-146 v1"}


@router.get("/info")
async def info():
    """Application info endpoint"""
    return {
        "service": "cobalt-pilot-146",
        "version": "v1",
        "description": DESCRIPTION
    }

VM_SPEC = {
    "id": "vm-1",
    "name": "default",
    "cpu_cores": 1,
    "memory_mb": 512,
    "disk_mb": 2048,
    "network": "isolated",
    "state": "stopped",
}


@router.get("/vm")
async def get_vm():
    """Return the default virtual machine specification available to bots."""
    return dict(VM_SPEC)
