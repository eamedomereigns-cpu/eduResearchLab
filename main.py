from fastapi import FastAPI
from api.routes import router
from core.config import APP_NAME
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title=APP_NAME)

app.include_router(router)

# Enable CORS
origins = [
    "https://edu-lab-gamma.vercel.app",  # <-- your frontend URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # React dev server origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include your API routes
#pp.include_router(router, prefix="")
