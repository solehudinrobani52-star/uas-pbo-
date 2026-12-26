from fastapi import FastAPI
from routers.user_router import router as users_router

app = FastAPI(title="UAS PBO - Manajemen Pengguna Alternatif", version="2.0.0")
app.include_router(users_router)

@app.get("/", tags=["Informasi"])
def index():
    return {"aplikasi": "Manajemen Pengguna", "versi": "2.0.0", "docs": "/docs"}

@app.get("/health", tags=["Informasi"])
def health():
    return {"status": "aktif"}
