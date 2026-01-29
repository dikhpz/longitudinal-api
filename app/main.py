from fastapi import FastAPI

# Inisialisasi aplikasi
app = FastAPI(
    title="API Data Longitudinal SMPN 45 Sijunjung",
    description="Sistem informasi backend untuk tracking data siswa",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"status": "Online", "message": "Backend SMPN 45 Sijunjung siap digunakan"}