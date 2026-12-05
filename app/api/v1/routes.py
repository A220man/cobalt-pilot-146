from fastapi import APIRouter

router = APIRouter(prefix="/v1", tags=["v1"])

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
        "description": "Open-source Grok Bot alternative with a virtual machine that bots can use"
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
